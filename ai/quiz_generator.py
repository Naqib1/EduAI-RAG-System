import os
import sys

# Add the parent directory to Python path so we can import from other modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from ai.llm_client import get_llm
from rag.indexer import get_embedding_model, DB_DIR

def generate_quiz(topic, num_questions=3, difficulty="medium"):
    """
    Generates a multiple-choice quiz based on the stored educational content using RAG.
    """
    # 1. Load the vector database to get context about the specific topic
    embeddings = get_embedding_model()
    vector_store = Chroma(persist_directory=DB_DIR, embedding_function=embeddings)
    
    print(f"Searching curriculum for topic: '{topic}'...")
    # Fetching top 4 chunks to give the LLM enough material to create questions
    docs = vector_store.similarity_search(topic, k=4)
    context = "\n\n".join([doc.page_content for doc in docs])
    
    if not context:
        return "Error: Could not find enough context in the curriculum to generate a quiz for this topic."

    # 2. Prepare the prompt for the Teacher AI
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are an expert Teacher AI assistant. 
        Your task is to generate a quiz based ONLY on the provided 'Curriculum Context'.
        
        Requirements:
        - Create {num_questions} multiple-choice questions.
        - Difficulty level: {difficulty}.
        - For each question, provide 4 options labeled (A, B, C, D).
        - At the end of the quiz, provide a clear 'Answer Key' with the correct option and a brief explanation based on the text.
        - Output the quiz in the same language as the requested topic.
        - Do NOT include information outside of the provided context.
        
        Curriculum Context:
        {context}"""),
        ("human", "Please generate a quiz about: {topic}")
    ])
    
    # 3. Send the request to Llama 4
    print("Generating the quiz using Llama 4...")
    # Using a slightly higher temperature (0.5) to allow creativity in formulating questions
    llm = get_llm(temperature=0.5) 
    chain = prompt | llm
    
    response = chain.invoke({
        "context": context,
        "topic": topic,
        "num_questions": num_questions,
        "difficulty": difficulty
    })
    
    return response.content

# Quick test generating a quiz based on the Wikipedia text we scraped earlier
if __name__ == "__main__":
    test_topic = "artificial intelligence"
    print(f"--- Starting Quiz Generation for: {test_topic} ---\n")
    
    # You can easily change the number of questions and difficulty level here
    quiz_output = generate_quiz(topic=test_topic, num_questions=3, difficulty="medium")
    
    print("\n================ FINAL QUIZ ================\n")
    print(quiz_output)
    print("\n============================================")