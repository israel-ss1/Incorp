# -*- coding: utf-8 -*-
import streamlit as st
import pandas as pd
import time
from controllers import vendedor_controller

def render():
    st.title("🤝 Gestão de Vendedores (Corretores)")

    # Carrega a base principal de vendedores
    df_vendedores = vendedor_controller.listar_vendedores_df()

    aba_listar, aba_novo, aba_editar, aba_excluir = st.tabs([
        "📋 Listar", "➕ Novo Vendedor", "✏️ Editar e Contatos", "❌ Excluir"
    ])

    # --- ABA 1: LISTAR ---
    with aba_listar:
        if not df_vendedores.empty:
            # Formata a exibição para ficar mais limpa
            df_display = df_vendedores[['id', 'nome', 'cpf', 'creci', 'chave_pix', 'status']]
            st.dataframe(df_display, use_container_width=True, hide_index=True)
        else:
            st.warning("Nenhum vendedor cadastrado.")

    # --- ABA 2: NOVO (Vendedor + 1º Contato) ---
    with aba_novo:
        with st.form("form_novo_vendedor", clear_on_submit=True):
            st.subheader("Dados Pessoais e Profissionais")
            c1, c2 = st.columns(2)
            nome = c1.text_input("Nome Completo*")
            cpf = c2.text_input("CPF* (Apenas números)")
            
            c3, c4 = st.columns(2)
            creci = c3.text_input("CRECI")
            pix = c4.text_input("Chave PIX (Comissões)")
            
            st.divider()
            st.subheader("Contato Principal")
            c5, c6 = st.columns([1, 2])
            tipo_contato = c5.selectbox("Tipo de Contato", ["WhatsApp", "Telefone", "Email", "Instagram", "Telegram", "Outro"])
            valor_contato = c6.text_input("Número / Endereço / @")
            
            submit_novo = st.form_submit_button("Salvar Vendedor e Contato", type="primary")
            
            if submit_novo:
                if nome and cpf:
                    # 1. Cria o vendedor e recupera o ID
                    sucesso_vend, msg_vend, vend_id = vendedor_controller.criar_vendedor(nome, cpf, creci, pix)
                    
                    if sucesso_vend:
                        # 2. Se o usuário preencheu o contato, já cadastra atrelado ao ID
                        if valor_contato:
                            vendedor_controller.adicionar_contato(vend_id, tipo_contato, valor_contato, is_principal=True)
                            
                        st.toast(msg_vend, icon="✅")
                        st.success(msg_vend)
                        time.sleep(1)
                        st.rerun()
                    else:
                        st.error(msg_vend) # Ex: Erro de CPF duplicado
                else:
                    st.warning("Os campos Nome e CPF são obrigatórios.")

    # --- ABA 3: EDITAR (Vendedor + Múltiplos Contatos) ---
    with aba_editar:
        if not df_vendedores.empty:
            opcoes_v = dict(zip(df_vendedores['id'], df_vendedores['nome'] + " (CPF: " + df_vendedores['cpf'] + ")"))
            v_id_sel = st.selectbox("Selecione o Vendedor para gerenciar:", options=opcoes_v.keys(), format_func=lambda x: opcoes_v[x])
            
            dados_v = df_vendedores[df_vendedores['id'] == v_id_sel].iloc[0]
            
            # --- SEÇÃO 3.1: Editar Dados Principais ---
            with st.form("form_edit_vendedor"):
                st.markdown("#### Atualizar Cadastro")
                ce1, ce2 = st.columns(2)
                novo_nome = ce1.text_input("Nome*", value=dados_v['nome'])
                novo_cpf = ce2.text_input("CPF*", value=dados_v['cpf'])
                
                ce3, ce4, ce5 = st.columns([2, 2, 1])
                novo_creci = ce3.text_input("CRECI", value=dados_v['creci'] if pd.notna(dados_v['creci']) else "")
                novo_pix = ce4.text_input("Chave PIX", value=dados_v['chave_pix'] if pd.notna(dados_v['chave_pix']) else "")
                novo_status = ce5.toggle("Vendedor Ativo?", value=bool(dados_v['status']))
                
                if st.form_submit_button("Atualizar Dados"):
                    res, m = vendedor_controller.atualizar_vendedor(int(v_id_sel), novo_nome, novo_cpf, novo_creci, novo_pix, novo_status)
                    if res:
                        st.toast(m, icon="📝")
                        st.success(m)
                        time.sleep(1)
                        st.rerun()
                    else:
                        st.error(m)
            
            st.divider()
            
            # --- SEÇÃO 3.2: Gerenciar Múltiplos Contatos ---
            st.markdown(f"#### Contatos de {dados_v['nome']}")
            
            df_contatos = vendedor_controller.listar_contatos_df(int(v_id_sel))
            
            col_lista, col_add = st.columns([3, 2])
            
            with col_lista:
                if not df_contatos.empty:
                    st.dataframe(df_contatos[['tipo_contato', 'valor', 'is_principal']], use_container_width=True, hide_index=True)
                    
                    # Mini-form para excluir contato específico
                    with st.expander("Excluir um contato"):
                        c_opcoes = dict(zip(df_contatos['id'], df_contatos['tipo_contato'] + ": " + df_contatos['valor']))
                        c_del_sel = st.selectbox("Selecione para remover:", options=c_opcoes.keys(), format_func=lambda x: c_opcoes[x])
                        if st.button("Remover Contato Selecionado"):
                            r_c, m_c = vendedor_controller.excluir_contato(int(c_del_sel))
                            if r_c:
                                st.rerun()
                else:
                    st.info("Nenhum contato cadastrado para este vendedor.")

            with col_add:
                with st.form("form_add_contato", clear_on_submit=True):
                    st.markdown("**Adicionar Novo Contato**")
                    novo_tipo = st.selectbox("Tipo", ["WhatsApp", "Telefone", "Email", "Instagram", "Telegram", "Outro"])
                    novo_valor = st.text_input("Número / Endereço / @")
                    novo_is_princ = st.checkbox("Definir como contato principal")
                    
                    if st.form_submit_button("Adicionar"):
                        if novo_valor:
                            r_add, m_add = vendedor_controller.adicionar_contato(int(v_id_sel), novo_tipo, novo_valor, novo_is_princ)
                            if r_add:
                                st.rerun()
                            else:
                                st.error(m_add)
                        else:
                            st.warning("Preencha o valor do contato.")

    # --- ABA 4: EXCLUIR ---
    with aba_excluir:
        if not df_vendedores.empty:
            st.error("⚠️ Excluir um vendedor apagará automaticamente todos os seus contatos associados.")
            v_del_sel = st.selectbox("Remover Vendedor:", options=opcoes_v.keys(), format_func=lambda x: opcoes_v[x], key="del_sel_vend")
            
            if st.button("Confirmar Exclusão do Vendedor", type="primary"):
                res, m = vendedor_controller.excluir_vendedor(int(v_del_sel))
                if res:
                    st.toast(m, icon="🗑️")
                    st.success(m)
                    time.sleep(1)
                    st.rerun()
                else:
                    st.error(m)