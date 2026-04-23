# GuardianShield AI: Hybrid Fraud Detection System

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Next.js](https://img.shields.io/badge/Next.js-15-black.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

GuardianShield AI is a production-ready fraud detection engine designed to identify illicit banking transactions using a **Hybrid ML Architecture**. By combining supervised learning for known patterns and unsupervised learning for anomaly detection, the system provides a robust defense against evolving financial crimes.

---

## Key Features

* **Hybrid Inference Engine**: Integrates **Random Forest** (Supervised) and **Isolation Forest** (Unsupervised) to catch both known fraud types and "zero-day" anomalies.
* **Real-time Dashboard**: A sleek Next.js 15 interface featuring live audit trails and performance telemetry.
* **Production Traceability**: Every prediction is assigned a unique `correlation_id` for downstream logging and forensic auditing.
* **Model Health Monitoring**: Native tracking of Precision, Recall, and F1-Scores directly within the UI.
* **Cloud Ready**: Includes a modular structure with `lambda_handler.py` for easy deployment to AWS/GCP.



## Project Architecture

```text
bankingfraud_detection/
├── src/               # ML Core & API
│   ├── app.py         # FastAPI Backend
│   ├── train.py       # Model Training Pipeline
│   └── inference.py   # Hybrid Logic Layer
├── frontend/          # Next.js 15 Dashboard
├── models/            # Serialized ML Artifacts (.joblib)
├── notebooks/         # Exploratory Data Analysis (EDA)
├── scripts/           # Utility & Mock Data Scripts
└── data/              # Data (Raw & Processed - Ignored by Git)
```


## Hybrid Detection Logic
Unlike standard fraud detectors, this system employs a dual-layered approach:
*	1.	Supervised (Random Forest): Trained on the PaySim dataset to identify high-probability fraudulent behaviors based on historical patterns.
* 2.	Unsupervised (Isolation Forest): Detects "Zero-Day" fraud by identifying transactions that deviate significantly from the norm, even if they don't match known fraud signatures.


## Tech Stack
*	ML Backend: Scikit-learn, Pandas, Joblib.
*	API Framework: FastAPI, Uvicorn.
*	Frontend: Next.js 15 (App Router), TypeScript, Tailwind CSS, Lucide Icons.
*	Data Source: PaySim Synthetic Financial Dataset (6.3M+ records).


## Getting Started

### 1. Clone the Repository
```bash
git clone [https://github.com/deevredd/banking-fraud-detection.git](https://github.com/deevredd/banking-fraud-detection.git)
cd banking-fraud-detection
```


### 2. Setup Backend (Python)
```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies and start FastAPI
pip install -r requirements.txt
python3 src/app.py
```


### 3. Setup Frontend (Node.js)
```bash
cd frontend
npm install
npm run dev
```















