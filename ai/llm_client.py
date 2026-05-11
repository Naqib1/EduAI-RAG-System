import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables from .env file
load_dotenv()

def get_llm(temperature=0.3):
    """
    Initialize and return the Groq LLM instance.
    A low temperature (0.3) is used to ensure precise, fact-based responses.
    """
    api_key = os.getenv("GROQ_API_KEY")
    model = os.getenv("GROQ_MODEL")
    llm= ChatGroq(
        groq_api_key=api_key,
        model=model,
        temperature=temperature
    )
    return llm
# Quick test to ensure the connection is working
if __name__ == "__main__":
    llm = get_llm()
    response = llm.invoke("Hello, are you ready to work? Answer briefly in one sentence.")
    print(f"AI Response: {response.content}")