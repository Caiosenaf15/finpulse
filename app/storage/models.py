from datetime import datetime

from sqlalchemy import DateTime, Float, String, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class SerieData(Base):
    """
    Tabela única que guarda todos os pontos de todas as séries coletadas
    (financeiras e cripto). Simples de propósito: evita over-engineering
    no início do projeto.
    """

    __tablename__ = "series_data"
    __table_args__ = (
        UniqueConstraint("serie", "data", name="uq_serie_data"),
    )

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    serie: Mapped[str] = mapped_column(String(100), index=True)
    data: Mapped[datetime] = mapped_column(DateTime, index=True)
    valor: Mapped[float] = mapped_column(Float)
    fonte: Mapped[str] = mapped_column(String(50))
    coletado_em: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow
    )

    def __repr__(self) -> str:
        return f"<SerieData {self.serie} {self.data.date()} {self.valor}>"
