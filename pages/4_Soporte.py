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
# ACCESO DIRECTO A REPORTES
# =====================================================

URL_CHECKLIST_PRECAMPANA = (
    "https://checklist-conci.streamlit.app/"
)

st.link_button(
    "Checklist PreCampaña",
    URL_CHECKLIST_PRECAMPANA,
)

URL_CIERRE_CAMPANA = (
    "https://cierre-campana.streamlit.app/"
)

st.link_button(
    "Cierre de Campaña",
    URL_CIERRE_CAMPANA,
)

URL_AUDITORIA_COSECHA = (
    "https://reporte-cosecha-conci.streamlit.app/"
)

st.link_button(
    "Auditoría de Cosecha (S700, S7 y X9)",
    URL_AUDITORIA_COSECHA,
)

URL_SMARTFARM = (
    "https://smartfarm-conci.streamlit.app/Reporte_Cliente"
)

st.link_button(
    "Reporte SmartFarm",
    URL_SMARTFARM,
)

# =====================================================
# ACCESO DIRECTO A SOPORTE PROACTIVO
# =====================================================
st.subheader("Registro de Soporte Proactivo")
st.caption("Registro manual de todo soporte que no provenga de los reportes automatizados, ej: visitas, capacitaciones, informes de Agronomy Analyzer, etc.")

URL_REGISTRO = (
    "https://seguimiento-reportes.streamlit.app/"
)

st.link_button(
    "Registro manual de Soporte Proactivo",
    URL_REGISTRO,
)
