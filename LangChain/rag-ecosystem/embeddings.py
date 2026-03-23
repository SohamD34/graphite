import os
from dotenv import load_dotenv
# from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_openai import OpenAIEmbeddings
from langchain_ollama import OllamaEmbeddings

load_dotenv()

def embeddings(model_service:str):
    
    match model_service:
        case "Ollama":
            embed_model = OllamaEmbeddings(model='llama3.2:latest') 
        case "OpenAI":
            embed_model = OpenAIEmbeddings(model='gpt-3.5-turbo', api_key=os.environ['OPENAI_API_KEY'])
    
    return embed_model


if __name__ == '__main__':
    print(embeddings("Ollama"))