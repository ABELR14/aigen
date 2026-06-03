from sqlalchemy import create_engine, text
from typing import List, Dict, Any
import pandas as pd

def extract_from_sql(db_uri: str, query: str) -> List[Dict[str, Any]]:
    """
    Se connecte à une base de données SQL via SQLAlchemy,
    exécute une requête et retourne les résultats sous forme de liste de dictionnaires.
    
    Exemple de db_uri: 'sqlite:///data/machinedb.sqlite' ou 'postgresql://user:pass@localhost/db'
    """
    try:
        engine = create_engine(db_uri)
        with engine.connect() as connection:
            result = connection.execute(text(query))
            
            # Utilisation de pandas pour faciliter la conversion en dictionnaires
            df = pd.DataFrame(result.fetchall(), columns=result.keys())
            
            # Convertir chaque ligne en document structuré
            documents = []
            for _, row in df.iterrows():
                row_dict = row.to_dict()
                
                # S'assurer que le contenu est textuel. 
                # À adapter selon le schéma de la base de données.
                # Par exemple, concaténer plusieurs champs texte.
                content = str(row_dict) 
                
                documents.append({
                    "content": content,
                    "metadata": {
                        "source": "sql_database",
                        "query": query
                    }
                })
            
            return documents
            
    except Exception as e:
        print(f"Erreur lors de l'extraction SQL : {e}")
        return []

if __name__ == "__main__":
    # Test simple avec une base SQLite en mémoire
    print("Tester l'extraction...")
    engine = create_engine('sqlite:///:memory:')
    with engine.connect() as conn:
        conn.execute(text("CREATE TABLE interventions (id INTEGER, decription TEXT)"))
        conn.execute(text("INSERT INTO interventions VALUES (1, 'Changement courroie')"))
        conn.execute(text("INSERT INTO interventions VALUES (2, 'Vidange huile moteur')"))
        conn.commit()
    
    docs = extract_from_sql('sqlite:///:memory:', "SELECT * FROM interventions")
    for doc in docs:
        print(doc)
