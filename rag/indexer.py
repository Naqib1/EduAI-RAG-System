import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

# Define the path for our local vector database
DB_DIR = os.path.join(os.path.dirname(__file__), "vector_store")

def get_embedding_model():
    """
    Loads a multilingual embedding model that works well with Arabic text.
    """
    # This model is lightweight and excellent for Arabic semantic search
    model_name = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    return HuggingFaceEmbeddings(model_name=model_name)

def process_and_store_text(text, source_name="unknown_source"):
    """
    Splits the large text into chunks and stores them in ChromaDB.
    """
    if not text:
        print("No text provided to index.")
        return None

    print(f"Starting to index content from: {source_name}")
    print("1. Splitting text into chunks...")
    
    # Split text into chunks of 1000 characters with 150 characters overlap to keep context
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150,
        separators=["\n\n", "\n", ".", "!", "؟", " ", ""]
    )
    
    chunks = text_splitter.split_text(text)
    print(f"Created {len(chunks)} chunks.")

    print("2. Generating embeddings and storing in ChromaDB... (This might take a few seconds initially to download the model)")
    embeddings = get_embedding_model()
    
    # Create and persist the vector database
    vector_store = Chroma.from_texts(
        texts=chunks,
        embedding=embeddings,
        metadatas=[{"source": source_name} for _ in chunks],
        persist_directory=DB_DIR
    )
    
    print(f"Successfully stored {len(chunks)} chunks in ChromaDB at: {DB_DIR}")
    return vector_store

# Quick test integrating with our scraper
if __name__ == "__main__":
    from scraper import get_educational_content
    
    test_url = "https://ar.wikipedia.org/wiki/%D8%B0%D9%83%D8%A7%D8%A1_%D8%A7%D8%B5%D8%B7%D9%86%D8%A7%D8%B9%D9%8A"
    print("Fetching data using scraper...")
    scraped_text = get_educational_content(url=test_url)
    
    if scraped_text:
        # Pass the scraped text to be chunked and stored
        process_and_store_text(scraped_text, source_name="Wikipedia_AI_Article")