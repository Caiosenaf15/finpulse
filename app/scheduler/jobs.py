import logging

from app.collectors.bcb_collector import coletar_series_configuradas as coletar_bcb
from app.collectors.coingecko_collector import (
    coletar_moedas_configuradas as coletar_cripto,
)
from app.config import settings
from app.storage.db import criar_tabelas, salvar_dataframe
from app.transform.series_transform import limpar_serie

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("finpulse.jobs")


def executar_coleta_completa(dias: int = 365) -> None:
    """
    Executa a coleta de todas as fontes configuradas, limpa os dados
    e salva no banco. Esta é a função chamada pelo scheduler.
    """
    criar_tabelas()

    logger.info("Coletando séries do Banco Central...")
    df_bcb = coletar_bcb(settings.BCB_SERIES, dias=dias)
    df_bcb = limpar_serie(df_bcb)
    linhas_bcb = salvar_dataframe(df_bcb)
    logger.info("Séries BCB processadas: %s linhas", linhas_bcb)

    logger.info("Coletando criptomoedas via CoinGecko...")
    df_cripto = coletar_cripto(
        settings.COINGECKO_COINS,
        vs_currency=settings.COINGECKO_VS_CURRENCY,
        dias=dias,
    )
    df_cripto = limpar_serie(df_cripto)
    linhas_cripto = salvar_dataframe(df_cripto)
    logger.info("Séries cripto processadas: %s linhas", linhas_cripto)


if __name__ == "__main__":
    executar_coleta_completa()
