
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("LLM_API_KEY")
)

model = os.getenv("LLM_MODEL", "").strip()
model = model.removeprefix("models/")
print("Conversando com o Gemini...")

response = client.models.generate_content(
    model=model,
    contents="Ola Gemini! Voce esta funcionando? Responda em portugues."
)

print("\nResposta do Gemini:")
print(response.text)
