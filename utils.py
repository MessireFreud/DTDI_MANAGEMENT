from langchain_text_splitters import RecursiveCharacterTextSplitter, MarkdownHeaderTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEndpointEmbeddings
import streamlit as st
import os

@st.cache_resource(show_spinner=False)
def read_and_chunks(path : str):
    
    # 1. Charger ton fichier infos.md
    with open(path, "r", encoding="utf-8") as f:
        texte_complet = f.read()
        
    # 1. On découpe d'abord par grands titres Markdown pour préserver les structures
    headers_to_split_on = [
        ("##", "Header 2"),
        ("###", "Header 3"),
    ]
    markdown_splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_split_on)
    md_docs = markdown_splitter.split_text(texte_complet)
    

    # 2. Configurer le découpeur
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,       # Taille maximale de chaque morceau
        chunk_overlap=100,     # Chevauchement entre deux morceaux
        separators=["\n## ", "\n### ", "\n\n", "\n", " "] # Coupe en priorité aux titres et paragraphes
    )

    # 3. Découper
    documents = text_splitter.create_documents([texte_complet])

    # Pour voir combien de morceaux tu as obtenu :
    print(f"Nombre de morceaux créés : {len(documents)}")
    
    return documents


@st.cache_resource(show_spinner=False)
def cache_db(data_path : str , documents = None):
    
    if documents is None:
        documents = read_and_chunks(data_path)
        
    os.environ["HUGGINGFACEHUB_API_TOKEN"] = st.secrets["TOKEN"]
    
    embeddings = HuggingFaceEndpointEmbeddings(
        model="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
    task="feature-extraction"
    )
    

    # Créer la base de données vectorielle en mémoire
    db = FAISS.from_documents(documents, embeddings)
    
    return db
    


def build_context(question : str , data_path : str ,  documents = None):
   

    # Récupérer la base de donnée
    db = cache_db(data_path=data_path)



    # On récupère les 5 passages les plus pertinents
    docs_pertinents = db.similarity_search(query=question, k=5)

    # 7. Construire le contexte pour ton LLM
    contexte = "\n---\n".join([doc.page_content for doc in docs_pertinents])
    
    return contexte

if __name__ == "__main__":
    
    query = "TAMADAHO S. Angelo Romaric"
    
    print(build_context(question=query , data_path="data/infos.md"))