"""
Funções de limpeza e transformação das séries coletadas, antes de serem
persistidas no banco de dados.
"""

import pandas as pd


def limpar_serie(df: pd.DataFrame) -> pd.DataFrame:
    """
    Aplica limpeza padrão em um DataFrame de série temporal:
    - remove linhas com valor nulo ou negativo
    - remove duplicatas por (data, serie)
    - ordena por data
    """
    if df.empty:
        return df

    df = df.copy()
    df = df.dropna(subset=["valor"])
    df = df[df["valor"] > 0]
    df = df.drop_duplicates(subset=["data", "serie"], keep="last")
    df = df.sort_values(["serie", "data"]).reset_index(drop=True)

    return df


def calcular_variacao_percentual(df: pd.DataFrame) -> pd.DataFrame:
    """
    Adiciona uma coluna 'variacao_pct' com a variação percentual diária
    de cada série, calculada dentro do próprio grupo (serie).
    """
    if df.empty:
        return df.assign(variacao_pct=pd.Series(dtype=float))

    df = df.copy()
    df["variacao_pct"] = df.groupby("serie")["valor"].pct_change() * 100

    return df


def resumir_por_serie(df: pd.DataFrame) -> pd.DataFrame:
    """
    Gera um resumo estatístico por série: valor mínimo, máximo, médio e
    o último valor coletado.
    """
    if df.empty:
        return pd.DataFrame(
            columns=["serie", "valor_min", "valor_max", "valor_medio", "ultimo_valor"]
        )

    resumo = (
        df.groupby("serie")["valor"]
        .agg(valor_min="min", valor_max="max", valor_medio="mean")
        .reset_index()
    )

    ultimos = (
        df.sort_values("data")
        .groupby("serie")["valor"]
        .last()
        .reset_index()
        .rename(columns={"valor": "ultimo_valor"})
    )

    return resumo.merge(ultimos, on="serie")
