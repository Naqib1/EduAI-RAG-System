import os
import sys

# Add the parent directory to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from ai.llm_client import get_llm
from rag.indexer import get_embedding_model, DB_DIR

def generate_study_plan(student_name, subject, weak_points):
    """
    Generates a personalized study plan for a student based on their weak points
    and the official curriculum stored in ChromaDB.
    """
    # 1. Load the vector database to find relevant curriculum content
    embeddings = get_embedding_model()
    vector_store = Chroma(persist_directory=DB_DIR, embedding_function=embeddings)
    
    print(f"Retrieving curriculum context for subject: '{subject}'...")
    # Fetch top chunks related to the subject to build the plan from real data
    docs = vector_store.similarity_search(subject, k=4)
    context = "\n\n".join([doc.page_content for doc in docs])
    
    if not context:
        return "Error: Could not find curriculum context to build a study plan."

    # 2. Prepare the prompt for the Academic Advisor AI
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are an expert Academic Advisor AI. 
        Create a structured Study Plan for the student based ONLY on the provided 'Curriculum Context'.
        
        Requirements:
        - Student Name: {student_name}
        - Subject/Topic: {subject}
        - Areas needing improvement: {weak_points}
        - Organize the study plan into actionable steps or days (e.g., Day 1, Day 2).
        - Recommend specific concepts to read/review exclusively from the provided context.
        - Add a brief 'Performance Report' summary at the end for the teacher/parent.
        - Output the plan in the same language as the inputs.
        - Keep the tone encouraging and professional.
        
        Curriculum Context:
        {context}"""),
        ("human", "Generate a study plan and report for {student_name} focusing on {weak_points} in {subject}.")
    ])
    
    # 3. Send to Llama 4
    print("Drafting the study plan and report using Llama 4...")
    llm = get_llm(temperature=0.4) # Slightly creative to organize a good schedule
    chain = prompt | llm
    
    response = chain.invoke({
        "context": context,
        "student_name": student_name,
        "subject": subject,
        "weak_points": weak_points
    })
    
    return response.content

# Quick test generating a plan based on our stored AI curriculum
if __name__ == "__main__":
    test_student = "ahmed"
    test_subject = "artificial intelligence"
    test_weak_points = "applications of artificial intelligence in daily life"
    
    print(f"--- Generating Study Plan for {test_student} ---\n")
    
    plan_output = generate_study_plan(
        student_name=test_student, 
        subject=test_subject, 
        weak_points=test_weak_points
    )
    
    print(plan_output)