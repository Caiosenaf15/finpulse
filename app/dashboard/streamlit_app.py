"""
Dashboard Streamlit para visualizar as séries coletadas.
Executar com: streamlit run app/dashboard/streamlit_app.py
"""

import pandas as pd
import streamlit as st

from app.storage.db import carregar_series
from app.transform.series_transform import calcular_variacao_percentual, resumir_por_serie

st.set_page_config(page_title="FinPulse", layout="wide")
st.title("📊 FinPulse — Painel de Séries Financeiras e Cripto")

df = carregar_series()

if df.empty:
    st.warning(
        "Nenhum dado encontrado ainda. Rode a coleta primeiro com:\n\n"
        "`python -m app.scheduler.jobs`"
    )
    st.stop()

series_disponiveis = sorted(df["serie"].unique())
series_selecionadas = st.multiselect(
    "Séries", series_disponiveis, default=series_disponiveis[:2]
)

if not series_selecionadas:
    st.info("Selecione ao menos uma série para visualizar.")
    st.stop()

df_filtrado = df[df["serie"].isin(series_selecionadas)]

st.subheader("Resumo")
st.dataframe(resumir_por_serie(df_filtrado), use_container_width=True)

st.subheader("Evolução no tempo")
for serie in series_selecionadas:
    df_serie = df_filtrado[df_filtrado["serie"] == serie].set_index("data")["valor"]
    st.line_chart(df_serie, use_container_width=True)
    st.caption(serie)

st.subheader("Variação percentual diária")
df_variacao = calcular_variacao_percentual(df_filtrado)
tabela_variacao = df_variacao.pivot_table(
    index="data", columns="serie", values="variacao_pct"
)
st.line_chart(tabela_variacao, use_container_width=True)
