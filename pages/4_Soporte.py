import streamlit as st

st.set_page_config(
    page_title="Soporte CSC",
    page_icon="mtg.png",
    layout="wide"
)

st.title("Soporte CSC")
st.caption("Accesos directos a reportes y a carga de soporte proactivo")

st.subheader("Reportes CSC - Soporte Proactivo")
# =====================================================
# ACCESO DIRECTO A CRACK DEL CAMPO
# =====================================================

URL_CHECKLIST_PRECAMPANA = (
    "https://checklist-conci.streamlit.app/"
)

st.link_button(
    "Ir al reporte Checklist PreCampaña",
    URL_CHECKLIST_PRECAMPANA,
)
