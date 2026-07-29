"""
Ponto de entrada para rodar a coleta periodicamente em background,
usando APScheduler. Pensado para rodar como um processo separado
dentro do container (ex: `python -m app.scheduler.run_scheduler`).
"""

import time

from apscheduler.schedulers.background import BackgroundScheduler

from app.scheduler.jobs import executar_coleta_completa

INTERVALO_HORAS = 6


def iniciar() -> None:
    scheduler = BackgroundScheduler()
    scheduler.add_job(
        executar_coleta_completa,
        "interval",
        hours=INTERVALO_HORAS,
        next_run_time=None,  # roda imediatamente na primeira vez
    )
    scheduler.start()

    # Executa uma vez assim que o processo sobe
    executar_coleta_completa()

    try:
        while True:
            time.sleep(60)
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()


if __name__ == "__main__":
    iniciar()
