"""
Coletor de séries temporais do Banco Central do Brasil (Sistema Gerenciador
de Séries Temporais - SGS).

Documentação pública da API: https://dadosabertos.bcb.gov.br/
"""

from datetime import date, timedelta

import pandas as pd
import requests

BASE_URL = (
    "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados"
    "?formato=json&dataInicial={data_inicial}&dataFinal={data_final}"
)


def _formatar_data(d: date) -> str:
    return d.strftime("%d/%m/%Y")


def coletar_serie_bcb(
    codigo_serie: int,
    nome_serie: str,
    dias: int = 365,
) -> pd.DataFrame:
    """
    Coleta uma série temporal do BCB e retorna um DataFrame padronizado.

    Parâmetros
    ----------
    codigo_serie: código numérico da série no SGS (ex: 1 = dólar PTAX, 11 = Selic)
    nome_serie: nome amigável para identificar a série no banco de dados
    dias: quantidade de dias corridos para trás a partir de hoje

    Retorna
    -------
    DataFrame com colunas: data, valor, serie, fonte
    """
    data_final = date.today()
    data_inicial = data_final - timedelta(days=dias)

    url = BASE_URL.format(
        codigo=codigo_serie,
        data_inicial=_formatar_data(data_inicial),
        data_final=_formatar_data(data_final),
    )

    resposta = requests.get(url, timeout=15)
    resposta.raise_for_status()

    dados = resposta.json()
    if not dados:
        return pd.DataFrame(columns=["data", "valor", "serie", "fonte"])

    df = pd.DataFrame(dados)
    df["data"] = pd.to_datetime(df["data"], format="%d/%m/%Y")
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")
    df["serie"] = nome_serie
    df["fonte"] = "bcb_sgs"

    return df[["data", "valor", "serie", "fonte"]].dropna(subset=["valor"])


def coletar_series_configuradas(series: dict[int, str], dias: int = 365) -> pd.DataFrame:
    """Coleta várias séries do BCB de uma vez e retorna tudo concatenado."""
    frames = [coletar_serie_bcb(codigo, nome, dias) for codigo, nome in series.items()]
    frames = [f for f in frames if not f.empty]
    if not frames:
        return pd.DataFrame(columns=["data", "valor", "serie", "fonte"])
    return pd.concat(frames, ignore_index=True)
