import pandas as pd
import streamlit as st

df = pd.DataFrame(
    {"Indicadores": ["Orçado", "Gasto", "Saldo"], 
     "Valor": [255000,200000, 55000]
     })


st.bar_chart(df, x="Indicadores", y="Valor", horizontal=True, color=["#6666B8"], sort="-Valor")
st.caption("Gráfico de gastos")