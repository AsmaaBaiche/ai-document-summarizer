import streamlit as st
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("Clé API Groq non trouvée. Vérifie ton fichier .env.")
    st.stop()

llm = ChatGroq(model="llama-3.1-8b-instant", api_key=api_key)

st.set_page_config(page_title=" Résumeur IA", page_icon="✨", layout="wide")

st.title(" Résumeur intelligent de documents")
st.write("Téléverse un ou plusieurs fichiers texte (.txt), et l’IA te fera un résumé clair et un résumé global 💡")

uploaded_files = st.file_uploader("Choisis tes fichiers", type=["txt"], accept_multiple_files=True)

final_result = None

if uploaded_files:
    summaries = []
    st.subheader(" Résumés individuels")

    for file in uploaded_files:
        content = file.read().decode("utf-8")
        with st.spinner(f"Analyse de {file.name}..."):
            result = llm.invoke(f"Résume ce texte en français de manière claire et concise :\n\n{content}")
        st.markdown(f"### 🔹 {file.name}")
        st.write(result.content)
        summaries.append(result.content)
        st.markdown("---")

    if st.button("Générer le résumé global"):
        with st.spinner("Génération du résumé global..."):
            all_summaries = "\n".join(summaries)
            final_result = llm.invoke(f"Fais un résumé global en français à partir de ces textes :\n{all_summaries}")

    if final_result:
        st.subheader(" Résumé global")
        st.success(final_result.content)
