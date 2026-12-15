import streamlit as st

st.title("Orçamento - 2027")
st.markdown("Valores previstos para o setor de **Regulação e Mercado**")

orcado = 255000
despesas_previstas = orcado * 0.9
categoria = "Consultoria"

saldo = orcado - despesas_previstas

st.write("Saldo: ", saldo)