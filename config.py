import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

def load_settings():
    load_dotenv()
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("API KEY NOT FOUND!")
    model = os.getenv("GROQ_MODEL" , "openai/gpt-oss-120b")

    return api_key, model

def create_llm():

    api_key , model = load_settings()
    llm = ChatGroq(model=model, api_key=api_key, temperature=0.1)

    return llm

if __name__ == "__main__":
    llm = create_llm()
    response = llm.invoke("This is a testing connection prompt")
    print(response.content)