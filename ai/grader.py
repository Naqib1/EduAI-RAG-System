import os
import sys

# Add the parent directory to Python path so we can import from other modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from ai.llm_client import get_llm
from rag.indexer import get_embedding_model, DB_DIR

def grade_student_answer(question, student_answer):
    """
    Evaluates a student's answer against the official curriculum stored in ChromaDB.
    Returns a score and constructive feedback.
    """
    # 1. Load the vector database to find the factual context for the question
    embeddings = get_embedding_model()
    vector_store = Chroma(persist_directory=DB_DIR, embedding_function=embeddings)
    
    print(f"Retrieving correct information for the question: '{question}'...")
    # Fetch top 3 chunks related to the question
    docs = vector_store.similarity_search(question, k=3)
    context = "\n\n".join([doc.page_content for doc in docs])
    
    if not context:
        return "Error: Could not find curriculum context to grade this question fairly."

    # 2. Prepare the prompt for the Grader AI
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a strict but fair Teacher AI. 
        Your job is to grade the 'Student Answer' based ONLY on the 'Curriculum Context'.
        
        Instructions:
        1. Compare the student's answer to the facts in the context.
        2. Assign a score out of 10 (e.g., 8/10).
        3. Provide short, constructive feedback explaining why they got this score, pointing out any missing or incorrect information.
        4. Output the feedback in the same language as the student's answer.
        
        Curriculum Context:
        {context}"""),
        ("human", "Question: {question}\nStudent Answer: {student_answer}")
    ])
    
    # 3. Send to Llama 4
    print("Evaluating the answer using Llama 4...")
    # Low temperature (0.1) because grading should be highly logical and factual, not creative
    llm = get_llm(temperature=0.1) 
    chain = prompt | llm
    
    response = chain.invoke({
        "context": context,
        "question": question,
        "student_answer": student_answer
    })
    
    return response.content

# Quick test with a fake student answer
if __name__ == "__main__":
    # Question based on our earlier AI Wikipedia scrape
    test_question = "What is artificial intelligence?"
    
    # Let's test with a partially correct answer to see how it grades
    test_student_answer = "Artificial intelligence is a field of computer science that aims to create machines that can perform tasks that typically require human intelligence."
    
    print(f"Question: {test_question}")
    print(f"Student Answer: {test_student_answer}\n")
    print("--- Grading in progress ---\n")
    
    evaluation_result = grade_student_answer(
        question=test_question, 
        student_answer=test_student_answer
    )
    
    print(evaluation_result)