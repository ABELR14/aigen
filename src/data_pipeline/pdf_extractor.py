import os
import fitz  # PyMuPDF
from typing import List, Dict

def extract_text_from_pdf(pdf_path: str) -> List[Dict]:
    """
    Extrait le texte d'un fichier PDF page par page.
    Retourne une liste de dictionnaires contenant le texte et la métadonnée (numéro de page).
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"Le fichier {pdf_path} n'existe pas.")

    documents = []
    try:
        doc = fitz.open(pdf_path)
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            text = page.get_text("text").strip()
            
            # Découper le texte en paragraphes pour une meilleure granularité TF-IDF
            paragraphs = text.split('\n\n')
            current_chunk = ""
            
            for para in paragraphs:
                para = para.strip()
                if not para:
                    continue
                    
                # Si le paragraphe est court, l'ajouter au chunk courant
                if len(current_chunk) + len(para) < 500:
                    current_chunk += "\n" + para if current_chunk else para
                else:
                    # Enregistrer le chunk plein
                    if current_chunk:
                        documents.append({
                            "content": current_chunk.strip(),
                            "metadata": {
                                "source": os.path.basename(pdf_path),
                                "page": page_num + 1
                            }
                        })
                    # Commencer un nouveau chunk
                    current_chunk = para
            
            # Ajouter le dernier chunk restant de la page
            if current_chunk:
                documents.append({
                    "content": current_chunk.strip(),
                    "metadata": {
                        "source": os.path.basename(pdf_path),
                        "page": page_num + 1
                    }
                })
                
        doc.close()
    except Exception as e:
        print(f"Erreur lors de la lecture du PDF {pdf_path}: {e}")
        
    return documents

def process_pdf_directory(directory_path: str) -> List[Dict]:
    """
    Traite tous les fichiers PDF d'un répertoire donné.
    """
    all_documents = []
    if not os.path.exists(directory_path):
        print(f"Le répertoire {directory_path} n'existe pas.")
        return all_documents

    for filename in os.listdir(directory_path):
        if filename.lower().endswith(".pdf"):
            pdf_path = os.path.join(directory_path, filename)
            all_documents.extend(extract_text_from_pdf(pdf_path))
            
    return all_documents

if __name__ == "__main__":
    # Test simple
    docs = process_pdf_directory("data/pdfs")
    print(f"Extrait {len(docs)} pages/documents au total.")
