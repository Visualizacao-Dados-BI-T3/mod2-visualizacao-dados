import streamlit as st

EMAIL_PADRAO = "aluno@senai.bi.com"
SENHA = "SenhaDosAlunos123!"

email = st.text_input("Email", type="email", placeholder="exemplo@gmail.com")
senha = st.text_input("Senha", type="password")
# categoria = st.text_input("Categoria de gastos")

st.write(f"Usuário: {email} | Senha: {senha}")

if email == EMAIL_PADRAO and senha == SENHA:
    st.success("Login efetuado")
else:
    st.error("Usuário ou senha incorretos")