
from pathlib import Path
import re

import pymupdf
import pytesseract
from PIL import Image

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
from pymilvus import MilvusClient


# --------------------------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DOCUMENTS_DIR = PROJECT_ROOT / "documents"

MILVUS_DB_PATH = (
    Path.home()
    / "AppData"
    / "Local"
    / "RIL_Milvus"
    / "reliance_business.db"
)
COLLECTION_NAME = "ril_documents"

EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

OCR_DPI = 300
ORIENTATION_CONFIDENCE_THRESHOLD = 5.0


# --------------------------------------------------
# 2. OCR EXTRACTION FOR EMPTY PDF PAGES
# --------------------------------------------------

def extract_page_using_ocr(pdf_page):

    # Render the PDF page as an image
    pix = pdf_page.get_pixmap(
        matrix=pymupdf.Matrix(OCR_DPI / 72, OCR_DPI / 72),
        alpha=False,
    )

    image = Image.frombytes(
        "RGB",
        [pix.width, pix.height],
        pix.samples,
    )

    # Detect page orientation
    try:
        osd_result = pytesseract.image_to_osd(image)

        rotation_match = re.search(
            r"Rotate:\s*(\d+)",
            osd_result,
        )

        confidence_match = re.search(
            r"Orientation confidence:\s*([\d.]+)",
            osd_result,
        )

        if rotation_match and confidence_match:

            rotation = int(rotation_match.group(1))
            confidence = float(confidence_match.group(1))

            if confidence >= ORIENTATION_CONFIDENCE_THRESHOLD:
                if rotation != 0:
                    image = image.rotate(
                        360 - rotation,
                        expand=True,
                    )

    except pytesseract.TesseractError:
        print("Orientation detection failed; using original page.")

    # Recognise text from the corrected image
    extracted_text = pytesseract.image_to_string(
        image,
        lang="eng",
        config="--psm 11",
    )

    return extracted_text


# --------------------------------------------------
# 3. LOAD PDF DOCUMENTS
# --------------------------------------------------

def load_pdf_documents(folder_name, document_type):

    documents = []
    folder_path = DOCUMENTS_DIR / folder_name

    for file_path in sorted(folder_path.glob("*.pdf")):

        print(f"\nLoading PDF: {file_path.name}")

        # First attempt normal PDF text extraction
        loaded_pages = PyPDFLoader(str(file_path)).load()

        # Open the same PDF for page-image rendering if OCR is needed
        pdf = None

        for document in loaded_pages:

            page_number = document.metadata.get("page", 0)

            document.metadata.update({
                "source": file_path.name,
                "document_type": document_type,
                "category": folder_name,
                "extraction_method": "PDF text extraction",
            })

            # Use OCR only when the page has no extractable text
            if not document.page_content.strip():

                if pdf is None:
                    pdf = pymupdf.open(str(file_path))

                print(
                    f"  OCR required for page {page_number + 1}"
                )

                pdf_page = pdf[page_number]

                extracted_text = extract_page_using_ocr(pdf_page)

                document.page_content = extracted_text

                document.metadata["extraction_method"] = "OCR"

            if not document.page_content.strip():
                print(
                    f"  Warning: Page {page_number + 1} "
                    "still has no extractable text."
                )

        if pdf is not None:
            pdf.close()

        documents.extend(loaded_pages)

    return documents


# --------------------------------------------------
# 4. LOAD TXT DOCUMENTS
# --------------------------------------------------

def load_text_documents(folder_name, document_type):

    documents = []
    folder_path = DOCUMENTS_DIR / folder_name

    for file_path in sorted(folder_path.glob("*.txt")):

        print(f"\nLoading TXT: {file_path.name}")

        loader = TextLoader(
            str(file_path),
            encoding="utf-8",
        )

        loaded_documents = loader.load()

        for document in loaded_documents:
            document.metadata.update({
                "source": file_path.name,
                "document_type": document_type,
                "category": folder_name,
                "extraction_method": "Text file extraction",
            })

        documents.extend(loaded_documents)

    return documents


# --------------------------------------------------
# 5. LOAD ALL DOCUMENTS
# --------------------------------------------------

def load_documents():

    documents = []

    document_folders = {
        "financial_reports": "Financial Report",
        "press_releases": "Press Release",
        "blog_articles": "Company Article",
    }

    for folder_name, document_type in document_folders.items():

        folder_path = DOCUMENTS_DIR / folder_name

        if not folder_path.exists():
            print(f"Warning: Folder not found: {folder_path}")
            continue

        documents.extend(
            load_pdf_documents(folder_name, document_type)
        )

        documents.extend(
            load_text_documents(folder_name, document_type)
        )

    return documents


# --------------------------------------------------
# 6. SPLIT DOCUMENTS INTO CHUNKS
# --------------------------------------------------

def split_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""],
    )

    chunks = []

    for document in documents:

        source = document.metadata.get("source", "")

        # Keep the complete business overview together
        if source == "reliance_businesses.txt":

            chunks.append(
                Document(
                    page_content=document.page_content,
                    metadata=document.metadata.copy(),
                )
            )

            print(
                "Keeping complete business overview "
                "as one chunk."
            )

        else:

            # Apply normal chunking to all other documents
            document_chunks = splitter.split_documents(
                [document]
            )

            chunks.extend(document_chunks)

    print(f"\nDocuments/pages loaded: {len(documents)}")
    print(f"Chunks created: {len(chunks)}")

    return chunks

# --------------------------------------------------
# 7. GENERATE EMBEDDINGS
# --------------------------------------------------

def generate_embeddings(chunks):

    print("\nLoading embedding model...")

    model = SentenceTransformer(EMBEDDING_MODEL_NAME)

    texts = [chunk.page_content for chunk in chunks]

    print("Generating embeddings...")

    embeddings = model.encode(
        texts,
        show_progress_bar=True,
        normalize_embeddings=True,
    )

    print(f"Embedding dimension: {embeddings.shape[1]}")

    return embeddings


# --------------------------------------------------
# 8. STORE DATA IN MILVUS
# --------------------------------------------------

def store_in_milvus(chunks, embeddings):

    MILVUS_DB_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    client = MilvusClient(str(MILVUS_DB_PATH))

    # Recreate the collection to prevent duplicate records
    if client.has_collection(COLLECTION_NAME):
        client.drop_collection(COLLECTION_NAME)

    dimension = len(embeddings[0])

    client.create_collection(
        collection_name=COLLECTION_NAME,
        dimension=dimension,
        metric_type="COSINE",
        auto_id=False,
    )

    records = []

    for index, (chunk, embedding) in enumerate(
        zip(chunks, embeddings)
    ):

        metadata = chunk.metadata

        record = {
            "id": index,
            "vector": embedding.tolist(),
            "text": chunk.page_content,
            "source": metadata.get("source", "Unknown"),
            "document_type": metadata.get(
                "document_type", "Unknown"
            ),
            "category": metadata.get("category", "Unknown"),
            "page": metadata.get("page", -1),
            "extraction_method": metadata.get(
                "extraction_method", "Unknown"
            ),
        }

        records.append(record)

    # Insert in batches
    batch_size = 100

    for start in range(0, len(records), batch_size):

        batch = records[start:start + batch_size]

        client.insert(
            collection_name=COLLECTION_NAME,
            data=batch,
        )

    print(f"\nStored {len(records)} chunks in Milvus.")

    client.close()


# --------------------------------------------------
# 9. RUN THE COMPLETE INGESTION PIPELINE
# --------------------------------------------------

def main():

    print("========== RIL DOCUMENT INGESTION ==========")

    documents = load_documents()

    if not documents:
        print("No documents found.")
        return

    # Remove pages with no usable text
    documents = [
        document for document in documents
        if document.page_content.strip()
    ]

    if not documents:
        print("No usable text was extracted.")
        return

    # Show extraction summary
    ocr_pages = sum(
        document.metadata.get("extraction_method") == "OCR"
        for document in documents
    )

    print(f"\nUsable documents/pages: {len(documents)}")
    print(f"Pages extracted using OCR: {ocr_pages}")

    chunks = split_documents(documents)

    if not chunks:
        print("No chunks were created.")
        return

    embeddings = generate_embeddings(chunks)

    store_in_milvus(chunks, embeddings)

    print("\n========== INGESTION COMPLETED ==========")


if __name__ == "__main__":
    main()
