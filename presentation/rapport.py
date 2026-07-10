import streamlit as st
import pandas as pd


def run(config=None):
    """Page Rapport : liste tous les fichiers _suppr et _corr de ../nettoyage.

    Menu gauche = liste des fichiers ; contenu = tableau du fichier choisi.
    """

    dossier = config["nettoyage_dir"]

    if not dossier.exists():
        st.error(f"Dossier introuvable : {dossier}")
        return

    fichiers = sorted(
        f for f in dossier.glob("*.csv")
        if f.stem.endswith("_suppr") or f.stem.endswith("_corr")
    )

    if not fichiers:
        st.info(
            "Aucun fichier _suppr / _corr trouvé. "
            "Lancez d'abord les notebooks de nettoyage puis de fusion."
        )
        return

    noms_fichiers = [f.name for f in fichiers]

    # Initialisation du fichier sélectionné
    if "rapport_selection" not in st.session_state:
        st.session_state.rapport_selection = noms_fichiers[0]

    # -------------------------
    # MENU GAUCHE + CONTENU
    # -------------------------

    menu, contenu = st.columns([1, 5])

    with menu:
        for nom in noms_fichiers:
            if st.button(
                nom,
                key=f"rapport_{nom}",
                use_container_width=True
            ):
                st.session_state.rapport_selection = nom

    with contenu:
        choix = st.session_state.rapport_selection
        chemin = dossier / choix

        try:
            df = pd.read_csv(chemin)
            st.caption(f"{len(df)} lignes")
            st.dataframe(df, use_container_width=True)

        except Exception as e:
            st.error(f"Impossible de lire {chemin} : {e}")