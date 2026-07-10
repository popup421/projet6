import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

redWine = "#473535"

# Menu gauche : liste des diagrammes (issus des blocs #FAIREDIAGRAMME du notebook)
DIAGRAMMES = [
    "Z-score des prix",
    "Pareto des ventes",
    "Stock vs ventes",
]


def run(config=None):
    """Page Analyse : reproduit les 3 diagrammes #FAIREDIAGRAMME sur la table fusionnée."""
    csv_path = config["fusion_csv"]

    if not csv_path.exists():
        st.error(f"Fichier introuvable : {csv_path}")
        return

    df = pd.read_csv(csv_path)

    if "analyse_selection" not in st.session_state:
        st.session_state.analyse_selection = DIAGRAMMES[0]

    # -------------------------
    # MENU GAUCHE + CONTENU
    # -------------------------

    menu, contenu = st.columns([1, 5])

    with menu:
        for nom in DIAGRAMMES:
            if st.button(nom, key=f"analyse_{nom}", use_container_width=True):
                st.session_state.analyse_selection = nom

    with contenu:
        choix = st.session_state.analyse_selection
        if choix == "Z-score des prix":
            _diagramme_zscore(df)
        elif choix == "Pareto des ventes":
            _diagramme_pareto_ventes(df)
        elif choix == "Stock vs ventes":
            _diagramme_stock_ventes(df)


def _diagramme_zscore(df):
    """Histogramme des z-scores du prix."""
    prix = df["price"]
    z_scores = (prix - prix.mean()) / prix.std()

    fig = px.histogram(
        z_scores,
        nbins=90,
        title="Histogramme des z-scores du prix",
        labels={"value": "Z-score"},
        color_discrete_sequence=[redWine],
    )
    fig.update_layout(
        plot_bgcolor="#dddddd",
        paper_bgcolor="#dddddd",
        font=dict(color=redWine),
    )
    st.plotly_chart(fig, use_container_width=True)


def _diagramme_pareto_ventes(df):
    """Courbes de Lorenz / Pareto de la part des ventes (quantités)."""
    d = df.copy()
    total = d["total_sales"].sum()
    d["qte_pc"] = d["total_sales"] / total

    # tri décroissant + part cumulée des produits en abscisse
    d = d.sort_values("qte_pc", ascending=False).reset_index(drop=True)
    x_axis = (d.index + 1) / len(d)

    lorenz = d["qte_pc"].sort_values(ascending=True).cumsum().values      # concentration croissante
    pareto = d["qte_pc"].sort_values(ascending=False).cumsum().values     # concentration décroissante

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=[0, 1], y=[0, 1], name="Égalité parfaite", showlegend=False,
        line=dict(color="#aaaaaa", dash="dash", width=1),
    ))
    fig.add_trace(go.Scatter(
        x=x_axis, y=lorenz, name="Courbe de Lorenz",
        line=dict(color="#cccccc", width=2),
    ))
    fig.add_trace(go.Scatter(
        x=x_axis, y=pareto, name="Courbe de Pareto",
        line=dict(color=redWine, width=4),
    ))
    fig.update_layout(
        title=dict(text="Symétrie des concentrations (Focus Pareto)",
                   font=dict(color=redWine, size=22)),
        xaxis=dict(title="Part cumulée des produits", tickformat=".0%",
                   color=redWine, gridcolor="#f0f0f0"),
        yaxis=dict(title="Part cumulée des ventes", tickformat=".0%",
                   color=redWine, gridcolor="#f0f0f0"),
        legend=dict(font=dict(color=redWine)),
        plot_bgcolor="#dddddd",
        paper_bgcolor="#dddddd",
        hovermode="x unified",
    )
    st.plotly_chart(fig, use_container_width=True)


def _diagramme_stock_ventes(df):
    """Nuage de points stock vs ventes, coloré par type de produit."""
    palette = {
        "Vin": "red",
        "Champagne": "gold",
        "Huile d'olive": "green",
        "Gin": "blue",
        "Whisky": "blue",
        "Cognac": "blue",
    }

    fig = px.scatter(
        df,
        x="total_sales",
        y="stock_quantity",
        color="product_type",
        color_discrete_map=palette,
        opacity=0.8,
        title="Stock vs ventes par type de produit",
    )
    fig.update_layout(
        plot_bgcolor="#dddddd",
        paper_bgcolor="#dddddd",
        font=dict(color=redWine),
    )
    st.plotly_chart(fig, use_container_width=True)
