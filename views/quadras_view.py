# -*- coding: utf-8 -*-
import streamlit as st
import pandas as pd
import time
from controllers import quadra_controller
from controllers import empreendimento_controller

def render():
    st.title("🔲 Gestão de Quadras")

    # Carrega dados
    df_quadras = quadra_controller.listar_quadras_df()
    df_emp = empreendimento_controller.listar_empreendimentos_df()

    # Se não houver empreendimentos, trava a tela pois a quadra precisa de um
    if df_emp.empty:
        st.error("⚠️ Você precisa cadastrar um Empreendimento antes de gerenciar Quadras.")
        return

    # Dicionário para o Selectbox de Empreendimentos
    dict_emp = dict(zip(df_emp['id'], df_emp['nome']))

    aba_listar, aba_novo, aba_editar, aba_excluir = st.tabs([
        "📋 Listar", "➕ Novo", "✏️ Editar", "❌ Excluir"
    ])

    with aba_listar:
        if not df_quadras.empty:
            # Reorganizamos as colunas para a tabela ficar mais bonita
            df_display = df_quadras[['id', 'cod_quadra', 'empreendimento_nome', 'descricao']]
            st.dataframe(df_display, use_container_width=True, hide_index=True)
        else:
            st.warning("Nenhuma quadra cadastrada.")

    with aba_novo:
        with st.form("form_nova_quadra", clear_on_submit=True):
            st.subheader("Cadastrar Nova Quadra")
            
            # Selectbox amigável usando o dict_emp
            emp_sel = st.selectbox("Pertence ao Empreendimento*", options=dict_emp.keys(), format_func=lambda x: dict_emp[x])
            cod = st.text_input("Código da Quadra* (Ex: Q1, Quadra A)")
            desc = st.text_area("Descrição")
            
            if st.form_submit_button("Salvar Registro"):
                if cod and emp_sel:
                    sucesso, msg = quadra_controller.criar_quadra(cod, int(emp_sel), desc)
                    if sucesso:
                        st.toast(msg, icon="✅")
                        st.success(msg)
                        time.sleep(1)
                        st.rerun()
                    else:
                        st.error(msg)
                else:
                    st.warning("O Código da Quadra é obrigatório.")

    with aba_editar:
        if not df_quadras.empty:
            opcoes_quadras = dict(zip(df_quadras['id'], df_quadras['cod_quadra'] + " - " + df_quadras['empreendimento_nome']))
            q_id_sel = st.selectbox("Selecione para editar:", options=opcoes_quadras.keys(), format_func=lambda x: opcoes_quadras[x])
            
            dados_q = df_quadras[df_quadras['id'] == q_id_sel].iloc[0]
            
            with st.form("form_edit_quadra"):
                # Define o index inicial do selectbox com base no dado atual do banco
                index_emp_atual = list(dict_emp.keys()).index(dados_q['empreendimento_id'])
                
                novo_emp_sel = st.selectbox("Empreendimento*", options=dict_emp.keys(), format_func=lambda x: dict_emp[x], index=index_emp_atual)
                novo_cod = st.text_input("Código da Quadra*", value=dados_q['cod_quadra'])
                nova_desc = st.text_area("Descrição", value=dados_q['descricao'] if pd.notna(dados_q['descricao']) else "")
                
                if st.form_submit_button("Atualizar"):
                    res, m = quadra_controller.atualizar_quadra(int(q_id_sel), novo_cod, int(novo_emp_sel), nova_desc)
                    if res:
                        st.toast(m, icon="📝")
                        st.success(m)
                        time.sleep(1)
                        st.rerun()
                    else:
                        st.error(m)

    with aba_excluir:
        if not df_quadras.empty:
            opcoes_del_q = dict(zip(df_quadras['id'], df_quadras['cod_quadra'] + " (" + df_quadras['empreendimento_nome'] + ")"))
            q_del_sel = st.selectbox("Remover quadra:", options=opcoes_del_q.keys(), format_func=lambda x: opcoes_del_q[x], key="del_sel_quadra")
            
            if st.button("Confirmar Exclusão", type="primary", key="btn_del_quadra"):
                res, m = quadra_controller.excluir_quadra(int(q_del_sel))
                if res:
                    st.toast(m, icon="🗑️")
                    st.success(m)
                    time.sleep(1)
                    st.rerun()
                else:
                    st.error(m)