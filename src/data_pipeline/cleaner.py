import re
from typing import List, Dict

def clean_text(text: str) -> str:
    """
    Nettoie le texte en supprimant les espaces superflus,
    les caractères spéciaux inutiles ou les sauts de ligne multiples.
    """
    if not isinstance(text, str):
        return ""
        
    # Remplacer les sauts de ligne multiples par un seul
    text = re.sub(r'\n+', '\n', text)
    
    # Remplacer les espaces multiples par un seul
    text = re.sub(r' +', ' ', text)
    
    # Supprimer les caractères de contrôle indésirables (mais garder les retours à la ligne)
    text = ''.join(char for char in text if char.isprintable() or char in ['\n', '\t'])
    
    return text.strip()

def process_and_clean_documents(documents: List[Dict]) -> List[Dict]:
    """
    Prend une liste de documents (issus de pdf_extractor ou sql_extractor),
    nettoie le contenu textuel et retourne les documents propres.
    """
    cleaned_docs = []
    
    for doc in documents:
        content = doc.get("content", "")
        cleaned_content = clean_text(content)
        
        # Ne garder que les documents avec du contenu après nettoyage
        if cleaned_content and len(cleaned_content) > 10: # Éviter les documents trop courts
            cleaned_doc = doc.copy()
            cleaned_doc["content"] = cleaned_content
            cleaned_docs.append(cleaned_doc)
            
    return cleaned_docs
