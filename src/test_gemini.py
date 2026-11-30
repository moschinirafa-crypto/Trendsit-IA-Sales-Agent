
import os
from dotenv import load_dotenv
from google import genai

# Ler as informacoes do arquivo .env
load_dotenv()

# Pegar nossa chave secreta
api_key = os.getenv("LLM_API_KEY")

# Conectar ao Gemini
client = genai.Client(api_key=api_key)

# Perguntar quais modelos estao disponiveis
print("\nModelos disponiveis na sua conta:\n")

for model in client.models.list():
    print(model.name)
