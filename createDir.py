import os

# Cette ligne magique trouve automatiquement le dossier exact où est enregistré ce fichier script
racine_projet = os.path.dirname(os.path.abspath(__file__))
print(f"Création des dossiers dans : {racine_projet}\n")

# Liste des dossiers du guide
dossiers = [
    "data/raw",
    "data/processed",
    "data/external",
    "docs",
    "journal",
    "notebooks",
    "prompts",
    "reports",
    "figures",
    "src",
    "tests"
]

# Création des dossiers au bon endroit
for dossier in dossiers:
    # On force le chemin absolu à partir de la racine trouvée
    chemin_complet = os.path.join(racine_projet, dossier)
    os.makedirs(chemin_complet, exist_ok=True)
    print(f"Dossier créé : {dossier}")

print("\nL'arborescence a été générée avec succès !")
