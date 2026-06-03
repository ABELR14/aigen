import streamlit as st
import os
import time

# Importer les modules du POC
from src.data_pipeline.pdf_extractor import process_pdf_directory
from src.data_pipeline.cleaner import process_and_clean_documents
from src.rag.vector_db import add_documents_to_collection, search_documents
from src.llm.gemini_assistant import generate_answer

# Configuration de la page
st.set_page_config(
    page_title="Assistant Maintenance Prédictive",
    page_icon="🔧",
    layout="wide"
)

# Fonction pour indexer les documents existants
@st.cache_data
def ingest_data():
    """Ingère les données depuis les dossiers /data et les ajoute à ChromaDB."""
    with st.spinner("Analyse et Ingestion des documents en cours..."):
        # Extraire les PDF
        pdf_docs = process_pdf_directory("data/pdfs")
        
        # Nettoyer
        cleaned_docs = process_and_clean_documents(pdf_docs)
        
        # Ajouter à ChromaDB si on a des documents
        if cleaned_docs:
            add_documents_to_collection(cleaned_docs)
            return len(cleaned_docs)
        return 0

# UI Principale
st.title("🔧 Assistant Intelligent de Maintenance")
st.markdown("Posez vos questions sur les procédures d'intervention et manuels techniques.")

# Sidebar
with st.sidebar:
    st.header("Gestion des Connaissances")
    st.markdown("Indexation des documents du dossier `data/pdfs`.")
    if st.button("Lancer l'Ingestion (PDFs)"):
        nb_docs = ingest_data()
        st.success(f"{nb_docs} pages/documents indexés avec succès dans la base vectorielle.")

# Initialisation de l'historique du chat
if "messages" not in st.session_state:
    st.session_state.messages = []

# Affichage de l'historique
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Zone de saisie
if prompt := st.chat_input("Votre question (ex: Comment faire la vidange d'huile ?)"):
    # Affichage de la question utilisateur
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Recherche vectorielle et réponse Gemini
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        
        # 1. Retrieval
        with st.spinner("Recherche dans la documentation..."):
            retrieved_docs = search_documents(prompt, n_results=3)
            time.sleep(0.5) # Petit délai visuel
            
        # 2. Generation LLM
        with st.spinner("Rédaction de la réponse avec Gemini..."):
            if retrieved_docs:
                full_response = generate_answer(prompt, retrieved_docs)
                
                # Ajouter un onglet "Sources" pour plus de transparence (optionnel)
                with st.expander("Voir les extraits de documentation (Sources)"):
                    for i, doc in enumerate(retrieved_docs):
                        st.markdown(f"**Source {i+1}: {doc['metadata'].get('source', '')} - Page {doc['metadata'].get('page', '')}**")
                        st.text(doc['content'][:250] + "...")
            else:
                full_response = "Je n'ai pas trouvé assez d'informations pertinentes dans ma base documentaire."
            
            message_placeholder.markdown(full_response)
            st.session_state.messages.append({"role": "assistant", "content": full_response})
