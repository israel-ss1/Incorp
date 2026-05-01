# -*- coding: utf-8 -*-
import streamlit as st
from views import empreendimentos_view, quadras_view
from views import empreendimentos_view, quadras_view, vendedores_view
from views import empreendimentos_view, quadras_view, vendedores_view, lotes_view


st.set_page_config(page_title="Incorp - Gestão", layout="wide")

# --- MENU LATERAL ---
st.sidebar.title("Navegação")
menu = st.sidebar.radio(
    "Módulos Administrativos:", 
    ["Dashboard", "Empreendimentos", "Quadras", "Lotes", "Vendedores"]
)

# --- ROTEAMENTO ---
if menu == "Dashboard":
    st.title("📊 Dashboard")
    st.info("O mapa de lotes e indicadores de vendas serão implementados aqui.")

elif menu == "Empreendimentos":
    empreendimentos_view.render()

elif menu == "Quadras":
    quadras_view.render()

elif menu == "Vendedores":
    vendedores_view.render()

# Adicione no if
elif menu == "Lotes":
    lotes_view.render()