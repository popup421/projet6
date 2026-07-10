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
}

# ==========================
# Configuration Streamlit
# ==========================

st.set_page_config(
    page_title="Projet OpenClassrooms",
    layout="wide"
)

# ==========================
# Menu principal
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