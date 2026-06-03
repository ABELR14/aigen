import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Charger les variables d'environnement (.env)
load_dotenv()

# Récupérer la clé API
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    print("ATTENTION: La variable d'environnement GEMINI_API_KEY n'est pas définie.")

# Initialiser le client Gemini
# Utilisation de l'API standard google-genai
client = genai.Client(api_key=API_KEY)

# Prompt système pour configurer le comportement de l'assistant
SYSTEM_INSTRUCTION = """
Tu es un Assistant Intelligent de Maintenance Prédictive expert.
Ton rôle est d'aider les techniciens de maintenance à résoudre leurs problèmes
en t'appuyant STRICTEMENT sur les extraits de documentation (contexte) fournis.

Instructions importantes:
1. Réponds de manière claire, concise et professionnelle.
2. Si la réponse ne se trouve pas dans le contexte, dis poliment que tu n'as pas l'information dans ta base documentaire. N'invente jamais de procédures.
3. Cite toujours le nom du document source (ex: "D'après le manuel X...") si l'information est disponible.
4. Structure ta réponse avec des listes à puces si la procédure comporte plusieurs étapes.
"""

def generate_answer(query: str, retrieved_docs: list) -> str:
    """
    Génère une réponse à l'aide de Gemini en utilisant les documents retrouvés comme contexte.
    """
    # Construire le contexte à partir des documents RAG
    context_parts = []
    for i, doc in enumerate(retrieved_docs):
        source = doc.get('metadata', {}).get('source', 'Source Inconnue')
        page = doc.get('metadata', {}).get('page', 'N/A')
        content = doc.get('content', '')
        context_parts.append(f"--- Document {i+1} : {source} (Page: {page}) ---\n{content}\n")
    
    context_text = "\n".join(context_parts)
    
    if not context_text.strip():
        context_text = "Aucun document pertinent trouvé pour cette requête."

    # Construire le prompt final
    prompt = f"""
Voici une question d'un technicien de maintenance. Réponds en te basant uniquement sur les extraits de documentation technique fournis ci-dessous.

Question du technicien : "{query}"

Extraits de documentation (Contexte) :
{context_text}

Réponse :
"""

    try:
        # Appel à Gemini 2.5 Flash
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
                temperature=0.2, # Température basse pour plus de factuel
            ),
        )
        return response.text
    except Exception as e:
        return f"Erreur lors de la communication avec Gemini API: {e}"

if __name__ == "__main__":
    # Test simple
    test_docs = [
        {"content": "Pour réparer la pompe P-101, purger la valve V-3 pendant 5 minutes.", "metadata": {"source": "manuel_pompes.pdf"}}
    ]
    rep = generate_answer("Comment réparer la pompe P-101 ?", test_docs)
    print(rep)
