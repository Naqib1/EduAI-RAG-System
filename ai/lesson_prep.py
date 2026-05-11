import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from ai.llm_client import get_llm
from rag.indexer import get_embedding_model, DB_DIR

def prepare_lesson(topic):
    """
    Prepares a structured lesson plan and teaching materials for the teacher 
    based on the official curriculum in ChromaDB.
    """
    embeddings = get_embedding_model()
    vector_store = Chroma(persist_directory=DB_DIR, embedding_function=embeddings)
    
    print(f"Retrieving curriculum material for lesson: '{topic}'...")
    docs = vector_store.similarity_search(topic, k=5) # سحبنا 5 قطع عشان الماتريال تكون دسمة
    context = "\n\n".join([doc.page_content for doc in docs])
    
    if not context:
        return "Error: Could not find curriculum material to prepare this lesson."

    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are an expert Teacher Assistant AI. 
        Your task is to prepare the teaching material for the teacher based ONLY on the 'Curriculum Context'.
        
        Format the output clearly for the teacher as follows:
        1. 🎯 Lesson Objectives (أهداف الدرس)
        2. 📖 Content to Explain (محتوى الشرح مقسم لنقاط واضحة)
        3. 💡 Key Examples (أمثلة من المنهج لتوضيح الفكرة)
        4. 📝 Quick Summary (ملخص سريع لختام الحصة)
        
        Output the lesson plan in the same language as the requested topic.
        
        Curriculum Context:
        {context}"""),
        ("human", "Prepare the teaching material for this lesson topic: {topic}")
    ])
    
    llm = get_llm(temperature=0.2) 
    chain = prompt | llm
    
    response = chain.invoke({"context": context, "topic": topic})
    return response.content
if __name__ == "__main__":
    test_topic = "artificial intelligence"
    print(f"--- Preparing Lesson for: {test_topic} ---\n")
    
    lesson_material = prepare_lesson(test_topic)
    
    print(f"\n--- Prepared Lesson Material ---\n{lesson_material}")
    print("\n============================================")