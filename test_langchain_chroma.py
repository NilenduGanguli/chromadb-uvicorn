import os

import chromadb
from langchain_community.embeddings import FakeEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document


def main() -> None:
    host = os.getenv("CHROMA_HOST", "localhost")
    port = int(os.getenv("CHROMA_PORT", "8000"))
    collection_name = os.getenv("CHROMA_COLLECTION", "langchain_test")

    # Connect to the ChromaDB HTTP server running in the container.
    client = chromadb.HttpClient(host=host, port=port)

    # Use deterministic fake embeddings to avoid external model dependencies.
    embeddings = FakeEmbeddings(size=8)

    vectorstore = Chroma(
        client=client,
        collection_name=collection_name,
        embedding_function=embeddings,
    )

    docs = [
        Document(page_content="hello world"),
        Document(page_content="chromadb on uvicorn"),
        Document(page_content="langchain talks to chroma"),
    ]

    vectorstore.add_documents(docs)

    results = vectorstore.similarity_search("hello", k=2)
    print("Similarity search results:")
    for doc in results:
        print(f"- {doc.page_content}")


if __name__ == "__main__":
    main()
