import streamlit as st
import pandas as pd

st.set_page_config(page_title="Arbitrage Salarié vs Freelance", layout="wide")

st.title("⚖️ Arbitrage : Salarié vs Sous-traitance")
st.markdown("Comparez la rentabilité réelle entre l'embauche et le recours à un freelance.")

# --- BARRE LATÉRALE : PARAMÈTRES FIXES ---
with st.sidebar:
    st.header("⚙️ Paramètres Généraux")
    tjm_client = st.number_input("TJM Vendu au Client (€)", value=600, step=10)
    jours_mission = st.number_input("Durée estimée (jours)", value=218)
    st.divider()
    jours_an = 218
    coeff_charges = st.slider("Coeff. Charges Patronales", 1.3, 1.7, 1.5)

# --- COLONNES DE COMPARAISON ---
col_sal, col_free = st.columns(2)

with col_sal:
    st.header("🏠 Option Salarié")
    salaire_brut = st.number_input("Salaire Brut Annuel (€)", value=45000, step=500)
    inter_contrat = st.slider("Risque Inter-contrat (jours/an)", 0, 40, 10)
    
    # Calculs Salarié
    cout_fixe_annuel = salaire_brut * coeff_charges
    cjm_salarie = cout_fixe_annuel / (jours_an - inter_contrat)
    marge_euro_sal = tjm_client - cjm_salarie
    marge_percent_sal = (marge_euro_sal / tjm_client) * 100
    profit_total_sal = marge_euro_sal * jours_mission

    st.metric("Marge / jour", f"{int(marge_euro_sal)} €")
    st.metric("Taux de Marge", f"{marge_percent_sal:.1f} %")

with col_free:
    st.header("🚀 Option Freelance")
    tjm_achat = st.number_input("TJM Achat Freelance (€)", value=450, step=10)
    st.write("\n" * 4) # Espace pour aligner
    
    # Calculs Freelance
    marge_euro_free = tjm_client - tjm_achat
    marge_percent_free = (marge_euro_free / tjm_client) * 100
    profit_total_free = marge_euro_free * jours_mission

    st.metric("Marge / jour", f"{int(marge_euro_free)} €")
    st.metric("Taux de Marge", f"{marge_percent_free:.1f} %")

# --- VERDICT ---
st.divider()
st.subheader("📊 Verdict Financier")

delta = profit_total_sal - profit_total_free
if delta > 0:
    st.success(f"L'option **Salarié** génère **{int(delta):,} €** de profit supplémentaire sur la mission.".replace(',', ' '))
else:
    st.warning(f"L'option **Freelance** est plus rentable de **{int(abs(delta)):,} €** sur la mission.".replace(',', ' '))

# Petit tableau récap
data = {
    "Indicateur": ["Profit Total Mission", "Coût Journalier (CJM)", "Risque porté par"],
    "Salarié": [f"{int(profit_total_sal)} €", f"{int(cjm_salarie)} €", "L'Entreprise"],
    "Freelance": [f"{int(profit_total_free)} €", f"{int(tjm_achat)} €", "Le Freelance"]
}
st.table(pd.DataFrame(data))
