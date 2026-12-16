import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Resultados",
    page_icon=":paperclip:"
)

fig = px.bar(x=["a", "b", "c"], y=[1, 3, 2])
# fig.show()
st.write("Gráficos de desempenho")

st.plotly_chart(fig)
st.caption("Categorias")
