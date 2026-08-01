# 💱 Currency Exchange ETL Pipeline

A production-ready ETL pipeline that extracts daily exchange rates from the Central Bank of Uzbekistan (CBU), stores them in PostgreSQL (Supabase), transforms the data using a Bronze/Silver architecture, and visualizes it in Power BI Cloud.

---

# 🚀 Project Architecture

```
                Central Bank of Uzbekistan API
                           │
                           ▼
                    Python ETL Pipeline
                           │
          ┌────────────────┴────────────────┐
          ▼                                 ▼
     Bronze Layer                     Silver Layer
          │                                 │
          └────────────────┬────────────────┘
                           ▼
                  Supabase PostgreSQL
                           │
                           ▼
                    Power BI Desktop
                           │
                           ▼
                  Power BI Service (Cloud)
```

---

# 📊 Technologies

- Python 3
- PostgreSQL
- Supabase
- Pandas
- Psycopg3
- Requests
- Git
- GitHub
- Power BI Desktop
- Power BI Service

---

# 📂 Project Structure

```
currency-exchange-etl/
│
├── app/
│   ├── db.py
│   ├── extract.py
│   ├── load.py
│   ├── transform.py
│   ├── load_silver.py
│   └── pipeline.py
│
├── requirements.txt
├── .env
└── README.md
```

---

# ⚙️ ETL Workflow

## Extract

- Connects to the Central Bank of Uzbekistan API
- Downloads daily exchange rates
- Returns JSON data

---

## Bronze Layer

Stores raw API data.

- Raw JSON
- Original currency names
- Exchange rate
- Difference
- Source system
- Load timestamp

---

## Silver Layer

Transforms raw data into analytics-ready format.

Features:

- Rate per unit
- Currency direction
- Appreciation flag
- Depreciation flag
- Data type conversion

---

# 📈 Dashboard

The Power BI dashboard contains:

- Total Currency
- Average Exchange Rate
- Increased Currency
- Decreased Currency
- Currency Table

Published to:

✅ Power BI Service

---

# ☁️ Cloud Architecture

```
CBU API
    │
    ▼
Python ETL
    │
    ▼
Supabase PostgreSQL
    │
    ▼
Power BI Cloud
```

---

# 🔄 Refresh Strategy

Python ETL runs daily.

Power BI Service refreshes automatically after the ETL process finishes.

---

# 🗄 Database Layers

## Bronze

Raw data storage

## Silver

Cleaned and transformed data

---

# 📌 Features

- Automated ETL
- PostgreSQL storage
- Cloud database
- REST API integration
- Power BI Dashboard
- Scheduled Refresh
- Git Version Control

---

# 📸 Dashboard Preview

(Add your Power BI dashboard screenshot here)

---

# 👨‍💻 Author

Developed by Jura

Data Analytics | ETL | PostgreSQL | Power BI | Python