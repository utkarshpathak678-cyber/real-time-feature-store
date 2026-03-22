# 🚀 Real-Time Feature Store (ML Infrastructure)

## 📌 Overview
This project implements a real-time feature store for machine learning systems with streaming ingestion and low-latency serving.

---

## ⚙️ Features
- Real-time streaming ingestion pipeline
- Redis-based low latency serving
- PostgreSQL persistent storage
- Asynchronous feature processing

---

## 🧠 Architecture
Streaming Data → Ingestion → Processing → Redis → API → ML Model

---

## 🛠️ Tech Stack
- Python (FastAPI)
- Redis
- PostgreSQL
- Docker

---

## ▶️ Run

docker-compose up

uvicorn app.main:app --reload