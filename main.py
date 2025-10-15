import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print(" Erreur : clé API non trouvée. Vérifie le fichier .env.")
    exit()

llm = ChatGroq(model="llama-3.1-8b-instant", api_key=api_key)

data_folder = "data"
if not os.path.exists(data_folder):
    print(f"Le dossier '{data_folder}' n'existe pas.")
    exit()

files = [f for f in os.listdir(data_folder) if f.endswith(".txt")]
if not files:
    print("Aucun fichier .txt trouvé dans le dossier 'data'.")
    exit()

summaries = []
print(" Lecture et résumé des fichiers...\n")

for filename in files:
    file_path = os.path.join(data_folder, filename)
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    print(f"🔹 Résumé du fichier : {filename}")
    result = llm.invoke(f"Résume ce texte en français de manière claire et concise :\n\n{content}")
    print(result.content)  
    print("-" * 50)

    summaries.append(result.content)

print("\n Génération du résumé global...\n")
all_summaries_text = "\n".join(summaries)
final_result = llm.invoke(f"Fais un résumé global en français à partir de ces textes :\n{all_summaries_text}")

print(" Résumé global :\n")
print(final_result.content)
