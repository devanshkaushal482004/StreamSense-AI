# StreamSense AI: AAVAIL Revenue Prediction API 🚀

An end-to-end, containerized Machine Learning pipeline and REST API built for predicting user revenue for the fictional AAVAIL streaming service. This project serves as the Capstone submission for the **IBM AI Enterprise Workflow: AI in Production** course on Coursera.

## 📖 Project Overview

This repository demonstrates a complete ML lifecycle in production, satisfying rigorous peer-review standards:
- **Data Ingestion:** Automated scripts to fetch, clean, and engineer features from raw streaming data.
- **Exploratory Data Analysis (EDA):** Visual investigations of revenue distributions and feature importance.
- **Model Training & Comparison:** Implementation of multiple models (e.g., Baseline Dummy Regressor vs. Random Forest) with performance metric comparisons.
- **Production API:** A robust Flask-based REST API serving real-time predictions.
- **Logging & Monitoring:** Comprehensive request and performance logging to track API latency and prediction history.
- **Testing:** Isolated unit tests covering the API endpoints, model logic, and logging mechanisms.
- **Containerization:** Fully Dockerized application ready for scalable deployment.

## 🛠️ Tech Stack
- **Language:** Python 3.9
- **Machine Learning:** `scikit-learn`, `pandas`, `numpy`
- **Web Framework:** `Flask`
- **Testing:** `unittest`
- **Containerization:** `Docker`
- **Data Visualization:** `matplotlib`, `seaborn`

## 🚀 Getting Started

### 1. Run Locally (Without Docker)
```bash
# Install dependencies
pip install -r requirements.txt

# Run the API
python app.py
```

### 2. Run with Docker
```bash
# Build the image
docker build -t aavail-api .

# Run the container
docker run -p 8080:8080 aavail-api
```

## 🧪 Testing

This project includes a comprehensive test suite that isolated from production logs and models.
```bash
python run_tests.py
```

## 📊 Endpoints

### `GET /predict`
Predicts the revenue for a given user profile.

**Parameters:**
- `country`: The country code (e.g., `us`, `uk`, `all`). Defaults to `all`.
- `views`: Number of streams/views. Defaults to `50.0`.
- `duration`: Watch duration in minutes. Defaults to `30.0`.

**Example Request:**
```
curl "http://localhost:8080/predict?country=uk&views=120&duration=45"
```
