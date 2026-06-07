# TrafficIQ 🚦

AI/ML Based Adaptive Traffic Signal Control System using Physical Sensor Fusion.

## Overview

TrafficIQ dynamically adjusts traffic signal timings based on real-time traffic density.

The system uses:

- IR Sensors
- Ultrasonic Sensors
- Machine Learning
- Flask Backend
- Live Dashboard

## Features

- Vehicle counting
- Vehicle classification
- Green time prediction
- Real-time dashboard
- Adaptive traffic control

## Technology Stack

- Python
- Flask
- HTML/CSS/JavaScript
- Scikit-Learn
- XGBoost (project design)
- ESP32 / Arduino

## Architecture

Vehicles
→ Sensors
→ Flask API
→ ML Model
→ Green Time Prediction
→ Dashboard

## Running Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Start server:

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000/api/latest-prediction
```

## Project Report

See:

docs/TrafficIQ_Report.pdf

## Team

- Vikram Singh
- Arpit Suri
- Ashmit Singh
- Om Tripathi