<div align="center">

# 🚔 CrimeIQ
### Real-Time Crime Pattern & City Safety Analytics Platform

*An enterprise-grade law enforcement analytics command center combining MongoDB document storage, Flask REST APIs, and Apache PySpark distributed computing with high-performance Chart.js visual telemetry.*

<p align="center">
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-features">Features</a> •
  <a href="#-tech-stack">Tech Stack</a> •
  <a href="#-pyspark-analytics">PySpark Engine</a> •
  <a href="#-api-reference">API</a> •
  <a href="#-author">Author</a>
</p>

[![Python Version](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.x-000000?style=flat-square&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![MongoDB](https://img.shields.io/badge/MongoDB-4.x%2F5.x%2F6.x-47A248?style=flat-square&logo=mongodb&logoColor=white)](https://www.mongodb.com/)
[![Apache Spark](https://img.shields.io/badge/PySpark-3.5%2B-E25A1C?style=flat-square&logo=apachespark&logoColor=white)](https://spark.apache.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)

</div>

---

## ⚡ Overview

**CrimeIQ** is an interactive command center designed to analyze multi-city urban incident patterns, assess emergency response metrics, and uncover safety trends across **5,000+ incident records** spanning 15 metropolitan areas.

- 📊 **Command Dashboard**: Real-time incident tracking, arrest rates, and response metrics.
- 🗺️ **Hotspot Intelligence**: Granular drilldowns from 15 cities down to district level.
- ⚡ **Distributed Big Data**: 8 parallel PySpark batch jobs for large-scale pattern detection.
- 🔍 **Incident Explorer**: Real-time searchable and filterable database explorer.

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|:---|:---|:---|
| **Frontend** | HTML5, CSS3 (Dark Navy UI), Chart.js 4 | Command Center dashboard & real-time telemetry |
| **Backend API** | Python, Flask, Flask-CORS | REST endpoints & static application server |
| **Database** | MongoDB (`crimeiq_db.crimes`) | Flexible NoSQL document store for incident data |
| **Big Data Engine** | Apache PySpark 3.5+ (Java 17 LTS) | Distributed batch processing & analytical aggregations |

---

## 🚀 Quick Start

Get CrimeIQ running in under 2 minutes:

### 1. Clone & Navigate
```bash
git clone https://github.com/ganagowda24/crimeIQ.git
cd crimeIQ
```

### 2. Install Dependencies
```bash
pip install -r crimeiq/backend/requirements.txt
```

### 3. Launch Platform
```bash
python run.py
```

> 🌐 **Dashboard**: Open **[http://localhost:5000](http://localhost:5000)** in your browser.  
> *(Data seeds automatically into MongoDB on the first run).*

---

## 📊 Features

- **Command Overview**: Top-level KPIs (Total Incidents, Critical Cases, Arrest Rates, Avg Response Time), monthly incident curves, and YoY comparisons.
- **Crime Hotspots**: Spatial analysis across 15 major cities with district-level drilldowns (e.g., Manhattan, Lincoln Park, Downtown).
- **Temporal Patterns**: Incident frequency breakdown across shifts (*Morning*, *Afternoon*, *Night*), days of the week, and weather conditions.
- **Severity & Clearance**: Incident severity classifications correlated against police response velocity and arrest clearance rates.
- **Demographics & Recidivism**: Victim age/gender profiles and repeat offender patterns across crime categories.
- **Incident Database**: Real-time paginated table with multi-field search and severity filters.
- **Executive Export**: Single-click report export and print functionality.

---

## ⚡ PySpark Distributed Analytics

CrimeIQ includes an Apache PySpark analytics engine to run distributed batch computations:

```bash
python crimeiq/spark/spark_analysis.py
```

<details>
<summary><b>🔍 View the 8 PySpark Distributed Jobs</b></summary>
<br>

| Job | Description | Output Focus |
|:---|:---|:---|
| **Job 1** | Crime Type Summary | Volume, arrest count, response time, damage |
| **Job 2** | City Risk Ranking | Metropolitan arrest clearance % and critical cases |
| **Job 3** | Shift Pattern Analysis | Distribution across Morning, Afternoon, and Night |
| **Job 4** | High-Risk Districts | Top 15 multi-city high-risk urban zones |
| **Job 5** | Weapon Usage Profiling | Weapon type frequency and clearance rates |
| **Job 6** | Weather Correlation | Incident frequency across weather environments |
| **Job 7** | Victim Demographics | Cross-tabulation of age brackets and gender |
| **Job 8** | Financial Loss Analysis | Total, average, and peak property damage values |

</details>

---

## 📡 API Reference

<details>
<summary><b>🔍 View REST API Endpoints</b></summary>
<br>

| Method | Endpoint | Description | Query Parameters |
|:---|:---|:---|:---|
| `GET` | `/` | Command Center web dashboard | None |
| `GET` | `/api/health` | Service health & record count | None |
| `GET` | `/api/overview` | Executive KPI metrics | None |
| `GET` | `/api/crime_types` | Crime volume & arrest clearance % | None |
| `GET` | `/api/cities` | Multi-city comparison statistics | None |
| `GET` | `/api/districts` | District breakdown for a city | `city` (e.g. `New York`) |
| `GET` | `/api/monthly_trend` | Timeline incident trend data | None |
| `GET` | `/api/shifts` | Shift breakdown (*Morning/Afternoon/Night*) | None |
| `GET` | `/api/records` | Paginated incident record search | `page`, `limit`, `search`, `filter` |

</details>

---

## 👨‍💻 Author

**Gana Gowda**
- **GitHub**: [@ganagowda24](https://github.com/ganagowda24)
- **Repository**: [crimeIQ](https://github.com/ganagowda24/crimeIQ)
- **Email**: [ganagowda24@gmail.com](mailto:ganagowda24@gmail.com)

---

## 📄 License

Distributed under the **MIT License**. See `LICENSE` for more information.
