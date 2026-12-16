import streamlit as st

st.title("Orçamento - 2027")
st.markdown("Valores previstos para o setor de **Regulação e Mercado**")

# orcado = 255000
# despesas_previstas = orcado * 0.9

orcado = st.number_input("Valor orçado (R$)", min_value=0, value=255000)
percentual = st.slider("Máxima prevista de gastos (%)", 0, 100, 90)

despesas_previstas = orcado * (percentual / 100)
categoria = "Consultoria"

saldo = orcado - despesas_previstas

st.write("Orçado: ", orcado)
st.write("% comprometido", percentual/100)
st.write("Saldo: ", saldo)

a, b, c = st.columns(3)
a.metric("Orçado: ", f"{orcado:.2f}")
b.metric("% comprometido:", f"{percentual}%")
c.metric("Saldo: ", f"{saldo:.2f}")
