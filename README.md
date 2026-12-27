<div align="center">

# 💊 Inventory MIS

**Batch-aware inventory management for small shops and pharmacies**

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-D71F00?logo=sqlalchemy&logoColor=white)
![Status](https://img.shields.io/badge/status-in%20development-orange)

</div>

Small pharmacies lose money on expired medicine, untracked customer credit and guesswork reordering. Inventory MIS is designed to track every batch from purchase to sale, so the owner knows what is in stock, what expires soon and what the shop really earned.

This is a university Management Information Systems project, built step by step. The database is complete and the API is in progress.

## 🚦 Project status

| Phase | Scope | Status |
|---|---|---|
| 1. Base system | Products, purchases, sales, login, returns, customer credit, expenses | 🔨 In progress |
| 2. Reports and dashboard | Seven SQL reports and a Streamlit dashboard | 📋 Planned |
| 3. Smart invoice upload | Read supplier invoices from PDF or photo | 📋 Planned |
| 4. Chatbot | Ask questions about the shop in plain language | 📋 Planned |
| 5. Forecasting | Demand forecast, reorder suggestions, weekly report | 📋 Planned |
| 6. AI agent | Draft purchase orders for the owner to approve | 📋 Planned |

**Done so far**

- [x] FastAPI project with health checks
- [x] PostgreSQL connection
- [x] 12-table database with Alembic migrations
- [ ] Products and suppliers API (in progress)

## 🧠 Design rules

- **First expired, first out.** A sale takes stock from the batch that expires first, and never from an expired batch.
- **One source of truth for stock.** Current stock is the sum of all stock movements. It is never stored separately.
- **Honest profit figures.** The unit cost is copied into each sale, so later price changes do not alter past profit.
- **Exact money.** Amounts use `NUMERIC`, never floating point.
- **People stay in control of AI.** Invoice data and purchase orders will take effect only after the owner approves them.

## 🏗️ Architecture

```mermaid
flowchart LR
    A[Streamlit<br/>planned] --> B[Router]
    B --> C[Schema]
    C --> D[Service]
    D --> E[Model]
    E --> F[(PostgreSQL)]
```

## 🗄️ Database

```mermaid
erDiagram
    suppliers ||--o{ purchases : supplies
    purchases ||--o{ purchase_items : contains
    products ||--o{ purchase_items : "bought as"
    users ||--o{ sales : records
    customers |o--o{ sales : makes
    sales ||--o{ sale_items : contains
    products ||--o{ sale_items : "sold as"
    purchase_items ||--o{ sale_items : "batch used"
    sale_items ||--o{ sale_returns : "returned in"
    users ||--o{ sale_returns : processes
    customers ||--o{ customer_payments : pays
    users ||--o{ expenses : records
    products ||--o{ stock_movements : tracks
    purchase_items ||--o{ stock_movements : "batch moved"
```

Each row in `purchase_items` is one batch, with its own cost, batch number and expiry date.

## 🚀 Getting started

You need Python 3.11 or newer, PostgreSQL and Git. Run these commands in Windows Command Prompt.

**1. Clone the repository**

```
git clone https://github.com/RafayAhmed817/Inventory_Management_System.git
cd Inventory_Management_System
```

**2. Create a virtual environment and install the packages**

```
python -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
```

**3. Create the database**

Run this in pgAdmin or `psql`:

```sql
CREATE DATABASE inventory_system;
```

**4. Create a `.env` file in the project root**

```
DATABASE_URL=postgresql+psycopg://USERNAME:PASSWORD@localhost:5432/inventory_system
```

Git ignores this file. Never commit it.

**5. Create the tables**

```
alembic upgrade head
```

**6. Start the server**

```
fastapi dev app\main.py
```

Open <http://127.0.0.1:8000/docs> for the interactive API documentation.

## 🧪 Tests

PostgreSQL must be running.

```
python -m pytest
```

## 📁 Project structure

```
app/
  main.py       application entry point
  core/         settings and database connection
  models/       SQLAlchemy tables
  schemas/      request and response shapes
  routers/      API endpoints
migrations/     Alembic migrations
tests/          automated tests
```

## 📄 License

Released under the [MIT License](LICENSE).

## 👤 Author

**Rafay Ahmed**
