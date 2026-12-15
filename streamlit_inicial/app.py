# pip install streamlit
# pip freeze > requirements.txt

import streamlit as st
from datetime import datetime

st.write(datetime.now())
st.title("Minha primeira aplicação streamlit!")
st.header("Isso é um header")
st.subheader("Isso é um subheader")

st.write("Hello, world!")
st.write("**Hello, world!**")

st.text("""
        # Eventos
## Rodar localmente (sem Docker)

```bash
sudo apt install python3-flask    # uma vez
python3 api/dev.py
```

| Formato | Endereço | Uso |
|---------|----------|-----|
| PDF | `/api/admin/inscricoes.pdf` | Relatório formatado: resumo, inscritos por Junta e lista agrupada por Junta |
| CSV | `/api/admin/inscricoes.csv` | Planilha (separada por `;`, UTF-8), abre direto no Excel e no LibreOffice |
""")

st.markdown("**Feito com python**")
st.markdown("""
            # Eventos

## Rodar localmente (sem Docker)

```bash
sudo apt install python3-flask    # uma vez
python3 api/dev.py
```

| Formato | Endereço | Uso |
|---------|----------|-----|
| PDF | `/api/admin/inscricoes.pdf` | Relatório formatado: resumo, inscritos por Junta e lista agrupada por Junta |
| CSV | `/api/admin/inscricoes.csv` | Planilha (separada por `;`, UTF-8), abre direto no Excel e no LibreOffice |

 """)

st.caption("Legenda")

st.code("meta = 100", "python")

st.code("let meta = 200", "javascript")

st.html("""<div class="divh">
      <h1>Resumo financeiro</h1>

      <h2>Resumo financeiro</h2>
    </div>

    <h3>Resumo financeiro</h3>

    <h4>Resumo financeiro</h4>

    <h5>Resumo financeiro</h5>

    <p>isso é paragrafo</p>""")

st.write(100 + 20)
st.markdown(100 + 20)

st.markdown(":green[Resultado positivo]")
st.markdown(":red[Resultado negativo]")
st.markdown(":blue-background[Informação]")
st.markdown(":material/search: Usuário")

st.markdown("<h2 style='color:red; background-color: white'>Isso é um h2</h2>", unsafe_allow_html=True)
st.html("<h2 style='color:red'>Isso é um h2</h2>")

conteudo_pagina = """
 <div class="divh">
      <h1>Resumo financeiro</h1>

      <h2>Resumo financeiro</h2>
    </div>
"""

st.html(conteudo_pagina)

meta = st.slider("Meta", 0, 100)