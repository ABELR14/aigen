import os
import pickle
from typing import List, Dict
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Chemins locaux pour stocker notre "base vectorielle" simplifiée
DB_PATH = "data/tfidf_db.pkl"

def get_or_create_collection(collection_name: str = "maintenance_docs"):
    if os.path.exists(DB_PATH):
        with open(DB_PATH, 'rb') as f:
            return pickle.load(f)
    return {"documents": [], "vectorizer": TfidfVectorizer(), "tfidf_matrix": None}

def save_collection(db):
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with open(DB_PATH, 'wb') as f:
        pickle.dump(db, f)

def add_documents_to_collection(documents: List[Dict], collection_name: str = "maintenance_docs"):
    if not documents:
        print("Aucun document à ajouter.")
        return

    db = get_or_create_collection(collection_name)
    
    # Ajouter les nouveaux documents
    added_count = 0
    for doc in documents:
        db["documents"].append({
            "content": doc["content"],
            "metadata": doc.get("metadata", {})
        })
        added_count += 1
        
    texts = [d["content"] for d in db["documents"]]
    
    print("Génération de l'index TF-IDF...")
    db["tfidf_matrix"] = db["vectorizer"].fit_transform(texts)
    
    save_collection(db)
    print(f"{added_count} documents ajoutés avec succès. (Total: {len(db['documents'])})")

def search_documents(query: str, n_results: int = 3, collection_name: str = "maintenance_docs") -> List[Dict]:
    db = get_or_create_collection(collection_name)
    
    if not db["documents"] or db["tfidf_matrix"] is None:
        print("Base vide ou non initialisée.")
        return []
        
    # Transformer la requête en vecteur
    query_vec = db["vectorizer"].transform([query])
    similarities = cosine_similarity(query_vec, db["tfidf_matrix"]).flatten()
    
    # Récupérer les top N avec les scores les plus hauts
    top_indices = similarities.argsort()[-n_results:][::-1]
    
    results = []
    for idx in top_indices:
        if similarities[idx] > 0.01: # Seuil minimum de pertinence
            results.append({
                "content": db["documents"][idx]["content"],
                "metadata": db["documents"][idx]["metadata"],
                "distance": 1.0 - similarities[idx] # Distance inversée pour compatibilité RAG
            })
            
    return results

if __name__ == "__main__":
    # Test simple
    docs_test = [
        {"content": "Pour changer la courroie de la machine à café, il faut d'abord la débrancher.", "metadata": {"source": "manuel.pdf"}},
        {"content": "L'entretien régulier de la batterie garantit une bonne longévité.", "metadata": {"source": "batterie.pdf"}}
    ]
    
    # Nettoyer l'ancienne base s'il y en a une
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
        
    print("Test d'ajout...")
    add_documents_to_collection(docs_test)
    
    print("\nTest de recherche:")
    res = search_documents("Comment changer une courroie ?", n_results=1)
    for r in res:
        print(f"Trouvé: {r['content']} (Score: {1 - r['distance']:.2f})")
