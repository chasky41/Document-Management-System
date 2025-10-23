import praw
import pandas as pd
import os

# --- Nom du fichier CSV ---
nom_fichier_csv = "donnees_reddit.csv"

# --- Liste de mots-clés à rechercher ---
mots_cles = ["deep learning", "machine learning", "AI"]

# --- Vérifie si le fichier existe déjà ---
if os.path.exists(nom_fichier_csv):
    print(f"🔄 Le fichier '{nom_fichier_csv}' existe. Chargement des données locales...")
    df = pd.read_csv(nom_fichier_csv, sep='\t')
    print("✅ Données chargées avec succès depuis le fichier !")
else:
    print(f"ℹ️ Le fichier '{nom_fichier_csv}' n'a pas été trouvé. Interrogation de l'API Reddit...")

    # --- Connexion à Reddit ---
    reddit = praw.Reddit(
        client_id="0BfSVq8j3MSHnL0TpXmxHw",
        client_secret="GLK9bBdIIuQQ9bVgWvJ-fV2qANDtgA",
        user_agent="Project_py_univ"
    )
    print("Connexion à Reddit réussie :", reddit.read_only)

    # --- Listes pour stocker les données ---
    ids = []
    textes = []
    origines = []

    # --- Recherche pour chaque mot-clé ---
    for theme in mots_cles:
        subreddit_cible = reddit.subreddit("machinelearning")
        print(f"\nRecherche des publications sur le thème '{theme}' dans r/machinelearning...")

        for i, publication in enumerate(subreddit_cible.search(theme, limit=10)):
            if publication.selftext:  # Vérifie qu’il y a du texte
                titre = publication.title
                corps = publication.selftext
                texte_complet = (titre + " " + corps).replace("\n", " ")

                ids.append(f"{theme}_{i}")  # ID unique par mot-clé
                textes.append(texte_complet)
                origines.append("reddit")

    print(f"✅ C'est fait ! {len(textes)} publications ont été récupérées.\n")

    # --- Création du DataFrame ---
    donnees = {
        'id': ids,
        'texte': textes,
        'origine': origines
    }
    df = pd.DataFrame(donnees)
    print("📊 DataFrame créé avec succès.")

    # --- Sauvegarde dans un fichier CSV ---
    df.to_csv(nom_fichier_csv, sep='\t', index=False, encoding='utf-8')
    print(f"💾 Les données ont été sauvegardées dans '{nom_fichier_csv}'")

# --- Partie 3 : Manipulation des données ---
print("\n\n--- DÉBUT DE LA PARTIE 3 : MANIPULATION DES DONNÉES ---\n")

# 3.1 - Taille du corpus
taille_corpus = len(df)
print(f"3.1 - Taille du corpus : Il y a {taille_corpus} documents.\n")

# 3.2 - Analyse du nombre de mots et de phrases par document
print("3.2 - Analyse du nombre de mots et de phrases par document :")
for index, row in df.iterrows():
    doc_id = row['id']
    texte = row['texte']

    nb_mots = len(texte.split())
    nb_phrases = len(texte.split('.'))

    print(f"  - Document {doc_id}: {nb_mots} mots, {nb_phrases} phrases.")
print("")

# 3.3 - Suppression des documents trop courts
taille_avant_suppression = len(df)
df = df[df['texte'].str.len() >= 20]
taille_apres_suppression = len(df)
print(f"3.3 - Suppression des documents de moins de 20 caractères.")
print(f"      Taille avant : {taille_avant_suppression} -> Taille après : {taille_apres_suppression} documents.\n")

# 3.4 - Création d'une chaîne unique
chaine_unique = " ".join(df['texte'])
print("3.4 - Création d'une chaîne de caractères unique avec tous les documents.")
print("      Voici les 500 premiers caractères de cette chaîne :")
print(chaine_unique[:500] + "...")
