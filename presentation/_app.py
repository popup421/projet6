import streamlit as st
import importlib
from pathlib import Path

# ==========================
# Chemins des fichiers
# ==========================
BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG = {
    "fusion_csv": (BASE_DIR / "nettoyage" / "fusion.csv").resolve(),
    "web_csv": (BASE_DIR / "nettoyage" / "web_nettoye.csv").resolve(),
    "erp_csv": (BASE_DIR / "nettoyage" / "erp_nettoye.csv").resolve(),
    "liaison_csv": (BASE_DIR / "nettoyage" / "liaison_nettoyee.csv").resolve(),
    "nettoyage_dir": (BASE_DIR / "nettoyage").resolve(),
}

# ==========================
# Configuration Streamlit
# ==========================
st.set_page_config(
    page_title="Projet OpenClassrooms",
    layout="wide"
)

# ==========================
# Style CSS Personnalisé
# ==========================
st.markdown("""
    <style>
        /* Conteneur global de la barre de navigation */
        div[data-testid="stRadio"] > div {
            background-color: #f0f2f6; /* Fond gris clair */
            padding: 10px 20px;
            border-radius: 10px;
            display: flex;
            justify-content: space-around;
            gap: 15px;
        }
        
        /* Cacher le bouton radio d'origine (le rond) */
        div[data-testid="stRadio"] label[data-testid="stWidgetLabel"] {
            display: none;
        }
        div[data-testid="stRadio"] gap {
            gap: 0px;
        }
        div[data-testid="stRadio"] input[type="radio"] {
            display: none;
        }
        
        /* Stylisation des options (labels) */
        div[data-testid="stRadio"] label {
            background-color: transparent !important;
            padding: 12px 30px !important;
            border-radius: 8px !important;
            cursor: pointer;
            transition: all 0.3s ease-in-out !important;
            font-size: 20px !important; /* Augmentation de la taille du texte */
            font-weight: 600 !important;
            color: #31333F !important;
            border: none !important;
            box-shadow: none !important;
        }
        
        /* Animation au survol (Hover) */
        div[data-testid="stRadio"] label:hover {
            background-color: #e0e4ec !important; /* Gris un peu plus foncé au survol */
            transform: translateY(-2px); /* Léger effet de soulèvement */
            color: #ff4b4b !important; /* Changement de couleur optionnel au survol */
        }
        
        /* Style de l'élément sélectionné actif */
        div[data-testid="stRadio"] [data-checked="true"] label {
            background-color: #ffffff !important; /* Fond blanc pour l'onglet actif */
            color: #ff4b4b !important; /* Couleur de texte active (Rouge Streamlit) */
            box-shadow: 0px 4px 10px rgba(0, 0, 0, 0.05) !important; /* Ombre légère */
        }
    </style>
""", unsafe_allow_html=True)

# ==========================
# Menu principal (Boutons radio stylisés)
# ==========================
page = st.radio(
    "",
    ["Rapport", "Data", "Analyse"],
    horizontal=True,
    label_visibility="collapsed"
)

st.divider()

# ==========================
# Chargement de la page
# ==========================
PAGES = {
    "Rapport": "rapport",
    "Data": "data",
    "Analyse": "analyse"
}

module = importlib.import_module(PAGES[page])
# Chaque module gère lui-même son menu de gauche
module.run(CONFIG)