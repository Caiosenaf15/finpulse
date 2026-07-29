import pandas as pd

from app.transform.series_transform import (
    calcular_variacao_percentual,
    limpar_serie,
    resumir_por_serie,
)


def _df_exemplo():
    return pd.DataFrame(
        {
            "data": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-02", "2026-01-03"]
            ),
            "valor": [5.0, -1.0, 5.2, 5.4],
            "serie": ["dolar_ptax"] * 4,
            "fonte": ["bcb_sgs"] * 4,
        }
    )


def test_limpar_serie_remove_valores_negativos_e_duplicados():
    df = _df_exemplo()
    resultado = limpar_serie(df)

    assert (resultado["valor"] > 0).all()
    assert resultado["data"].is_unique
    assert len(resultado) == 3


def test_limpar_serie_com_dataframe_vazio():
    vazio = pd.DataFrame(columns=["data", "valor", "serie", "fonte"])
    assert limpar_serie(vazio).empty


def test_calcular_variacao_percentual():
    df = limpar_serie(_df_exemplo())
    resultado = calcular_variacao_percentual(df)

    assert "variacao_pct" in resultado.columns
    assert pd.isna(resultado["variacao_pct"].iloc[0])


def test_resumir_por_serie():
    df = limpar_serie(_df_exemplo())
    resumo = resumir_por_serie(df)

    assert list(resumo.columns) == [
        "serie",
        "valor_min",
        "valor_max",
        "valor_medio",
        "ultimo_valor",
    ]
    assert resumo.iloc[0]["serie"] == "dolar_ptax"
