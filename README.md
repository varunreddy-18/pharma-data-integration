# 💊 Pharmacy Data Integration & Analytics System

## 📌 Overview

This project is an end-to-end **data engineering pipeline** that processes pharmaceutical sales data, transforms it into a structured format, and enables analytics through APIs and an interactive dashboard.

---

## 🚀 Key Features

* 🔄 Data ingestion from CSV
* 🧹 Data cleaning & validation (Pandas)
* 🔗 Data transformation & normalization
* 🗄️ MySQL database integration
* 🌐 REST APIs using Flask
* 📊 Interactive dashboard using Streamlit
* 📈 Analytics on 250K+ records

---

## 🏗️ Architecture

```text
CSV → Pandas → Cleaning → Transformation → MySQL → Flask API → Streamlit Dashboard
```

---

## ⚙️ Tech Stack

* **Language**: Python
* **Data Processing**: Pandas
* **Database**: MySQL
* **Backend API**: Flask
* **Dashboard**: Streamlit

---

## 📊 Dashboard Features

* 📅 Monthly sales trends
* 🌍 Sales by city
* 🏆 Top-performing products
* 🎛️ Dynamic filters (date, city, product)
* 📊 KPI metrics (revenue, orders, avg order value)

---

## 🔌 API Endpoints

| Endpoint             | Description               |
| -------------------- | ------------------------- |
| `/api/top-products`  | Top 5 products by revenue |
| `/api/sales-by-city` | Revenue grouped by city   |
| `/api/monthly-sales` | Monthly sales trend       |
| `/api/health`        | API health check          |

---

## 📁 Project Structure

```text
app/
  ingestion/
  cleaning/
  transformation/
  database/
  api/
  dashboard/

data/
scripts/
```

---

## ▶️ How to Run

### 1. Clone repository

```bash
git clone https://github.com/YOUR_USERNAME/pharma-data-integration.git
cd pharma-data-integration
```

---

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Setup MySQL

* Create database: `pharma_db`
* Run table creation SQL

---

### 4. Run pipeline

```bash
python scripts/run_pipeline.py
```

---

### 5. Run API

```bash
python app/api/routes.py
```

---

### 6. Run dashboard

```bash
streamlit run app/dashboard/dashboard.py
```

---

## 📈 Sample Insights

* Identify top-selling pharmaceutical products
* Analyze regional sales performance
* Track revenue trends over time

---

## 💡 Highlights

* Processed **250K+ sales records**
* Built modular ETL pipeline
* Designed normalized relational schema
* Enabled real-time analytics via APIs and dashboard

---

## 🔮 Future Improvements

* Add authentication to APIs
* Deploy dashboard online
* Add real-time streaming pipeline
* Optimize database queries

---

## 👨‍💻 Author

Varun Reddy
