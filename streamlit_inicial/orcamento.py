import streamlit as st

st.title("Orçamento - 2027")
st.markdown("Valores previstos para o setor de **Regulação e Mercado**")

email = st.text_input("Categoria de gastos", type="email", placeholder="exemplo@gmail.com")
senha = st.text_input("Categoria de gastos", type="password")

st.write(f"Usuário: {email} | Senha: {senha}")
# orcado = 255000
# despesas_previstas = orcado * 0.9

orcado = st.number_input("Valor orçado (R$)", min_value=0, value=255000)
gasto = st.number_input("Valor gasto (R$)", min_value=0, value=255000)

# percentual = st.slider("Máxima prevista de gastos (%)", 0, 100, 90)
# despesas_previstas = orcado * (percentual / 100)
categoria = st.text_input("Categoria de gastos")

saldo = orcado - gasto
percentual_comprometido = gasto / orcado

st.write("Orçado: ", orcado)
# st.write("% comprometido", percentual/100)
st.write("Comprometido:", gasto)
st.write("Saldo: ", saldo)

a, b, c, d = st.columns(4)
a.metric("Orçado: ", f"{orcado}")
b.metric("Comprometido (R$):", f"{gasto}")
c.metric("Saldo: ", f"{saldo}")
d.metric("% gasto", f"{percentual_comprometido:.2%}") # já multiplica por 100, se não, mostra 1.96 ao invés de 196%
