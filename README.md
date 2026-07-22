# SAFE-SHIELD AI X — Master Industrial Safety Intelligence Platform

> **AI-Powered Industrial Safety Intelligence for Zero-Harm Operations**  
> Developed for **ET AI Hackathon 2026** — Problem Statement 1

---

## 🌟 Executive Overview

**SAFE-SHIELD AI X** is an enterprise-grade AI-powered Industrial Safety Intelligence Platform designed for zero-harm manufacturing and process industries. Moving beyond standard static IoT dashboards, SAFE-SHIELD AI X features a **Multi-Agent AI Architecture** that continuously ingests multi-sensor telemetry, models 2D Digital Twin layouts, predicts equipment failures, assesses worker risks, monitors regulatory compliance (Factories Act, PESO, DGMS, Fire Safety), and autonomously orchestrates emergency response protocols.

Target Industrial Sectors:
- 🏭 Steel Plants & Heavy Metallurgy
- 🧪 Chemical Manufacturing & Processing
- 🎆 Fireworks & Pyrotechnics Manufacturing
- ⛽ Oil & Gas Refineries & Storage Terminals
- ⛏️ Mining Operations
- 🧱 Cement Plants & Building Materials
- 💊 Pharmaceutical Manufacturing Facilities

---

## 🎯 Problem Statement

**Problem Statement 1**: *"AI-Powered Industrial Safety Intelligence for Zero-Harm Operations"*

Modern industrial operations face complex, cascading safety risks where single-threshold sensor alarms are insufficient. Gas leaks occurring alongside active maintenance work or welding permits create exponential explosion risks. Human fatigue, non-compliant PPE, and unexpected equipment degradation compound operational hazards.

**SAFE-SHIELD AI X** solves this by unifying real-time telemetry, 2D Digital Twin spatial awareness, and 5 specialized AI reasoning agents into a centralized **AI Command Center**.

---

## 🏗️ Multi-Agent AI System Architecture

```
                               ┌─────────────────────────┐
                               │  Industrial Sensors &   │
                               │  Worker Location IoT    │
                               └────────────┬────────────┘
                                            │
                                            ▼
                               ┌─────────────────────────┐
                               │  Real-Time Simulator &  │
                               │    WebSocket Engine     │
                               └────────────┬────────────┘
                                            │
         ┌──────────────────────────────────┼──────────────────────────────────┐
         │                                  │                                  │
         ▼                                  ▼                                  ▼
┌─────────────────┐                ┌─────────────────┐                ┌─────────────────┐
│     Agent 1     │                │     Agent 2     │                │     Agent 3     │
│  Compound Risk  │                │ Worker Safety   │                │   Predictive    │
│    Detection    │                │  Intelligence   │                │   Maintenance   │
└────────┬────────┘                └────────┬────────┘                └────────┬────────┘
         │                                  │                                  │
         └──────────────────────────────────┼──────────────────────────────────┘
                                            │
                                            ▼
                               ┌─────────────────────────┐
                               │ Central AI Decision     │
                               │ Engine (Unified Score)  │
                               └────────────┬────────────┘
                                            │
                      ┌─────────────────────┴─────────────────────┐
                      ▼                                           ▼
             ┌─────────────────┐                         ┌─────────────────┐
             │     Agent 4     │                         │     Agent 5     │
             │    Emergency    │                         │   Compliance    │
             │ Orchestration   │                         │  Intelligence   │
             └─────────────────┘                         └─────────────────┘
```

### 🧠 The 5 AI Agents

1. **Agent 1: Compound Risk Detection Agent** (`AGENT-CRD-001`)
   - Evaluates multi-variate telemetry (Gas, Smoke, Flame, Temp, Humidity, Dust) combined with permit status (Hot Work, Confined Space) and worker presence.
   - Evaluates cascading risk rules (e.g., *Gas concentration increasing + Hot Work active + Maintenance active = Critical Explosion Risk*).

2. **Agent 2: Worker Safety Intelligence Agent** (`AGENT-WSI-002`)
   - Monitors RFID/UWB position, restricted zone entries, simulated PPE compliance, fatigue levels, and unsafe behaviors (running, removing safety gear).

3. **Agent 3: Predictive Maintenance Agent** (`AGENT-PMX-003`)
   - Analyzes motor current, vibration FFT patterns, and bearing temperatures to compute **Remaining Useful Life (RUL)** and predict failure modes before breakdown occurs.

4. **Agent 4: Emergency Response Orchestrator** (`AGENT-ERO-004`)
   - Automatically triggers plant sirens, water mist sprinklers, emergency exhaust fans, zone power cutoffs, PA broadcasts, and auto-files incident reports when risk thresholds breach.

5. **Agent 5: Compliance Intelligence Agent** (`AGENT-CIA-005`)
   - Monitors adherence to Indian industrial safety regulations: **Factories Act 1948, PESO, DGMS, Fire Safety Act**, tracks audit deadlines, and highlights missing safety documents.

---

## 🚀 Key Application Pages

| Page | Description |
|------|-------------|
| 🔒 **Login Page** | Enterprise glassmorphism authentication UI with animated background and demo credentials. |
| 📊 **Command Center Dashboard** | Main operational view with live KPIs, Risk Gauge, active alerts, quick actions, weather, and live charts. |
| 🗺️ **Digital Twin Page** | Interactive 2D SVG plant layout showing live animated workers, sensors, equipment, heat maps, and evacuation routes. |
| 🧠 **AI Command Center** | Real-time monitoring of all 5 AI Agents, processing times, confidence levels, recommendations, and health scores. |
| 🚨 **Incident Center** | Filterable incident timeline, root cause analysis (RCA), corrective action plans, and PDF report export. |
| 📋 **Compliance Center** | Indian statutory regulation tracker (Factories Act, PESO, DGMS), compliance %, violations, and inspection schedules. |
| 🔧 **Maintenance Center** | Equipment health degradation tracker, Remaining Useful Life (RUL) predictions, and automated maintenance schedules. |
| 📈 **Analytics Center** | 7 real-time animated charts covering gas, temp, humidity, risk, equipment health, worker safety, and sensor status. |

---

## 🛠️ Technology Stack

### Frontend
- **Framework**: React 18 + Vite
- **Styling**: TailwindCSS v4 + Glassmorphism Custom Tokens
- **Animations**: Framer Motion
- **Charts**: Recharts
- **Icons**: Lucide React
- **Routing**: React Router v6

### Backend
- **Framework**: FastAPI (Python 3.10+)
- **Database**: SQLite (SQLAlchemy ORM — PostgreSQL ready)
- **Real-Time**: WebSockets
- **Simulation**: Industrial Multi-Sensor Simulator with Anomaly Generators

---

## 📁 Repository Structure

```
SAFE-SHIELD-AI-X/
├── backend/
│   ├── main.py                    # FastAPI app entry point & background simulation loop
│   ├── database.py                # SQLAlchemy DB setup (SQLite/PostgreSQL ready)
│   ├── models.py                  # Database ORM models (Workers, Sensors, Equipment, Incidents, etc.)
│   ├── schemas.py                 # Pydantic schemas for request/response validation
│   ├── seed_data.py               # Indian industrial plant sample data generator
│   ├── websocket_manager.py       # WebSocket connection & broadcast manager
│   ├── simulator/
│   │   └── sensor_simulator.py    # 13+ sensor type simulator with sinusoidal drift & anomaly injection
│   ├── agents/
│   │   ├── compound_risk_agent.py          # Agent 1: Compound risk & cascading hazard detection
│   │   ├── worker_safety_agent.py          # Agent 2: Worker position, PPE & fatigue tracking
│   │   ├── predictive_maintenance_agent.py # Agent 3: RUL & equipment failure prediction
│   │   ├── emergency_response_agent.py     # Agent 4: Emergency protocol orchestrator
│   │   ├── compliance_agent.py             # Agent 5: Factories Act, PESO, DGMS monitoring
│   │   ├── decision_engine.py              # Central AI brain aggregating all agents
│   │   └── alert_engine.py                 # Industrial safety alert generator
│   └── routes/
│       ├── auth.py                # JWT authentication endpoints
│       └── api.py                 # Unified REST API routes for all pages
├── frontend/
│   ├── index.html                 # Main HTML template
│   ├── vite.config.js             # Vite configuration with API proxy
│   ├── src/
│   │   ├── main.jsx               # React entry point
│   │   ├── App.jsx                # Router & Provider layout
│   │   ├── index.css              # Glassmorphism design system & CSS variables
│   │   ├── context/
│   │   │   ├── AuthContext.jsx    # Auth state manager
│   │   │   └── DataContext.jsx    # Real-time WebSocket subscriber
│   │   ├── services/
│   │   │   └── api.js             # Axios API client
│   │   ├── components/
│   │   │   ├── Layout/            # Sidebar, TopNav, AppLayout
│   │   │   └── common/            # KPICard, RiskGauge
│   │   └── pages/                 # Login, Dashboard, DigitalTwin, AICommandCenter, etc.
└── README.md
```

---

## ⚡ Quick Start Guide

### Prerequisites
- Python 3.10+
- Node.js 18+ & npm

### 1. Backend Setup & Startup
```bash
cd backend
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
python main.py
# Server starts on http://localhost:8000
```

### 2. Frontend Setup & Startup
```bash
cd frontend
npm install
npm run dev
# App opens on http://localhost:5173
```

### 3. Demo Credentials
- **Email**: `admin@safeshield.ai`
- **Password**: `SafeShield2026`

---

## 🔮 Future Roadmap

- 🛰️ **3D WebGL Digital Twin**: Migration from 2D SVG to Three.js / WebGL 3D industrial building models.
- 📹 **Computer Vision Integration**: Direct RTSP stream inference using YOLOv8 for real-time visual PPE and flame detection.
- 🐘 **PostgreSQL & TimescaleDB Migration**: Production-grade time-series telemetry persistence.
- 📡 **MQTT / OPC-UA IoT Ingestion**: Direct driver integration for industrial SCADA and PLC devices (Siemens S7, Modbus, Allen-Bradley).

---

## 📜 License

Developed for **ET AI Hackathon 2026**. Proprietary functional prototype.
