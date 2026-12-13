"""Suivi de candidatures (application testée). Lancer : streamlit run app.py"""

import os
from pathlib import Path

import pandas as pd
import streamlit as st

# Les tests remplacent ce chemin par une copie temporaire.
FICHIER = Path(os.environ.get("SUIVI_CSV", Path(__file__).parent / "data_demo.csv"))
STATUTS = ["À envoyer", "Envoyée", "Entretien passé", "Offre", "Refusée"]

st.set_page_config(page_title="Suivi des candidatures", layout="wide")
st.title("Suivi des candidatures")

if "donnees" not in st.session_state:
    st.session_state.donnees = pd.read_csv(FICHIER, dtype=str, encoding="utf-8").fillna("")

zone_metriques = st.container()
edite = st.data_editor(
    st.session_state.donnees,
    num_rows="dynamic",
    hide_index=True,
    width="stretch",
    column_config={
        "Entreprise": st.column_config.TextColumn(required=True),
        "Statut": st.column_config.SelectboxColumn(options=STATUTS, default="À envoyer", required=True),
    },
)

with zone_metriques:
    comptes = edite["Statut"].value_counts()
    for colonne, statut in zip(st.columns(len(STATUTS)), STATUTS):
        colonne.metric(statut, int(comptes.get(statut, 0)), border=True)

if st.button("Enregistrer", type="primary"):
    edite.to_csv(FICHIER, index=False, encoding="utf-8")
    st.success("Enregistré.")
