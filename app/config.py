import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Configurações centrais da aplicação, lidas do ambiente (.env)."""

    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg2://finpulse:finpulse_dev_password@localhost:5432/finpulse",
    )

    # Séries do Banco Central (SGS) que serão coletadas por padrão.
    # Código SGS -> nome amigável da série
    BCB_SERIES = {
        1: "dolar_ptax",
        11: "selic_diaria",
        433: "ipca_mensal",
    }

    # Moedas cripto (CoinGecko) coletadas por padrão
    COINGECKO_COINS = ["bitcoin", "ethereum"]

    COINGECKO_VS_CURRENCY = "brl"


settings = Settings()
