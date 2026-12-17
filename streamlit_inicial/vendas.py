import streamlit as st
import pandas as pd

st.title("Simulador de vendas")
st.markdown("Simule os descontos e avalie o **resultado financeiro** da operação.")

preco_unitario = st.number_input("Preço unitário (R$)", min_value=0.0)
qtd_vendida = st.number_input("Quantidade vendida", min_value=0)
custo_unitario = st.number_input("Custo unitário (R$)", min_value=0.0)
desconto = st.slider("Desconto (%)", 0, 100, 10)

valor_bruto = preco_unitario * qtd_vendida
# receita_bruta = valor_bruto * (1 - desconto / 100)
receita_apos_desconto = valor_bruto - (valor_bruto * desconto / 100)
custo_total = custo_unitario * qtd_vendida

lucro = receita_apos_desconto - custo_total
margem = lucro / receita_apos_desconto * 100 if receita_apos_desconto != 0 else None

a,b,c = st.columns(3)
a.metric("Receita após desconto", receita_apos_desconto)
b.metric("Lucro", lucro)
c.metric("Margem de lucro", f"{margem:.1f}")

df = pd.DataFrame(
    {"Indicadores": ["Faturamento bruto", "Receita após desconto", "Custo Total", "Margem de lucro"], 
     "Valor": [valor_bruto, receita_apos_desconto, custo_total, margem]
     })

st.bar_chart(df, x="Indicadores", y="Valor", horizontal=True, color="#062F56", sort="-Valor")