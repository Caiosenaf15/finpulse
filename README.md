# 📊 FinPulse

Pipeline de ETL em Python que coleta séries econômicas do **Banco Central do Brasil** e cotações de **criptomoedas**, processa e armazena os dados em **PostgreSQL**, e exibe tudo em um **dashboard interativo** — totalmente containerizado com Docker.

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-dashboard-FF4B4B?logo=streamlit&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-compose-2496ED?logo=docker&logoColor=white)
![Tests](https://img.shields.io/badge/tests-passing-brightgreen)

---

## 🎯 Sobre o projeto

O FinPulse nasceu como um projeto de portfólio para praticar um pipeline de **ETL (Extract, Transform, Load)** de ponta a ponta: coleta de dados reais de APIs públicas, limpeza e transformação com `pandas`, persistência em banco relacional, agendamento automático e visualização — tudo com testes automatizados e execução containerizada.

**Fontes de dados:**
- 🏦 [Banco Central do Brasil (SGS)](https://dadosabertos.bcb.gov.br/) — dólar (PTAX), Selic, IPCA
- 🪙 [CoinGecko](https://www.coingecko.com/en/api/documentation) — Bitcoin, Ethereum (preço em BRL)

---

## 🏗️ Arquitetura

```
┌─────────────┐     ┌──────────────┐     ┌────────────┐     ┌────────────┐
│  Collectors │ ──▶ │  Transform   │ ──▶ │  Storage    │ ──▶ │  Dashboard │
│ (BCB, Coin- │     │  (pandas:    │     │ (PostgreSQL │     │ (Streamlit)│
│  Gecko APIs)│     │  limpeza)    │     │  via SQL-   │     │            │
│             │     │              │     │  Alchemy)   │     │            │
└─────────────┘     └──────────────┘     └────────────┘     └────────────┘
       ▲
       │ agendado a cada 6h (APScheduler)
```

Cada etapa é isolada em seu próprio módulo — trocar uma fonte de dados ou o
banco não exige mexer no resto do pipeline.

---

## 🧰 Stack

| Camada          | Tecnologia                     |
|-----------------|---------------------------------|
| Linguagem       | Python 3.12                    |
| Coleta          | `requests`                     |
| Transformação   | `pandas`                       |
| Banco de dados  | PostgreSQL + SQLAlchemy        |
| Agendamento     | APScheduler                    |
| Dashboard       | Streamlit                      |
| Testes          | pytest                         |
| Infraestrutura  | Docker / docker-compose        |

---

## 🚀 Como rodar

### Com Docker (recomendado)

```bash
git clone https://github.com/Caiosenaf15/finpulse.git
cd finpulse
cp .env.example .env
docker compose up --build
```

Acesse o dashboard em **http://localhost:8501**.

Isso sobe três serviços:
- `db` — PostgreSQL
- `collector` — roda a coleta a cada 6h (e uma vez assim que sobe)
- `dashboard` — Streamlit

### Sem Docker

<details>
<summary>Clique para expandir</summary>

```bash
python3 -m venv .venv
source .venv/bin/activate        # Linux/Mac
# .venv\Scripts\activate         # Windows

pip install -r requirements.txt
cp .env.example .env

# requer um PostgreSQL rodando localmente
python -m app.scheduler.jobs           # roda a coleta
streamlit run app/dashboard/streamlit_app.py   # abre o dashboard
```

</details>

### Rodando os testes

```bash
pytest
```

---

## 📁 Estrutura do projeto

```
finpulse/
├── app/
│   ├── collectors/       # coleta de dados (BCB, CoinGecko)
│   ├── transform/        # limpeza e transformação com pandas
│   ├── storage/          # models e acesso ao banco (SQLAlchemy)
│   ├── scheduler/        # agendamento da coleta periódica
│   ├── dashboard/        # app Streamlit
│   └── config.py         # configurações centrais (lidas do .env)
├── tests/                # testes automatizados (pytest)
├── docker-compose.yml
├── Dockerfile
└── requirements.txt
```

---

## 🔭 Possíveis evoluções

- [ ] Novas fontes de dados (IBGE, ações via `yfinance`, mais moedas)
- [ ] Alertas automáticos (e-mail/Telegram) quando uma série variar acima de X%
- [ ] Deploy público do dashboard (Streamlit Community Cloud / Render)
- [ ] CI com GitHub Actions rodando os testes a cada push

---

## 👤 Autor

**Caio Sena**
[GitHub](https://github.com/Caiosenaf15)

## 📄 Licença

Este projeto está sob a licença MIT.
