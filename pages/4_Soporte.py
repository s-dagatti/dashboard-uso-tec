import streamlit as st
import pandas as pd
import plotly.express as px
import time
import requests
import json
import base64
from io import StringIO
from datetime import datetime


# =========================================================================
# CONFIGURACIÓN DE LA PÁGINA
# =========================================================================

st.set_page_config(
    page_title="Soporte CSC",
    page_icon="mtg.png",
    layout="wide"
)


# =========================================================================
# CONFIGURACIÓN DE LA BIBLIOTECA DE REPORTES
# =========================================================================

REPORTES_CONFIG = {

    "Reporte 1: Checklist PreCampaña": {
        "url_reporte": "https://checklist-conci.streamlit.app/",
        "url_instructivo": "https://docs.google.com/document/d/1YO4QwYocbQiwgu5BqtRmDQP9QHs_N5WyNzQETPNuXQY/edit?usp=drive_link",
        "descripcion": (
            "Herramienta digital para realizar la revisión técnica previa "
            "a la entrega o servicio de cosechadoras y tractores. "
            "Permite registrar estados de componentes y de los paquetes de monitoreo."
        ),
    },

    "Reporte 2: Cierre de Campaña - Cosecha": {
        "url_reporte": "https://cierre-campana.streamlit.app/",
        "url_instructivo": "https://docs.google.com/document/d/10k_Ry4cWwkWkI-dcO5Y2vT_Ngl7ulgMBhkuZQRrK8_0/edit?usp=drive_link",
        "descripcion": (
            "Análisis agronómico y de eficiencia operativa al finalizar la campaña. "
            "Consolida datos de rendimiento, consumo de combustible, utilización de "
            "la tecnología, estado de digitalización de la cuenta del Operations Center, "
            "hectáreas trabajadas y datos agronómicos."
        ),
    },

    "Reporte 3: Auditoría de Cosecha (S7 y S700)": {
        "url_reporte": "https://reporte-cosecha-conci.streamlit.app/",
        "url_instructivo": "https://docs.google.com/document/d/1tOckqUFse387MXeRyydbAWcFTOq1Bet2bX9WM_ZznNw/edit?usp=drive_link",
        "descripcion": (
            "Evaluación de configuración y automatización en cosechadoras de la serie "
            "S7 y S700. Pensado para validar el correcto aprovechamiento de tecnologías "
            "de velocidad y ajustes y su impacto monetario."
        ),
    },

    "Reporte 4: SmartFarm": {
        "url_reporte": "https://smartfarm-conci.streamlit.app/",
        "url_instructivo": None,
        "descripcion": (
            "Dashboard integral multivariable para el seguimiento de las cuentas "
            "SmartFarm y los proyectos de Agronomy Analyzer."
        ),
    },

    },

    "Reporte 5: Calidad de Picado": {
        "url_reporte": "https://picadorasjd.streamlit.app/",
        "url_instructivo": "https://drive.google.com/file/d/1N0_i-VqWS32_EXWuGeq6SNfSfM380zYh/view?usp=drive_link",
        "descripcion": (
            "Evaluación de calidad de picado de acuerdo al sensado de constituyentes. "
            "Desafío picadoras conectadas, enfocado en el cultivo de Alfalfa y Ensilado de maíz"
        ),
    },
}


# =========================================================================
# DISEÑO DEL DASHBOARD
# =========================================================================

col_icono, col_titulo = st.columns([1, 12])

with col_icono:
    st.image("Soporte CSC.png", width=100)

with col_titulo:
    st.title("Soporte CSC")

st.header("Central de Aplicaciones e Instructivos")

st.markdown(
    "Catálogo de accesos rápidos a las herramientas de reportes de "
    "Soluciones Integrales y sus manuales de proceso paso a paso."
)

st.markdown("---")


# =========================================================================
# TARJETAS DE REPORTES
# =========================================================================

# Recorremos el diccionario para mostrar cada reporte
for nombre_reporte, info in REPORTES_CONFIG.items():

    # Contenedor para agrupar cada reporte
    with st.container():

        # Creamos dos columnas:
        # - Izquierda: título
        # - Derecha: botones
        col_titulo, col_links = st.columns([2, 1])

        # -----------------------------------------------------------------
        # TÍTULO DEL REPORTE
        # -----------------------------------------------------------------

        with col_titulo:
            st.subheader(f"{nombre_reporte}")

        # -----------------------------------------------------------------
        # BOTONES DEL REPORTE
        # -----------------------------------------------------------------

        with col_links:

            c_btn1, c_btn2 = st.columns(2)

            # Botón para abrir el reporte
            with c_btn1:
                st.link_button(
                    "🚀 Abrir Reporte",
                    info["url_reporte"],
                    use_container_width=True,
                )

            # Botón para abrir el instructivo
            with c_btn2:

                if info["url_instructivo"]:

                    st.link_button(
                        "📖 Ver Instructivo",
                        info["url_instructivo"],
                        use_container_width=True,
                    )

                else:

                    st.button(
                        "📖 Sin instructivo",
                        disabled=True,
                        use_container_width=True,
                        key=f"sin_instructivo_{nombre_reporte}",
                    )

        # -----------------------------------------------------------------
        # DESCRIPCIÓN
        # -----------------------------------------------------------------

        st.markdown(
            f"**Descripción:** {info['descripcion']}"
        )

        # Espacio visual adicional
        st.markdown(
            "<div style='margin-bottom: 25px;'></div>",
            unsafe_allow_html=True,
        )

        # Línea divisoria entre reportes
        st.divider()


# =========================================================================
# ACCESO DIRECTO A SOPORTE PROACTIVO
# =========================================================================

st.header("Registro de Soporte Proactivo")

st.caption(
    "Registro manual de todo soporte que no provenga de los reportes "
    "automatizados, por ejemplo: visitas, capacitaciones, informes de "
    "Agronomy Analyzer, etc."
)


# URL para el registro manual
URL_REGISTRO = "https://seguimiento-reportes.streamlit.app/"


# Botón de acceso
st.link_button(
    "📝 Registro manual de Soporte Proactivo",
    URL_REGISTRO,
)
