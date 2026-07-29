"""
Coletor de preços históricos de criptomoedas via API pública do CoinGecko.

Documentação: https://www.coingecko.com/en/api/documentation
"""

import pandas as pd
import requests

BASE_URL = "https://api.coingecko.com/api/v3/coins/{coin_id}/market_chart"


def coletar_serie_coingecko(
    coin_id: str,
    vs_currency: str = "brl",
    dias: int = 365,
) -> pd.DataFrame:
    """
    Coleta o histórico de preços diários de uma criptomoeda.

    Parâmetros
    ----------
    coin_id: identificador da moeda no CoinGecko (ex: "bitcoin", "ethereum")
    vs_currency: moeda de referência (ex: "brl", "usd")
    dias: quantidade de dias de histórico

    Retorna
    -------
    DataFrame com colunas: data, valor, serie, fonte
    """
    url = BASE_URL.format(coin_id=coin_id)
    params = {"vs_currency": vs_currency, "days": dias, "interval": "daily"}

    resposta = requests.get(url, params=params, timeout=15)
    resposta.raise_for_status()

    dados = resposta.json()
    precos = dados.get("prices", [])
    if not precos:
        return pd.DataFrame(columns=["data", "valor", "serie", "fonte"])

    df = pd.DataFrame(precos, columns=["timestamp_ms", "valor"])
    df["data"] = pd.to_datetime(df["timestamp_ms"], unit="ms").dt.normalize()
    df["serie"] = f"{coin_id}_{vs_currency}"
    df["fonte"] = "coingecko"

    # Quando vem mais de um ponto no mesmo dia, mantém o último
    df = df.sort_values("data").drop_duplicates(subset="data", keep="last")

    return df[["data", "valor", "serie", "fonte"]]


def coletar_moedas_configuradas(
    coins: list[str],
    vs_currency: str = "brl",
    dias: int = 365,
) -> pd.DataFrame:
    """Coleta várias criptomoedas de uma vez e retorna tudo concatenado."""
    frames = [coletar_serie_coingecko(c, vs_currency, dias) for c in coins]
    frames = [f for f in frames if not f.empty]
    if not frames:
        return pd.DataFrame(columns=["data", "valor", "serie", "fonte"])
    return pd.concat(frames, ignore_index=True)
