import streamlit as st
import pandas as pd


def run(config=None):

    # Chargement des données
    web_path = config["web_csv"]
    erp_path = config["erp_csv"]

    if not web_path.exists():
        st.error(f"Fichier introuvable : {web_path}")
        return

    if not erp_path.exists():
        st.error(f"Fichier introuvable : {erp_path}")
        return

    df_web = pd.read_csv(web_path)
    df_erp = pd.read_csv(erp_path)


    # -------------------------
    # MENU GAUCHE + CONTENU
    # -------------------------

    menu, contenu = st.columns([1, 5])


    with menu:
        view = st.radio(
            "Rapport",
            [
                "Web_suppr",
                "web_corr",
                ...
            ]
        )


    with contenu:

        if view == "Web_suppr":
            st.title("Données Web supprimée ")
            st.dataframe(
                df_web_suppr,
                use_container_width=True
            )

        elif ...