from unittest.mock import patch

from app.collectors.bcb_collector import coletar_serie_bcb


FAKE_RESPOSTA_BCB = [
    {"data": "01/01/2026", "valor": "5.10"},
    {"data": "02/01/2026", "valor": "5.15"},
]


class FakeResponse:
    def __init__(self, payload):
        self._payload = payload

    def raise_for_status(self):
        return None

    def json(self):
        return self._payload


@patch("app.collectors.bcb_collector.requests.get")
def test_coletar_serie_bcb_retorna_dataframe_padronizado(mock_get):
    mock_get.return_value = FakeResponse(FAKE_RESPOSTA_BCB)

    df = coletar_serie_bcb(codigo_serie=1, nome_serie="dolar_ptax", dias=30)

    assert list(df.columns) == ["data", "valor", "serie", "fonte"]
    assert len(df) == 2
    assert df["serie"].unique().tolist() == ["dolar_ptax"]
    assert df["fonte"].unique().tolist() == ["bcb_sgs"]


@patch("app.collectors.bcb_collector.requests.get")
def test_coletar_serie_bcb_com_resposta_vazia(mock_get):
    mock_get.return_value = FakeResponse([])

    df = coletar_serie_bcb(codigo_serie=1, nome_serie="dolar_ptax", dias=30)

    assert df.empty
