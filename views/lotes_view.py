# -*- coding: utf-8 -*-
import streamlit as st
import pandas as pd
import time
from controllers import lote_controller

def render():
    st.title("🗺️ Gestão de Lotes / Unidades")

    df_lotes = lote_controller.listar_lotes_df()
    opcoes_quadras = lote_controller.buscar_opcoes_quadras()

    if not opcoes_quadras:
        st.error("⚠️ Você precisa cadastrar ao menos uma Quadra antes de gerar Lotes.")
        return

    aba_listar, aba_novo = st.tabs(["📋 Listar Terrenos", "➕ Desenhar Novo Lote"])

    with aba_listar:
        if not df_lotes.empty:
            st.dataframe(df_lotes, use_container_width=True, hide_index=True)
        else:
            st.info("Nenhum lote cadastrado.")

    with aba_novo:
        with st.form("form_novo_lote", clear_on_submit=True):
            st.subheader("Informações Base")
            col1, col2, col3 = st.columns(3)
            q_id = col1.selectbox("Quadra*", options=opcoes_quadras.keys(), format_func=lambda x: opcoes_quadras[x])
            num_lote = col2.text_input("Número da Unidade* (Ex: 01, 10A)")
            valor = col3.number_input("Valor de Venda (R$)", min_value=0.0, format="%.2f")

            st.divider()
            
            # --- DESIGN VISUAL DO LOTE (Grid 3x3) ---
            st.markdown("<h4 style='text-align: center;'>Mapa de Dimensões do Lote</h4>", unsafe_allow_html=True)
            
            # Linha Superior (Fundo)
            t1, t2, t3 = st.columns([1, 1.5, 1])
            with t2:
                fundo = st.number_input("⬆️ Fundo (m)", min_value=0.0, format="%.2f")
            
            # Linha Central (Esquerda, Área, Direita)
            m1, m2, m3 = st.columns([1, 1.5, 1])
            with m1:
                esq = st.number_input("⬅️ Esquerda (m)", min_value=0.0, format="%.2f")
            with m2:
                # Caixa central estilizada para a área
                st.markdown("<div style='padding:15px; border:2px dashed #4CAF50; border-radius:10px; text-align:center; background-color:rgba(76, 175, 80, 0.1);'><b>Terreno</b></div>", unsafe_allow_html=True)
                area = st.number_input("Área Total (m²)*", min_value=0.0, format="%.2f")
            with m3:
                dir = st.number_input("➡️ Direita (m)", min_value=0.0, format="%.2f")

            # Linha Inferior (Frente)
            b1, b2, b3 = st.columns([1, 1.5, 1])
            with b2:
                frente = st.number_input("⬇️ Frente (m) - Testada", min_value=0.0, format="%.2f")

            st.divider()
            submit = st.form_submit_button("Gerar Lote no Sistema", type="primary")

            if submit:
                if num_lote and area > 0:
                    sucesso, msg = lote_controller.criar_lote(
                        quadra_id=q_id, 
                        num_unidade=num_lote, 
                        area=area, 
                        frente=frente, 
                        fundo=fundo, 
                        esquerda=esq, 
                        direita=dir, 
                        valor=valor
                    )
                    if sucesso:
                        st.toast(msg, icon="✅")
                        st.success(msg)
                        time.sleep(1)
                        st.rerun()
                    else:
                        st.error(msg)
                else:
                    st.warning("Preencha o Número da Unidade e uma Área maior que zero.")