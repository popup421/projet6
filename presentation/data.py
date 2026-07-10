import streamlit as st
import pandas as pd


def run(config=None):
    """Page Data : la table fusionnée."""

    csv_path = config["fusion_csv"]

    if not csv_path.exists():
        st.error(f"Fichier introuvable : {csv_path}")
        return

    df = pd.read_csv(csv_path)

    # -------------------------
    # MENU GAUCHE + CONTENU
    # -------------------------

    menu, contenu = st.columns([1, 5])

    with menu:
        if st.button(
            "Table fusionnée",
            key="data_table",
            use_container_width=True
        ):
            st.session_state.data_selection = "Table fusionnée"

    with contenu:
        st.caption(f"{len(df)} produits")
        st.dataframe(df, use_container_width=True)