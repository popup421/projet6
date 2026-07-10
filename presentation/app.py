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
# Chemin CSS
# ==========================
CSS_PATH = Path(__file__).resolve().parent / "style.css"


# ==========================
# Configuration Streamlit
# ==========================
st.set_page_config(
    page_title="Projet OpenClassrooms",
    layout="wide"
)


# ==========================
# Chargement CSS
# ==========================
def load_css(file_path):
    if file_path.exists():
        with open(file_path, "r", encoding="utf-8") as f:
            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )
    else:
        st.error(
            f"Le fichier CSS est introuvable à l'adresse : {file_path}"
        )


load_css(CSS_PATH)


# ==========================
# Menu principal horizontal
# ==========================

if "page" not in st.session_state:
    st.session_state.page = "Rapport"

menu = ["Rapport", "Data", "Analyse"]

cols = st.columns(len(menu))

for col, item in zip(cols, menu):
    with col:
        if st.button(
            item,
            key=f"menu_{item}",
            use_container_width=True
        ):
            st.session_state.page = item


page = st.session_state.page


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

# Chaque module gère son menu de gauche
module.run(CONFIG)