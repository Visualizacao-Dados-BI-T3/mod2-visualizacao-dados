""""
st.columns()
st.container()
st.tabs()
st.expander()
st.sidebar()
"""


import pandas as pd
import streamlit as st
import plotly.express as px

df = pd.DataFrame({
    "mes": ["Jan", "Fev", "Mar", "Abr"],
    "vendas": [12, 18, 20, 16]
})

st.set_page_config(
    page_title="Resultados",
    page_icon=":paperclip:",
    layout="wide"
)

# container
with st.sidebar:
    st.html("<h2 style='color : red'>OLÁ, MUNDO</h2>")
    st.write("Filtros")
    mes_selecionado = st.radio("Meses", ["Jan", "Fev", "Mar", "Abr"], index=2)
    cor = st.radio("Paleta", ["Verde", "Pink"])
    # st.write(type(mes_selecionado).__name__)
    # st.write("Vendas de ", mes_selecionado)
    recursos = st.multiselect("Elementos extras", ["Observações", "Gráficos"], default="Observações")
    rotulos = st.toggle("Exibir valores nas barras", value=True)

# abas    
kpis, detalhe, grafico = st.tabs(["KPIs", "Detalhe em tabela", "Gráfico"])

with kpis:
    c1, c2, c3 = st.columns(3)

    c1.metric("Total", df["vendas"].sum())
    c2.metric("Maior Venda", df["vendas"].max())
    c3.metric("Menor Venda", df["vendas"].min())
    
    with st.container():
        if mes_selecionado == "Jan":
            st.caption(f"Vendas de janeiro")
        else:
            st.caption(f"Vendas de {mes_selecionado}")

with detalhe:
    st.dataframe(df)
    
    if cor == "Pink":
        paleta = ["#FFC0CB"]
    else:
        paleta = ["#006400"]
    
    if "Observações" in recursos:
        st.write("Esses dados foram atualizados na última janela, dia 14/12/2026")
    
    if "Gráficos" in recursos:
        fig = px.bar(data_frame=df, x="mes", y="vendas", 
                     title="Vendas de jan-abr",
                     labels={"mes":"Meses", "vendas":"Qtd Vendas"},
                     color_discrete_sequence=paleta)
        st.plotly_chart(fig)

with grafico:
    linhas, rosca = st.tabs(["Gráfico de linha","Gráfico de rosca"])
    
    with linhas:
        fig_l = px.line(data_frame=df, x="mes", y="vendas", 
                        markers=True,
                     title="Evolução de vendas | jan-abr",
                     labels={"mes":"Meses", "vendas":"Qtd Vendas"},
                     color_discrete_sequence=paleta)
        st.plotly_chart(fig_l)
        
    with rosca:
        fig_r = px.pie(data_frame=df, names="mes", values="vendas", 
                     title="Participação no total de vendas", hole=0.55
                     )
        st.plotly_chart(fig_r)