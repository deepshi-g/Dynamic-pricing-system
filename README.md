# 🚕 Dynamic Pricing System for Ride-Hailing Platforms

A machine learning-powered dynamic pricing simulation system inspired by platforms like Uber and Ola.

This project simulates real-world ride demand, driver supply, surge pricing, customer demand elasticity, driver response lag, and business metrics through an end-to-end ML workflow.

---

# 📌 Project Overview

This project was built to understand how ride-hailing companies dynamically adjust prices based on:

* Rider demand
* Driver availability
* Peak hours
* Events and weather
* Zone-based traffic patterns
* Customer sensitivity to surge pricing

The system predicts surge multipliers using a trained ML model and applies them inside a realistic simulation engine.

---

# ⚙️ Features

## ✅ Machine Learning Surge Prediction

* Trained ML model predicts surge multiplier
* API-based inference using FastAPI
* Feature-engineered inputs

## ✅ Realistic Ride Simulation

* Time-based demand generation
* Zone-specific ride behavior
* Weather and event simulation
* Driver supply modeling

## ✅ Demand Smoothing

Reduces unrealistic spikes in requests by introducing temporal smoothing.

## ✅ Driver Lag Simulation

Drivers do not instantly react to surge pricing.
The system simulates gradual supply adjustment over time.

## ✅ Demand Elasticity

Customers reduce ride requests when surge becomes too high.
Different zones have different elasticity levels.

## ✅ A/B Testing Framework

Compared:

* Strategy A → baseline pricing
* Strategy B → elasticity + stronger driver feedback

Metrics evaluated:

* Revenue
* Conversion rate
* Unmet demand
* Driver utilization
* Supply-demand ratio

## ✅ Interactive Streamlit Dashboard

Visualizes:

* Surge over time
* Demand vs supply
* Revenue trends
* Driver utilization
* Business insights

## ✅ Ride Price Estimator

Interactive UI where users can:

* Select pickup/drop locations
* Simulate ride demand conditions
* View predicted surge pricing
* Estimate ride fare

## ✅ MLflow Experiment Tracking

Tracks:

* Model runs
* Metrics
* Experiments

## ✅ Docker Support

Containerized setup for reproducibility and deployment.

---

# 🧠 Tech Stack

## Languages & Libraries

* Python
* Pandas
* NumPy
* Scikit-learn
* FastAPI
* Streamlit
* MLflow
* Docker

---

# 📂 Project Structure

```bash
Dynamic_pricing/
│
├── data/
├── dashboard/
│   ├── design.py
│   └── pages/
│       ├── dashboard_table.py
│       └── price_estimator.py
│
├── experiments/
│   └── ab_test.py
│
├── mlruns/
├── src/
│   ├── api/
│   ├── simulation/
│   ├── training/
│   └── preprocessing/
│
├── Dockerfile
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 🚀 How to Run

## 1️⃣ Clone Repository

```bash
git clone <your_repo_url>
cd Dynamic_pricing
```

---

## 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run FastAPI Server

```bash
uvicorn src.api.app:app --reload
```

API endpoint:

```bash
http://127.0.0.1:8000/predict
```

---

# ▶️ Run Simulation

```bash
python src/simulation/simulation.py
```

---

# ▶️ Run A/B Testing

```bash
python experiments/ab_test.py
```

---

# ▶️ Run Streamlit Dashboard

```bash
streamlit run dashboard/design.py
```

---

# 📊 Example Business Insights

The dashboard automatically generates insights such as:

* Peak surge hours
* Highest revenue periods
* High unmet demand windows
* Driver utilization trends
* Supply-demand imbalance detection

---

# 📈 A/B Testing Results

Example averaged results over multiple simulation runs:

| Metric              | Strategy A | Strategy B |
| ------------------- | ---------- | ---------- |
| Revenue             | Lower      | Higher     |
| Conversion Rate     | Lower      | Higher     |
| Unmet Demand        | Higher     | Lower      |
| Supply-Demand Ratio | Lower      | Better     |
| Utilization         | Stable     | Stable     |

Strategy B demonstrated better marketplace balancing through demand elasticity and stronger driver response mechanisms.

---

# 🔥 Future Improvements

Potential future enhancements:

* Real-time traffic integration
* Reinforcement learning pricing agents
* Geo-spatial demand heatmaps
* Multi-city simulation
* Real map APIs for distance calculation
* Cloud deployment

---

# 🎯 Learning Outcomes

This project helped build understanding of:

* Dynamic pricing systems
* Marketplace balancing
* Simulation engineering
* ML model deployment
* Experiment tracking
* A/B testing
* Dashboard development
* Business metrics analysis

---

# 👩‍💻 Author

Built as an end-to-end machine learning systems project focused on ride-hailing marketplace optimization.
