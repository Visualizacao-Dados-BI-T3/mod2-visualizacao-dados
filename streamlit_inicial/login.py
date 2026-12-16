import streamlit as st

EMAIL_PADRAO = "aluno@senai.bi.com"
SENHA = "SenhaDosAlunos123!"

email = st.text_input("Categoria de gastos", type="email", placeholder="exemplo@gmail.com")
senha = st.text_input("Categoria de gastos", type="password")
categoria = st.text_input("Categoria de gastos")

st.write(f"Usuário: {email} | Senha: {senha}")