
import streamlit as st
import os
import requests
import pymupdf

from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse, urldefrag
from dotenv import load_dotenv

from langchain_core.documents import Document
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI


# --------------------------------------------------
# Configuration
# --------------------------------------------------

load_dotenv()

MODEL_NAME = "gemini-flash-lite-latest"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

MAX_PAGES = 10
CHUNK_SIZE = 1500
CHUNK_OVERLAP = 200


# --------------------------------------------------
# LLM and Embedding Models
# --------------------------------------------------

def get_google_api_key():

    # Streamlit Community Cloud stores secrets in st.secrets.
    # Local development can continue using the GOOGLE_API_KEY
    # environment variable (or a value loaded from .env).

    try:
        api_key = st.secrets["GOOGLE_API_KEY"]
    except (KeyError, FileNotFoundError):
        api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        st.error(
            "Gemini API key is not configured. Add GOOGLE_API_KEY "
            "to Streamlit Secrets or set it as an environment variable."
        )
        st.stop()

    return api_key


@st.cache_resource
def get_llm():

    return ChatGoogleGenerativeAI(
        model=MODEL_NAME,
        temperature=0,
        google_api_key=get_google_api_key()
    )


@st.cache_resource
def get_embeddings():

    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )


# --------------------------------------------------
# Website URL Validation
# --------------------------------------------------

def normalize_url(url):

    url = url.strip()

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError("Please enter a valid website URL.")

    return url


# --------------------------------------------------
# Website and PDF Extraction
# --------------------------------------------------

def get_page_urls(base_url):

    base_url = normalize_url(base_url)

    base_domain = urlparse(base_url).netloc.lower()

    visited = set()
    pending_urls = [base_url]

    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; RAGChatbot/1.0)"
    }

    while pending_urls and len(visited) < MAX_PAGES:

        current_url = urldefrag(pending_urls.pop(0)).url

        if current_url in visited:
            continue

        try:

            response = requests.get(
                current_url,
                headers=headers,
                timeout=20
            )

            response.raise_for_status()

            content_type = response.headers.get(
                "Content-Type", ""
            ).lower()

            visited.add(current_url)

            # PDF files are collected directly.
            if (
                "application/pdf" in content_type
                or urlparse(current_url).path.lower().endswith(".pdf")
            ):
                continue

            # Only crawl HTML pages.
            if "text/html" not in content_type:
                continue

            soup = BeautifulSoup(
                response.content,
                "html.parser"
            )

            for link in soup.find_all("a", href=True):

                next_url = urljoin(
                    response.url,
                    link["href"]
                )

                next_url = urldefrag(next_url).url

                parsed = urlparse(next_url)

                if parsed.scheme not in ("http", "https"):
                    continue

                if parsed.netloc.lower() != base_domain:
                    continue

                if next_url in visited or next_url in pending_urls:
                    continue

                excluded_extensions = (
                    ".jpg", ".jpeg", ".png", ".gif",
                    ".svg", ".css", ".js", ".zip",
                    ".mp4", ".mp3"
                )

                if parsed.path.lower().endswith(excluded_extensions):
                    continue

                pending_urls.append(next_url)

        except requests.RequestException as error:

            st.warning(
                f"Could not access {current_url}: {error}"
            )

    return list(visited)


def get_url_content(url):

    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; RAGChatbot/1.0)"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=20
    )

    response.raise_for_status()

    content_type = response.headers.get(
        "Content-Type", ""
    ).lower()

    # PDF extraction
    if (
        "application/pdf" in content_type
        or urlparse(url).path.lower().endswith(".pdf")
    ):

        with pymupdf.open(
            stream=response.content,
            filetype="pdf"
        ) as pdf:

            text = "\n".join(
                page.get_text()
                for page in pdf
            )

        return text

    # HTML extraction
    if "text/html" not in content_type:

        return ""

    soup = BeautifulSoup(
        response.content,
        "html.parser"
    )

    # Remove unnecessary HTML elements.
    for tag in soup([
        "script",
        "style",
        "noscript",
        "nav",
        "footer",
        "header",
        "aside"
    ]):
        tag.decompose()

    # Extract readable page content.
    text = soup.get_text(
        separator="\n",
        strip=True
    )

    return text


# --------------------------------------------------
# Document Loading
# --------------------------------------------------

def load_documents(base_url):

    urls = get_page_urls(base_url)

    documents = []

    progress = st.progress(0)

    total_urls = len(urls)

    for index, url in enumerate(urls):

        try:

            content = get_url_content(url)

            if content.strip():

                documents.append(
                    Document(
                        page_content=content,
                        metadata={
                            "source": url
                        }
                    )
                )

        except Exception as error:

            st.warning(
                f"Could not process {url}: {error}"
            )

        progress.progress(
            (index + 1) / total_urls
        )

    progress.empty()

    if not documents:

        raise ValueError(
            "No readable content could be extracted from this website."
        )

    return documents


# --------------------------------------------------
# Text Splitting and Vector Database
# --------------------------------------------------

def get_retriever(documents):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    docs = text_splitter.split_documents(documents)

    if not docs:

        raise ValueError(
            "No text chunks were generated."
        )

    embeddings = get_embeddings()

    vector_store = Chroma.from_documents(
        documents=docs,
        embedding=embeddings
    )

    retriever = vector_store.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k": 5,
            "fetch_k": 10
        }
    )

    return retriever, len(docs)


# --------------------------------------------------
# Conversational RAG
# --------------------------------------------------

def generate_answer(question, retriever, chat_history):

    llm = get_llm()

    # Step 1: Convert follow-up questions into
    # standalone questions using conversation history.

    search_query = question

    if chat_history:

        history_messages = []

        for message in chat_history[-6:]:

            if message["role"] == "user":

                history_messages.append(
                    HumanMessage(content=message["content"])
                )

            elif message["role"] == "assistant":

                history_messages.append(
                    AIMessage(content=message["content"])
                )

        rewrite_messages = [
            SystemMessage(
                content=(
                    "Convert the latest user question into a "
                    "standalone search query using the conversation "
                    "history. Preserve the original meaning. "
                    "Return only the standalone question."
                )
            )
        ]

        rewrite_messages.extend(history_messages)

        rewrite_messages.append(
            HumanMessage(content=question)
        )

        rewritten = llm.invoke(rewrite_messages)

        search_query = rewritten.content

        if not isinstance(search_query, str):
            search_query = str(search_query)

    # Step 2: Retrieve relevant documents.

    relevant_documents = retriever.invoke(search_query)

    if not relevant_documents:

        return (
            "I couldn't find relevant information in the knowledge base.",
            []
        )

    context_parts = []
    sources = []

    for index, document in enumerate(
        relevant_documents,
        start=1
    ):

        source = document.metadata.get(
            "source",
            "Unknown"
        )

        context_parts.append(
            f"[Document {index}]\n"
            f"Source: {source}\n"
            f"{document.page_content}"
        )

        if source not in sources:

            sources.append(source)

    context = "\n\n".join(context_parts)

    # Step 3: Prepare the final prompt.

    system_prompt = f"""
You are a helpful website knowledge assistant.

Answer questions using the retrieved context
and the conversation history.

Instructions:

1. Give clear and relevant answers.
2. Use the retrieved context as your primary source.
3. Do not invent facts.
4. If the answer is not available in the context,
   clearly tell the user.
5. Use conversation history to understand follow-up questions.
6. Structure longer answers using bullet points when useful.

Retrieved Context:

{context}
"""

    messages = [
        SystemMessage(content=system_prompt)
    ]

    # Include previous conversation messages.
    for message in chat_history[-6:]:

        if message["role"] == "user":

            messages.append(
                HumanMessage(content=message["content"])
            )

        elif message["role"] == "assistant":

            messages.append(
                AIMessage(content=message["content"])
            )

    # Add the current question exactly once.
    messages.append(
        HumanMessage(content=question)
    )

    # Step 4: Generate answer using Gemini.

    response = llm.invoke(messages)

    answer = response.content

    if not isinstance(answer, str):
        answer = str(answer)

    return answer, sources


# --------------------------------------------------
# Streamlit Application
# --------------------------------------------------

st.set_page_config(
    page_title="Website RAG Chatbot",
    page_icon="💬",
    layout="wide"
)

st.title("Website RAG Chatbot")

st.write(
    "Enter a website URL to create a knowledge base "
    "and start a conversation with its content."
)


# --------------------------------------------------
# Initialize Session State
# --------------------------------------------------

if "retriever" not in st.session_state:

    st.session_state.retriever = None

if "messages" not in st.session_state:

    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! Enter a website URL to get started."
        }
    ]

if "source_url" not in st.session_state:

    st.session_state.source_url = ""

if "document_count" not in st.session_state:

    st.session_state.document_count = 0

if "chunk_count" not in st.session_state:

    st.session_state.chunk_count = 0


# --------------------------------------------------
# Website Input
# --------------------------------------------------

with st.form("website_form"):

    website_url = st.text_input(
        "Enter the website URL",
        placeholder="https://example.com"
    )

    submitted = st.form_submit_button(
        "Build Knowledge Base"
    )


# --------------------------------------------------
# Build Knowledge Base
# --------------------------------------------------

if submitted:

    try:

        with st.spinner("Scraping website and extracting content..."):

            normalized_url = normalize_url(website_url)

            documents = load_documents(normalized_url)

        with st.spinner("Generating embeddings and building vector database..."):

            retriever, chunk_count = get_retriever(documents)

        # Store the newly created retriever.
        st.session_state.retriever = retriever

        st.session_state.source_url = normalized_url

        st.session_state.document_count = len(documents)

        st.session_state.chunk_count = chunk_count

        # Reset previous conversation for the new knowledge base.
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": (
                    "Your knowledge base is ready! "
                    f"I processed {len(documents)} source documents "
                    f"and created {chunk_count} text chunks. "
                    "What would you like to know?"
                )
            }
        ]

        st.success("Knowledge base created successfully!")

    except Exception as error:

        st.error(
            f"Could not build the knowledge base: {error}"
        )


# --------------------------------------------------
# Knowledge Base Information
# --------------------------------------------------

if st.session_state.retriever is not None:

    st.success("Knowledge base is ready.")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Source Documents",
            st.session_state.document_count
        )

    with col2:

        st.metric(
            "Text Chunks",
            st.session_state.chunk_count
        )


# --------------------------------------------------
# Display Chat History
# --------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("sources"):

            with st.expander("Sources used"):

                for source in message["sources"]:

                    st.markdown(
                        f"- [{source}]({source})"
                    )


# --------------------------------------------------
# Chat Input
# --------------------------------------------------

if st.session_state.retriever is not None:

    if user_prompt := st.chat_input(
        "Ask a question about the website..."
    ):

        # Save the previous conversation before adding
        # the current user question.
        previous_history = list(
            st.session_state.messages
        )

        st.session_state.messages.append(
            {
                "role": "user",
                "content": user_prompt
            }
        )

        with st.chat_message("user"):

            st.markdown(user_prompt)

        with st.chat_message("assistant"):

            try:

                with st.spinner(
                    "Searching knowledge base and generating answer..."
                ):

                    response, sources = generate_answer(
                        user_prompt,
                        st.session_state.retriever,
                        previous_history
                    )

                st.markdown(response)

                if sources:

                    with st.expander("Sources used"):

                        for source in sources:

                            st.markdown(
                                f"- [{source}]({source})"
                            )

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": response,
                        "sources": sources
                    }
                )

            except Exception as error:

                st.error(
                    f"Error generating response: {error}"
                )

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": (
                            "Sorry, I encountered an error "
                            "while generating the response."
                        )
                    }
                )

else:

    st.info(
        "Build a knowledge base using a website URL "
        "before starting the conversation."
    )
