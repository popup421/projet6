import streamlit as st
import pandas as pd


def run(config=None):

    csv_path = config["fusion_csv"]

    if not csv_path.exists():
        st.error(f"Fichier introuvable : {csv_path}")
        return

    df = pd.read_csv(csv_path)

    st.title("Données fusionnées")

    # st.dataframe(
        # df,
        # use_container_width=True
    # )
    st.dataframe(df, width="stretch")

