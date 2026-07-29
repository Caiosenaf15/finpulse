import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from app.config import settings
from app.storage.models import Base, SerieData

engine = create_engine(settings.DATABASE_URL, future=True)


def criar_tabelas() -> None:
    """Cria as tabelas no banco de dados, caso ainda não existam."""
    Base.metadata.create_all(engine)


def salvar_dataframe(df: pd.DataFrame) -> int:
    """
    Salva um DataFrame de série temporal no banco, fazendo upsert
    (insere novos pontos, ignora os que já existem para a mesma
    combinação serie + data).

    Retorna a quantidade de linhas processadas.
    """
    if df.empty:
        return 0

    registros = df.to_dict(orient="records")

    with Session(engine) as session:
        stmt = insert(SerieData).values(registros)
        stmt = stmt.on_conflict_do_nothing(constraint="uq_serie_data")
        session.execute(stmt)
        session.commit()

    return len(registros)


def carregar_series(nomes_series: list[str] | None = None) -> pd.DataFrame:
    """Carrega os dados salvos no banco, opcionalmente filtrando por série."""
    query = "SELECT serie, data, valor, fonte FROM series_data ORDER BY serie, data"

    with engine.connect() as conn:
        df = pd.read_sql(query, conn)

    if nomes_series:
        df = df[df["serie"].isin(nomes_series)].reset_index(drop=True)

    return df
