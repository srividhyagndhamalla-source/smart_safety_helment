# ⛑️ Smart Safety Helmet — Accident Detection System

A **Streamlit web application** that simulates a smart helmet system using
smartphone sensors (accelerometer, gyroscope, GPS) to detect accidents in
real-time and alert emergency contacts.

---

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the app
streamlit run main.py
```

The app will open at **http://localhost:8501**

---

## 📁 File Structure

```
smart_helmet/
├── main.py          # Main Streamlit app & all page functions
├── utils.py         # Sensor simulation, detection logic, GPS, alerts
├── database.py      # SQLite database — all CRUD operations
├── requirements.txt # Python dependencies
└── README.md        # This file
```

A `helmet_data.db` SQLite file is created automatically on first run.

---

## 🧩 Pages / Modules

| Page | Description |
|------|-------------|
| 🏠 Home | Project overview, features, how it works |
| 🔐 Login / Register | User authentication with profile management |
| 📊 Dashboard | Stats, sensor history charts, accident logs |
| 💥 Accident Detection | Run sensor simulations, detect accidents |
| 👥 Emergency Contacts | Add/remove contacts for SMS alerts |
| 📍 Live Location | Simulated GPS tracking with map display |
| 📱 SMS Alerts | Send test alerts, view alert history |
| ⭐ Reviews | Submit feedback and ratings |
| 📜 Terms & Conditions | Usage rules and privacy policy |

---

## ⚙️ Detection Thresholds

| Sensor | Threshold | Interpretation |
|--------|-----------|----------------|
| Accelerometer | ≥ 2.5 g | High impact crash |
| Accelerometer | ≤ 0.3 g | Free-fall / fall from bike |
| Gyroscope | ≥ 250 °/s | Rapid rotation / skid |

---

## ⚠️ Disclaimer

This is a **software simulation only** for educational/demonstration purposes.
It does not connect to real sensors or send actual SMS messages.
Always call real emergency services (112) in an actual emergency.
