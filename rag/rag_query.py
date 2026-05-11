import os
import sys

# Add the parent directory to Python path so we can import from the 'ai' folder
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from ai.llm_client import get_llm
from rag.indexer import get_embedding_model, DB_DIR

def get_answer(query):
    """
    Searches the vector database for relevant information and uses Llama 4 to answer.
    """
    # 1. Load the vector database and embedding model
    embeddings = get_embedding_model()
    vector_store = Chroma(persist_directory=DB_DIR, embedding_function=embeddings)
    
    # 2. Search for the top 3 most relevant chunks (Context)
    print("Searching the database for context...")
    docs = vector_store.similarity_search(query, k=3)
    context = "\n\n".join([doc.page_content for doc in docs])
    
    if not context:
        return "Sorry, I couldn't find enough information in the curriculum to answer this question."

    # 3. Prepare the Prompt for Llama 4
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are an intelligent educational assistant for teachers and students. 
        Answer the user's question based ONLY on the 'Available Context' below. 
        If the answer is not contained in the context, say 'I don't know' and do not guess.
        Answer in the same language as the user's question.
        
        Available Context:
        {context}"""),
        ("human", "{query}")
    ])
    
    # 4. Send the query and context to the LLM to generate the answer
    print("Generating answer using Llama 4...")
    llm = get_llm(temperature=0.1) # Low temperature to prevent hallucination
    chain = prompt | llm
    
    response = chain.invoke({"context": context, "query": query})
    return response.content

# Quick test searching for Artificial Intelligence from our stored chunks
if __name__ == "__main__":
    test_query = "What is artificial intelligence in short?"
    print(f"Question: {test_query}\n")
    
    answer = get_answer(test_query)
    
    print(f"\n--- AI Answer ---\n{answer}")