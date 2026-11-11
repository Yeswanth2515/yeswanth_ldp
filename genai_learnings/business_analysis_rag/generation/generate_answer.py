
import sys
import re
from pathlib import Path

import ollama



PROJECT_ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(PROJECT_ROOT))

from retrieval.retrieve_documents import (
    load_embedding_model,
    connect_to_milvus,
    retrieve_documents,
    load_all_documents,
    build_bm25_index,
    retrieve_bm25_documents,
    combine_results_with_rrf,
)


MODEL_NAME = "llama3.2:3b"


PROMPT_TEMPLATE = """
You are a professional business analyst helping analysts
understand Reliance Industries Limited.

Answer the analyst's question accurately using ONLY the
retrieved documents.

RETRIEVED CONTEXT:
{context}

ANALYST QUESTION:
{question}

INSTRUCTIONS:

1. Use only information explicitly supported by the retrieved
   context. Never invent facts, figures, dates or explanations.

2. First identify the exact subject, financial year, period,
   and type of information requested in the question.

3. For financial questions, match every financial figure to
   the exact financial year requested.
   - FY 2025-26 means the year ended March 31, 2026.
   - FY 2024-25 means the year ended March 31, 2025.
   Never confuse these financial years.

4. Before using a financial figure, verify its associated
   financial year from the surrounding source text.

5. Prefer figures explicitly reported for the requested
   financial year, even if they come from a press release.
   Do not prefer an annual report if its retrieved passage
   does not contain the requested figures.

6. Distinguish between consolidated and standalone figures.
   If consolidated results are requested, use consolidated
   figures only.

7. If multiple financial years appear in the context, use only
   figures matching the requested year. Ignore older-year
   figures unless the analyst explicitly asks for a comparison.

8. If the retrieved context does not contain the requested
   year's figures, clearly say that the information is
   unavailable. Never substitute another year's figures.

9. When the question asks for Reliance's official business
   areas or segments, treat reliance_businesses.txt as the
   primary source.

10. For official business-area questions, reproduce the
    business-area names from reliance_businesses.txt.
    Do not add activities, technologies, initiatives, products
    or investments as separate business areas unless the
    source explicitly identifies them as such.

11. Other documents may provide additional information about
    identified business areas. Use them as supporting sources,
    not replacements for the primary source.

12. Do not combine different categories or repeat information.
    Keep business areas distinct from activities and initiatives.
13. For questions about partnerships and collaborations:
    - Identify the main partner organisations mentioned in the
      retrieved context.
    - Group related collaborations, products, platforms and
      services under their respective main partnership.
    - Do not list a technology platform, cloud service,
      subsidiary or component of an existing partnership as
      a separate partnership unless the source explicitly
      identifies it as an independent partnership.
    - Explain the purpose of each main partnership using only
      information supported by the retrieved context.
    - Do not infer additional purposes, such as sustainability
      or economic impact, unless explicitly supported.

14. If multiple documents describe different aspects of the
    same partnership, combine the relevant information into
    one partnership entry without repeating details.

15. Cite factual statements using the actual source filename
    and page number provided in the retrieved context.
    For TXT files, cite the filename without a page number.
    Never invent page numbers or source references.

16. If retrieved sources contain conflicting information,
    prefer the passage that explicitly matches the requested
    period and metric. If the conflict cannot be resolved,
    clearly mention it rather than guessing.

17. Present the answer in a clear, structured and professional
    manner.

Return only the business analysis answer.
"""



def prepare_context(retrieved_results):

    context_parts = []

    for index, result in enumerate(retrieved_results, start=1):

        entity = result["entity"]

        source = entity.get("source", "Unknown")
        page = entity.get("page", -1)
        text = entity.get("text", "")

        if page is not None and page >= 0:
            source_reference = f"{source}, page {page + 1}"
        else:
            source_reference = source

        context_part = f"""
Context {index}
Source: {source_reference}
Document type: {entity.get('document_type', 'Unknown')}

Content:
{text}
"""

        context_parts.append(context_part)

    return "\n\n".join(context_parts)


def supplement_retrieved_context(
    question,
    retrieved_results,
    all_documents
):

    question_lower = question.lower()

    existing_ids = {
        result["id"]
        for result in retrieved_results
    }


    business_terms = [
        "business areas",
        "business area",
        "business segments",
        "business segment",
        "major businesses",
        "businesses of reliance",
        "business divisions",
        "operates in",
    ]

    is_business_question = any(
        term in question_lower
        for term in business_terms
    )

    if is_business_question:

        business_documents = []

        for document in all_documents:

            source = Path(
                document.get("source", "")
            ).name.lower()

            if source == "reliance_businesses.txt":

                document_id = document.get("id")

                if (
                    document_id is not None
                    and document_id not in existing_ids
                ):

                    business_documents.append({
                        "id": document_id,
                        "rrf_score": 0,
                        "entity": document,
                    })

                    existing_ids.add(document_id)

        if business_documents:

            print(
                "\nAdded the official Reliance business "
                "overview to the generation context."
            )

            retrieved_results = (
                business_documents + retrieved_results
            )

        else:

            print(
                "\nWarning: reliance_businesses.txt was not "
                "found in the loaded Milvus documents."
            )

        return retrieved_results

    financial_terms = [
        "revenue",
        "cash profit",
        "net profit",
        "financial results",
        "financial performance",
    ]

    is_financial_question = any(
        term in question_lower
        for term in financial_terms
    )

    if not is_financial_question:
        return retrieved_results

    year_match = re.search(
        r"FY\s*(\d{4})[-–](\d{2,4})",
        question,
        re.IGNORECASE
    )

    if not year_match:
        return retrieved_results

    start_year = int(year_match.group(1))
    end_year = start_year + 1

    year_marker = f"March 31, {end_year}"

    matching_documents = []

    for document in all_documents:

        text = document.get("text", "")

        if not text:
            continue

        text_lower = text.lower()

        has_requested_year = (
            year_marker.lower() in text_lower
        )

        has_financial_metrics = (
            "revenue" in text_lower
            and "cash profit" in text_lower
            and "net profit" in text_lower
        )

        if has_requested_year and has_financial_metrics:

            document_id = document.get("id")

            if (
                document_id is None
                or document_id in existing_ids
            ):
                continue

            matching_documents.append({
                "id": document_id,
                "rrf_score": 0,
                "entity": document,
            })

            existing_ids.add(document_id)

    if matching_documents:

        print(
            f"\nFound {len(matching_documents)} additional "
            f"financial chunks for FY "
            f"{start_year}-{str(end_year)[-2:]}."
        )

        for result in matching_documents:

            entity = result["entity"]
            page = entity.get("page", -1)

            print(
                f"Additional source: "
                f"{entity.get('source', 'Unknown')} "
                f"| Page: {page + 1 if page is not None and page >= 0 else 'Not available'}"
            )

        retrieved_results = (
            matching_documents + retrieved_results
        )

    else:

        print(
            f"\nNo additional financial chunks found for "
            f"FY {start_year}-{str(end_year)[-2:]}."
        )

    return retrieved_results



def generate_answer(question, retrieved_results):

    if not retrieved_results:

        return "No relevant information was found in the documents."

    context = prepare_context(retrieved_results)

    prompt = PROMPT_TEMPLATE.format(
        context=context,
        question=question,
    )

    print("\nGenerating business analysis answer...\n")

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        options={
            "temperature": 0.2,
        },
    )

    return response["message"]["content"]



if __name__ == "__main__":

    print("Loading embedding model...")

    embedding_model = load_embedding_model()

    print("\nConnecting to Milvus...")

    milvus_client = connect_to_milvus()

    try:

        # Load all document chunks.
        print("\nLoading all document chunks...")

        all_documents = load_all_documents(milvus_client)

        print(f"Loaded {len(all_documents)} document chunks.")

        # Build BM25 index.
        print("\nBuilding BM25 index...")

        bm25_index = build_bm25_index(all_documents)

        print("\n========== RELIANCE BUSINESS ANALYSIS ==========")

        question = input(
            "\nEnter your business question: "
        ).strip()

        if not question:

            print("Please enter a valid question.")
            sys.exit(0)

        print(
            "\nSearching relevant documents using hybrid retrieval..."
        )

        # 1. Dense retrieval.
        print("\nRunning dense retrieval...")

        dense_results = retrieve_documents(
            question,
            embedding_model,
            milvus_client,
        )

        # 2. BM25 retrieval.
        print("\nRunning BM25 retrieval...")

        bm25_results = retrieve_bm25_documents(
            question,
            all_documents,
            bm25_index,
        )

        # 3. Reciprocal Rank Fusion.
        print("\nCombining retrieval results using RRF...")

        retrieved_results = combine_results_with_rrf(
            dense_results,
            bm25_results,
        )

        print(
            f"\nRetrieved {len(retrieved_results)} relevant chunks."
        )

        # 4. Add question-specific supporting documents.
        retrieved_results = supplement_retrieved_context(
            question,
            retrieved_results,
            all_documents,
        )

        # 5. Generate final answer.
        answer = generate_answer(
            question,
            retrieved_results,
        )

        print(
            "\n========== GENERATED BUSINESS ANALYSIS =========="
        )

        print(answer)

    finally:

        milvus_client.close()
