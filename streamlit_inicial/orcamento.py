import streamlit as st

st.title("Orçamento - 2027")
st.markdown("Valores previstos para o setor de **Regulação e Mercado**")

# orcado = 255000
# despesas_previstas = orcado * 0.9

# entradas numéricas, se colocar value, é o valor padrão que aparece no início
orcado = st.number_input("Valor orçado (R$)", min_value=0)
gasto = st.number_input("Valor gasto (R$)", min_value=0)

# percentual = st.slider("Máxima prevista de gastos (%)", 0, 100, 90)
# despesas_previstas = orcado * (percentual / 100)

saldo = orcado - gasto
percentual_comprometido = gasto / orcado if orcado > 0 else 0 # 2

# st.write("Orçado: ", orcado)
# # st.write("% comprometido", percentual/100)
# st.write("Comprometido:", gasto)
# st.write("Saldo: ", saldo)

a, b, c, d = st.columns(4)
a.metric("Orçado: ", f"{orcado}")
b.metric("Comprometido (R$):", f"{gasto}")
c.metric("Saldo: ", f"{saldo}")
d.metric("% gasto", f"{percentual_comprometido:.2%}") # já multiplica por 100, se não, mostra 1.96 ao invés de 196%

# st.write(percentual_comprometido)
# st.write(percentual_comprometido_real)

percentual_comprometido_real = percentual_comprometido * 100 # 200

if percentual_comprometido_real <= 95:
    st.success("Parabéns, você ficou dentro da meta de gastos")
elif percentual_comprometido_real > 95 and percentual_comprometido_real <= 100:
    st.warning(f"Cuidado com os gastos! Você já comprometeu {percentual_comprometido_real}% do seu orçamento")
else:
    st.error("Você já se comprometeu além do planejado")