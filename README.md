# 🚔 CrimeIQ — Crime Pattern & City Safety Analytics Platform

[![Python](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13%20%7C%203.14-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.x-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![MongoDB](https://img.shields.io/badge/MongoDB-Document_Store-47A248?style=for-the-badge&logo=mongodb&logoColor=white)](https://www.mongodb.com/)
[![Apache Spark](https://img.shields.io/badge/Apache_Spark-PySpark_3.5+-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)](https://spark.apache.org/)
[![Chart.js](https://img.shields.io/badge/Chart.js-4.x-FF6384?style=for-the-badge&logo=chartdotjs&logoColor=white)](https://www.chartjs.org/)

**CrimeIQ** is an end-to-end crime pattern intelligence and city safety analytics platform. Built with a sleek law enforcement command-center aesthetic, it combines modern web technologies with distributed big data processing to deliver actionable safety metrics, hotspot detection, and trend forecasting across major metropolitan areas.

---

## 📑 Table of Contents

- [System Architecture](#-system-architecture)
- [Key Features](#-key-features)
- [Repository Structure](#-repository-structure)
- [Prerequisites](#-prerequisites)
- [Installation & Setup](#-installation--setup)
- [Running the Platform](#-running-the-platform)
- [PySpark Distributed Analytics](#-pyspark-distributed-analytics)
- [Regenerating Dataset](#-regenerating-dataset)
- [REST API Reference](#-rest-api-reference)
- [Environment Variables](#-environment-variables)
- [Troubleshooting](#-troubleshooting)

---

## 🏛 System Architecture

```text
┌───────────────────────────────────────────────────────────────┐
│                     Synthetic Data Generator                   │
│          5,000 Multi-City Crime Records (2020–2024)            │
└───────────────────────────────┬───────────────────────────────┘
                                │ CSV Output
        ┌───────────────────────┴───────────────────────┐
        ▼                                               ▼
┌──────────────────────────────┐        ┌──────────────────────────────┐
│       MongoDB Database       │        │   Apache PySpark 3.5 Engine  │
│  Collection: crimeiq_db      │        │  8 Distributed Batch Jobs    │
└───────────────┬──────────────┘        └──────────────────────────────┘
                │ PyMongo Aggregations
                ▼
┌──────────────────────────────┐
│       Flask REST API         │ ◄─── Serves APIs & Static Assets
│   (Port 5000 / JSON Routes)  │
└───────────────┬──────────────┘
                │ JSON Payloads
                ▼
┌──────────────────────────────┐
│   Command Center Dashboard   │
│  Deep Navy Theme + Chart.js  │
└──────────────────────────────┘
```

---

## ✨ Key Features

- **📊 Command Overview**: Real-time KPI telemetry (Total Incidents, Critical Cases, Arrest Clearance Rate, Avg Police Response Time), monthly incident curves, crime type share, and YoY volume.
- **🗺️ Hotspot & District Drilldown**: City-by-city volume, arrest rates, and response times across 15 major cities with district-level drilldowns (e.g., Manhattan, Brooklyn, Lincoln Park, Downtown).
- **🕐 Temporal & Environmental Patterns**: Peak incident trends broken down by shift (*Morning*, *Afternoon*, *Night*), day of the week, weather impact (*Rainy*, *Clear*, *Stormy*, *Foggy*), and premises type.
- **⚠️ Severity & Emergency Response**: Severity distribution (*Low*, *Medium*, *High*, *Critical*) correlated with minimum, maximum, and average emergency response times.
- **👤 Demographics & Recidivism**: Victim demographic breakdown (age groups, gender) and repeat offender recidivism patterns across crime types.
- **💰 Property Damage & Weapon Profiling**: Financial impact tracking ($ USD) and weapon distribution (*Firearms*, *Knives*, *Blunt Objects*, etc.).
- **🗃️ Real-Time Incident Explorer**: Dynamic paginated incident browser (50 records/page) with full-text search across IDs, cities, districts, and statuses with severity filtering.
- **⚡ PySpark Big Data Engine**: Standalone distributed analytics script executing 8 analytical aggregation jobs using Spark DataFrames and SQL functions.
- **🖨️ Executive Report Export**: Instant single-click export function for operational summaries and command briefings.

---

## 📂 Repository Structure

```text
crimeIQ/
├── .gitignore                      # Git ignore file for Python, Spark, IDE, and OS
├── README.md                       # Comprehensive platform documentation
├── run.py                          # Unified one-command platform launcher
└── crimeiq/
    ├── backend/
    │   ├── app.py                  # Flask REST API + MongoDB aggregator + Frontend static server
    │   └── requirements.txt        # Python package dependencies
    ├── data/
    │   ├── crime_data.csv          # 5,000 incident dataset (23 attributes)
    │   └── generate_dataset.py     # Reproducible synthetic dataset generator
    ├── frontend/
    │   └── index.html              # Single-page Command Center Dashboard (HTML5, CSS3, Chart.js)
    └── spark/
        └── spark_analysis.py       # Apache PySpark 8-job distributed analytics script
```

---

## 📋 Prerequisites

Before running CrimeIQ, ensure you have the following installed:

1. **Python**: Version `3.10` or newer (fully tested on Python 3.10, 3.11, 3.12, 3.13, and 3.14).
2. **MongoDB Community Server**: Running locally on port `27017` (or provide a remote MongoDB Atlas connection URI).
3. **Java Runtime Environment (JRE/JDK)**: Java 17 LTS or Java 11 (required for running the Apache PySpark jobs).

---

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ganagowda24/crimeIQ.git
cd crimeIQ
```

### 2. Set Up a Virtual Environment (Optional but Recommended)

```bash
# Windows (Command Prompt / PowerShell)
python -m venv .venv
.venv\Scripts\activate

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Python Dependencies

```bash
pip install -r crimeiq/backend/requirements.txt
```

---

## 🖥️ Running the Platform

### Start the Dashboard & API

Run the unified root launcher:

```bash
python run.py
```

*Alternatively, run the backend module directly:*
```bash
python crimeiq/backend/app.py
```

1. On the first run, the server will automatically seed the 5,000 crime records from `crimeiq/data/crime_data.csv` into MongoDB (`crimeiq_db.crimes`).
2. Open your web browser and navigate to:
   ```text
   http://localhost:5000/
   ```
3. You will be greeted by the CrimeIQ Law Enforcement Command Center with live statistics!

---

## ⚡ PySpark Distributed Analytics

CrimeIQ includes an Apache PySpark analytics engine that runs distributed computations across all 5,000 incident records.

To execute the 8 analytics jobs:

```bash
python crimeiq/spark/spark_analysis.py
```

### Analytical Jobs Executed:
- **Job 1**: Crime Type Incident Summary & Property Damage
- **Job 2**: Metropolitan Risk Ranking & Arrest Clearance %
- **Job 3**: Shift-Based Incident Distribution (*Morning / Afternoon / Night*)
- **Job 4**: Top 15 High-Risk Urban Districts
- **Job 5**: Weapon Usage & Response Times
- **Job 6**: Weather Conditions vs. Crime Frequency
- **Job 7**: Victim Demographics Analysis (Age Group & Gender)
- **Job 8**: Total, Average, and Peak Property Damage Analysis

> **Java Note for PySpark**: Apache Spark requires Java 8, 11, or 17 LTS. The `spark_analysis.py` script automatically detects installed compatible JDKs on your system (e.g. `C:\Program Files\Java\jdk-17`). If needed, set your `JAVA_HOME` environment variable before running.

---

## 🎲 Regenerating Dataset

To re-seed or generate a fresh batch of 5,000 realistic crime incidents:

```bash
python crimeiq/data/generate_dataset.py
```

This updates `crimeiq/data/crime_data.csv` with 23 features including `crime_id`, `date_time`, `year`, `month`, `day_of_week`, `shift`, `city`, `district`, `crime_type`, `severity`, `location_type`, `weather`, `weapon_used`, `status`, `officers_deployed`, `response_time_min`, `victim_age_group`, `victim_gender`, `repeat_offender`, `property_damage_usd`, `arrests_made`, `latitude`, and `longitude`.

---

## 📡 REST API Reference

The Flask backend exposes rich REST endpoints:

| Method | Endpoint | Description | Query Parameters |
|:---|:---|:---|:---|
| `GET` | `/` | Serves the interactive Command Center dashboard | None |
| `GET` | `/api/health` | Healthcheck and collection record count | None |
| `GET` | `/api/overview` | Overall KPIs (total, critical, arrests, avg response, damage) | None |
| `GET` | `/api/crime_types` | Incident count, arrests, clearance rate by crime type | None |
| `GET` | `/api/severity` | Breakdown of Low, Medium, High, Critical cases | None |
| `GET` | `/api/cities` | City-level statistics across all 15 monitored cities | None |
| `GET` | `/api/districts` | District-level breakdown for a specified city | `city` (e.g. `New York`) |
| `GET` | `/api/monthly_trend`| Chronological monthly trend with incident/arrest/critical counts | None |
| `GET` | `/api/day_of_week` | Monday through Sunday volume and arrest rates | None |
| `GET` | `/api/shifts` | Incident breakdown by Morning, Afternoon, and Night shifts | None |
| `GET` | `/api/locations` | Incidents and property damage by premise/location type | None |
| `GET` | `/api/weapons` | Weapon distribution in reported crimes | None |
| `GET` | `/api/weather` | Weather condition breakdown with critical case correlation | None |
| `GET` | `/api/victims` | Age groups and gender demographics of victims | None |
| `GET` | `/api/status` | Case disposition breakdown (Arrested, Closed, Unsolved, etc.) | None |
| `GET` | `/api/response_time`| Response times (min, avg, max) segmented by severity | None |
| `GET` | `/api/damage` | Property damage metrics grouped by crime type | None |
| `GET` | `/api/repeat_offenders` | Recidivism stats: repeat vs. first-time offender comparison | None |
| `GET` | `/api/yearly` | Year-over-year incident, arrest, and damage comparison | None |
| `GET` | `/api/records` | Paginated search of records with severity filtering | `page`, `limit`, `search`, `filter` |

---

## ⚙️ Environment Variables

Configure CrimeIQ by setting standard environment variables:

| Variable | Default Value | Description |
|:---|:---|:---|
| `MONGO_URI` | `mongodb://localhost:27017/` | MongoDB connection connection string |
| `JAVA_HOME` | System Default | Java SDK installation path for PySpark |
| `PYTHONIOENCODING` | `utf-8` | Recommended terminal output encoding |

---

## 🛠️ Troubleshooting

### 1. MongoDB Connection Refused / Service Offline
- Ensure MongoDB is started:
  - **Windows**: Run `net start MongoDB` or check Services for "MongoDB Server".
  - **Linux / macOS**: Run `sudo systemctl start mongod` or `brew services start mongodb-community`.
- If using MongoDB Atlas, export your connection string:
  ```bash
  set MONGO_URI=mongodb+srv://<username>:<password>@cluster0.mongodb.net/?retryWrites=true&w=majority
  ```

### 2. PySpark `UnsupportedOperationException: getSubject is not supported`
- This occurs when PySpark is run using Java 24 or newer (which terminally removed security manager internals).
- **Solution**: The script auto-detects JDK 17. If using a manual Java path, set `JAVA_HOME` to a Java 17 LTS installation:
  ```powershell
  $env:JAVA_HOME = "C:\Program Files\Java\jdk-17"
  ```

### 3. Windows Terminal Character Encoding
- On older Windows Command Prompts, UTF-8 emojis or box characters may raise `UnicodeEncodeError`.
- **Solution**: The scripts now automatically configure `sys.stdout.reconfigure(encoding="utf-8")`. You can also set `$env:PYTHONIOENCODING="utf-8"` in PowerShell.


---

## 👨‍💻 Author & Maintainer

**Gana Gowda**
- **GitHub**: [@ganagowda24](https://github.com/ganagowda24)
- **Repository**: [crimeIQ](https://github.com/ganagowda24/crimeIQ)
- **Email**: [ganagowda24@gmail.com](mailto:ganagowda24@gmail.com)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
