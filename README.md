# Route Awareness - Smart Bus Intelligence System

An advanced, real-time route intelligence, weather hazard monitoring, and passenger stop safety platform built with **Next.js**, **Tailwind CSS**, and **FastAPI**.

---

## 🌟 Key Features

- **🚌 Driver Dashboard**: Real-time telematics, route monitoring, live speed/ETA updates, and hazard radar.
- **🌦️ Dynamic Route Weather**: Real-time meteorological forecasting and corridor hazard warnings powered by Open-Meteo and OpenWeather.
- **🛡️ Stop Safety Analysis**: AI & rule-driven safety scoring, risk level assessment, and intelligent alternative stop recommendations.
- **🗺️ Interactive Route Mapping**: Waypoint tracking, multi-point corridor analysis, and dynamic navigation.
- **👥 Passenger Portal**: Real-time bus tracking, upcoming stop alerts, and arrival estimation.
- **🏢 Fleet Admin Management**: Centralized fleet operations, route health diagnostics, and emergency broadcast dispatch.
- **📖 API Documentation & Swagger**: Integrated FastAPI backend with interactive documentation at `/docs`.

---

## 🏗️ Architecture

- **Frontend**: Next.js 14, React 18, Tailwind CSS, Lucide Icons, Recharts.
- **Backend**: Python FastAPI, Uvicorn, Pydantic, HTTPX.
- **External Integrations**:
  - Open-Meteo Geocoding & Weather APIs
  - OpenRouteService & OSRM Routing Engines
  - National Disaster Management / Hazard Feeds

---

## 🚀 Getting Started

### Prerequisites
- **Node.js**: v18 or newer
- **Python**: 3.10 or newer

### 1. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Install dependencies
pip install -r requirements.txt

# Run the FastAPI server
uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```
The backend will be available at `http://127.0.0.1:8000` (Swagger UI at `/docs`).

### 2. Frontend Setup

```bash
# In the root project directory:
npm install

# Start Next.js development server
npm run dev
```
The application will be accessible at `http://localhost:3000`.

---

## ⚙️ Environment Configuration

Copy `.env.example` to `.env` and configure any desired API keys:

```env
APP_MODE=LIVE
PORT=8000
HOST=0.0.0.0
API_PREFIX=/api
NEXT_PUBLIC_API_URL=http://localhost:8000
OPENROUTESERVICE_API_KEY=
OPENWEATHER_API_KEY=your_key_here
```

---

## 📄 License
This project is open source and available under the MIT License.
