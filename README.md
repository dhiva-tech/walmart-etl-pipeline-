# Walmart ETL Pipeline

## 📌 Project Overview

This project implements an **End-to-End ETL (Extract, Transform, Load) Pipeline** using Python.

The pipeline processes Walmart dataset, cleans the data, and loads it into a MySQL database.

---

## ⚙️ Tech Stack

* Python
* Pandas
* MySQL
* SQLAlchemy

---

## 🔄 ETL Workflow

### 1. Extract

* Load data from CSV file

### 2. Transform

* Remove duplicates
* Handle missing values
* Clean column names
* Convert data types

### 3. Load

* Store cleaned data into MySQL database

---

## 📂 Project Structure

* `_extract.py` → Data extraction
* `_transform.py` → Data cleaning & transformation
* `_load.py` → Load into database
* `main.py` → Pipeline execution

---

## ▶️ How to Run

```bash
python main.py
```

---

## 💡 Key Features

* Modular ETL pipeline
* Data cleaning using Pandas
* Database integration

---

## 📈 Future Improvements

* Add logging
* Add Airflow scheduling
* Deploy pipeline on cloud

---

## 👨‍💻 Author

Dhivakar
