# -*- coding: utf-8 -*-
import streamlit as st
import pandas as pd
import time
from controllers import empreendimento_controller

def render():
    st.title("🏢 Gestão de Empreendimentos")

    df_emp = empreendimento_controller.listar_empreendimentos_df()

    aba_listar, aba_novo, aba_editar, aba_excluir = st.tabs([
        "📋 Listar", "➕ Novo", "✏️ Editar", "❌ Excluir"
    ])

    with aba_listar:
        if not df_emp.empty:
            st.dataframe(df_emp, use_container_width=True, hide_index=True)
        else:
            st.warning("Nenhum empreendimento cadastrado.")

    with aba_novo:
        with st.form("form_novo_emp", clear_on_submit=True):
            st.subheader("Cadastrar Novo")
            col1, col2 = st.columns(2)
            nome = col1.text_input("Nome do Empreendimento*")
            cod = col2.text_input("Código*")
            desc = st.text_area("Descrição")
            
            if st.form_submit_button("Salvar Registro"):
                if nome and cod:
                    sucesso, msg = empreendimento_controller.criar_empreendimento(nome, cod, desc)
                    if sucesso:
                        st.toast(msg, icon="✅")
                        st.success(msg)
                        time.sleep(1)
                        st.rerun()
                    else:
                        st.error(msg)
                else:
                    st.warning("Preencha os campos obrigatórios.")

    with aba_editar:
        if not df_emp.empty:
            opcoes = dict(zip(df_emp['id'], df_emp['nome']))
            id_sel = st.selectbox("Selecione para editar:", options=opcoes.keys(), format_func=lambda x: opcoes[x])
            
            dados = df_emp[df_emp['id'] == id_sel].iloc[0]
            
            with st.form("form_edit_emp"):
                c1, c2 = st.columns(2)
                enome = c1.text_input("Nome*", value=dados['nome'])
                ecod = c2.text_input("Código*", value=dados['cod_empreendimento'])
                edesc = st.text_area("Descrição", value=dados['descricao'] if pd.notna(dados['descricao']) else "")
                
                if st.form_submit_button("Atualizar"):
                    res, m = empreendimento_controller.atualizar_empreendimento(int(id_sel), enome, ecod, edesc)
                    if res:
                        st.toast(m, icon="📝")
                        st.success(m)
                        time.sleep(1)
                        st.rerun()
                    else:
                        st.error(m)

    with aba_excluir:
        if not df_emp.empty:
            opcoes_del = dict(zip(df_emp['id'], df_emp['nome']))
            id_del = st.selectbox("Remover empreendimento:", options=opcoes_del.keys(), format_func=lambda x: opcoes_del[x], key="del_sel_emp")
            
            if st.button("Confirmar Exclusão", type="primary", key="btn_del_emp"):
                res, m = empreendimento_controller.excluir_empreendimento(int(id_del))
                if res:
                    st.toast(m, icon="🗑️")
                    st.success(m)
                    time.sleep(1)
                    st.rerun()
                else:
                    st.error(m)