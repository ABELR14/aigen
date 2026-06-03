import os
from google import genai
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

try:
    response = client.models.embed_content(
        model='models/embedding-001',
        contents=["Test texte 1", "Test texte 2"]
    )
    print("Type of response:", type(response))
    if hasattr(response, 'embeddings'):
        print(len(response.embeddings))
        print(len(response.embeddings[0].values))
except Exception as e:
    print(e)

try:
    response = client.models.embed_content(
        model='models/text-embedding-004',
        contents=["Test texte 1", "Test texte 2"]
    )
    print("Type of response:", type(response))
    if hasattr(response, 'embeddings'):
        print(len(response.embeddings))
        print(len(response.embeddings[0].values))
except Exception as e:
    print(e)
