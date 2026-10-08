import os
from dotenv import load_dotenv

from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_pinecone import PineconeVectorStore

load_dotenv()

params = {
    "data_folder": "data",
    "index_name": "resume-bot",
    "embedding_model": "sentence-transformers/all-MiniLM-L6-v2"
}

def ingest_data():

    print("1. Loading personal knowledge files...")

    loader = DirectoryLoader(
        params["data_folder"],
        glob="**/*.txt",
        loader_cls=TextLoader,
        loader_kwargs={"encoding": "utf-8"}
    )

    documents = loader.load()

    print(f"Loaded {len(documents)} files")

    print("2. Adding metadata...")

    for doc in documents:
        source_file = doc.metadata.get("source", "unknown")
        doc.metadata["category"] = source_file.split("/")[-1]

    print("3. Splitting text into chunks...")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=600,
        chunk_overlap=120,
        separators=["\n\n", "\n", ".", " "]
    )

    docs = splitter.split_documents(documents)

    print(f"Created {len(docs)} chunks")

    print("4. Creating embeddings...")

    embeddings = HuggingFaceEmbeddings(
        model_name=params["embedding_model"]
    )

    print("5. Uploading to Pinecone...")

    PineconeVectorStore.from_documents(
        docs,
        embeddings,
        index_name=params["index_name"]
    )

    print("[SUCCESS] Digital Twin knowledge uploaded successfully to Pinecone!")

if __name__ == "__main__":
    ingest_data()