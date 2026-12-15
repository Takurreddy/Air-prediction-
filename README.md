<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0D1117,50:0EA5A4,100:22C55E&height=200&section=header&text=AirAware%20India&fontSize=46&fontColor=ffffff&animation=fadeIn&fontAlignY=36&desc=Air-Quality%20Monitoring%20%C2%B7%20AQI%20Forecasting%20%C2%B7%20Cleaner-Route%20Planning&descAlignY=58&descSize=16" width="100%" alt="AirAware India banner" />

<p>
  <b>Know the air you breathe — and choose the cleaner way to travel.</b>
</p>

<p>
  <a href="https://air-prediction.vercel.app/"><b>🌐 Live Demo</b></a>
  ·
  <a href="#-getting-started"><b>🚀 Getting Started</b></a>
  ·
  <a href="#-features"><b>✨ Features</b></a>
  ·
  <a href="#-architecture"><b>🏗️ Architecture</b></a>
  ·
  <a href="#-roadmap"><b>🗺️ Roadmap</b></a>
</p>

<img src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB" alt="React" />
<img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" />
<img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
<img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL" />
<img src="https://img.shields.io/badge/InfluxDB-22ADF6?style=flat-square&logo=influxdb&logoColor=white" alt="InfluxDB" />
<img src="https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white" alt="Redis" />
<img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker" />
<img src="https://img.shields.io/badge/Vercel-000000?style=flat-square&logo=vercel&logoColor=white" alt="Vercel" />

</div>

---

## 📑 Table of Contents

- [About the Project](#-about-the-project)
- [Features](#-features)
- [Architecture](#-architecture)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Configuration](#-configuration)
- [Testing](#-testing)
- [Spec-Driven Development](#-spec-driven-development)
- [Roadmap](#-roadmap)
- [Contributing](#-contributing)
- [Acknowledgements](#-acknowledgements)

---

## 🌫️ About the Project

**AirAware India** is an air-quality monitoring and route-planning platform that helps people understand local pollution levels and make more informed travel decisions. It brings AQI information, pollutant details, route comparisons, health guidance, and configurable pollution alerts into one interface — and explores time-series forecasting of air-quality trends with an LSTM-based model.

A core design principle is **data honesty**: measured readings, stale readings, and modelled forecasts are always labelled as what they are, so users never mistake a prediction for a measurement.

**Live demo:** https://air-prediction.vercel.app/

---

## ✨ Features

- **📊 AQI dashboard** — Air-quality readings and pollutant details, including PM2.5, PM10, CO, NO₂, SO₂, and O₃.
- **🩺 CPCB health advisory** — Plain-language health guidance for each CPCB AQI band (Good → Severe) shown beside every reading. No advisory is shown when no reading exists — the UI never invents guidance.
- **🕒 Data freshness & source labelling** — Every reading carries its measurement time and source; readings older than **one hour** are clearly marked **stale**.
- **🔮 Forecast honesty** — LSTM forecast values are explicitly labelled **modelled, not measured**, in both the API (`is_forecast`) and the UI.
- **📍 Location-aware results** — Use your current location to find nearby air-quality information.
- **🛣️ Air-quality-aware route planning** — Compare a conventional route with a lower-pollution alternative where supported by available data.
- **🧭 Route exposure estimates** — Explore estimated pollution exposure at points along a journey.
- **🔔 Pollution alerts** — Configure AQI thresholds and receive notifications through the supported notification setup.
- **👤 User accounts** — Authentication and saved user preferences.
- **📈 AQI forecasting** — An LSTM-based time-series forecasting component for exploring future air-quality trends.

---

## 🏗️ Architecture

```mermaid
flowchart TD
    subgraph Sources["🌐 External data sources"]
        A["Air-quality providers<br/>(OpenAQ · WAQI · CPCB)"]
        B["Weather<br/>(OpenWeather)"]
        C["Maps & routing<br/>(Leaflet · CartoDB · OSRM)"]
    end

    subgraph Backend["⚙️ FastAPI backend — route-air-quality-backend/"]
        D["Data processing pipeline"]
        E["LSTM forecasting<br/>(ml/)"]
        F["Advisory & freshness service<br/>CPCB bands · stale labelling"]
        G["Route service<br/>exposure estimates"]
        H["Alert service"]
        I["Background worker & scheduler"]
    end

    subgraph Data["🗄️ Data layer"]
        J[("PostgreSQL<br/>Supabase")]
        K[("InfluxDB<br/>time-series")]
        L[("Redis<br/>cache")]
        M[("MinIO<br/>ML artefacts")]
    end

    subgraph Frontend["🖥️ React frontend — AQI-Project/frontend/"]
        N["Dashboard & health advisory"]
        O["Forecast panel<br/>(labelled modelled)"]
        P["Route planner"]
        Q["Alerts & account"]
    end

    A --> D
    B --> D
    D --> K
    D --> J
    K --> E
    E --> F
    D --> F
    C --> G
    F --> N
    E --> O
    G --> P
    H --> Q
    I --> H
    L --- D
    M --- E
```

**How it works**

1. **Collect** data from configured air-quality and environmental providers.
2. **Process** readings into a consistent format; store history in InfluxDB/PostgreSQL.
3. **Forecast** trends with the LSTM component where historical sequences are available.
4. **Advise honestly** — attach CPCB health guidance, measurement time, source, and stale/forecast labelling to every value.
5. **Serve** results through the FastAPI backend to the React interface.
6. **Alert** users when configured AQI thresholds are exceeded and notifications are enabled.

---

## 🛠️ Tech Stack

| Layer | Technologies |
|---|---|
| **Frontend** | React (Create React App), React Router, React-Leaflet, i18next, CSS |
| **Backend & APIs** | Python, FastAPI |
| **Machine learning** | LSTM time-series forecasting |
| **Databases** | PostgreSQL (Supabase), InfluxDB (time-series), Redis (cache), MinIO (ML artefacts) |
| **Maps & routing** | Leaflet, CartoDB, OSRM |
| **Auth & notifications** | Clerk, Supabase, SMTP / Twilio (as configured) |
| **Deployment** | Docker, Docker Compose, Vercel (frontend) |

---

## 📁 Project Structure

```text
Air-prediction-/
├── AQI-Project/
│   └── frontend/                  # React app (Create React App)
│       ├── public/
│       ├── src/
│       │   ├── components/        # Dashboard, ForecastPanel, RoutePlanner, Alerts, …
│       │   ├── config/
│       │   ├── context/
│       │   ├── hooks/
│       │   └── services/
│       ├── package.json
│       └── vercel.json
├── route-air-quality-backend/     # FastAPI backend
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── database/
│   │   ├── models/
│   │   ├── routers/               # readings, predictions, …
│   │   ├── schemas/
│   │   ├── services/              # advisory_service, route_service, alert_service, …
│   │   └── workers/
│   ├── ml/                        # LSTM model code
│   ├── migrations/                # Alembic migrations
│   ├── tests/                     # unit, contract & integration tests
│   ├── docker-compose.yml
│   ├── Dockerfile
│   ├── .env.example
│   └── requirements.txt
├── specs/
│   └── 001-aqi-health-advisory/   # Spec Kit: spec.md · plan.md · tasks.md
├── vercel.json                    # Vercel build config (points at the frontend)
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Git
- Node.js and npm
- Python and pip
- Docker with Docker Compose
- Credentials for the external services you enable (see [Configuration](#-configuration))

### 1. Clone the repository

```bash
git clone https://github.com/Takurreddy/Air-prediction-.git
cd Air-prediction-
```

### 2. Configure the backend

```bash
cd route-air-quality-backend
cp .env.example .env
```

Edit `.env` and fill in the database, authentication, notification, and data-provider credentials for the features you want to run. Keep secrets out of source control — never commit `.env`.

### 3. Start the backend services

```bash
docker compose up --build
```

This starts the backend API plus its supporting services (InfluxDB, Redis, MinIO, background worker and scheduler). The API is published on host port **8080** (container port 8000) per `docker-compose.yml`.

If database migrations are required for your setup, apply the Alembic migrations in `migrations/` before using database-backed features.

### 4. Start the frontend

In a separate terminal:

```bash
cd AQI-Project/frontend
npm install
npm start
```

Configure the frontend API base URL (see below) to point at your running backend. To produce a production build:

```bash
npm run build
```

> The deployed frontend on Vercel is built from `AQI-Project/frontend` — see the root `vercel.json`.

---

## ⚙️ Configuration

Configure only the services required by the features you want to run. Availability and coverage of live readings depend on the configured data sources.

### Backend (`route-air-quality-backend/.env`)

Copy `.env.example` to `.env`. It documents variables for:

- **PostgreSQL** — `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB`, `POSTGRES_HOST`, `POSTGRES_PORT`
- **InfluxDB** — `INFLUX_URL`, `INFLUX_TOKEN`, `INFLUX_ORG`, `INFLUX_BUCKET`, `INFLUX_ADMIN_PASSWORD`
- **Redis** — `REDIS_HOST`, `REDIS_PORT`, `REDIS_TTL_SECONDS`
- **MinIO** — `MINIO_ENDPOINT`, `MINIO_ROOT_USER`, `MINIO_ROOT_PASSWORD`, `MINIO_BUCKET_ML`
- **Auth** — `JWT_SECRET_KEY`, `JWT_ALGORITHM`, `ACCESS_TOKEN_EXPIRE_MINUTES`, `CLERK_ENABLED`, `CLERK_JWKS_URL`, `CLERK_AUDIENCE`
- **Email / frontend** — `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, `FRONTEND_URL`
- **Data providers** — `OPENAQ_API_KEY`, `WAQI_API_KEY`, `OPENWEATHER_API_KEY`, `CPCB_API_KEY`, `GOOGLE_MAPS_API_KEY`, `OSRM_BASE_URL`
- **ML & routing** — `ML_MODEL_PATH`, `ML_SCALER_PATH`, `LSTM_LOOKBACK_HOURS`, `ROUTE_STATION_RADIUS_KM`, `ROUTE_MAX_ALTERNATIVES`

### Frontend (`AQI-Project/frontend/.env`)

The frontend reads `REACT_APP_*` variables, including:

- `REACT_APP_API_BASE_URL` / `REACT_APP_API_URL` — backend API address
- `REACT_APP_SUPABASE_URL`, `REACT_APP_SUPABASE_PUBLISHABLE_KEY`
- `REACT_APP_CLERK_PUBLISHABLE_KEY`, `REACT_APP_CLERK_JWT_TEMPLATE`
- `REACT_APP_OPENWEATHER_API_KEY`, `REACT_APP_DEFAULT_CITY`

> ⚠️ Never commit API keys, passwords, database connection strings, or private environment files. Use environment variables and keep `.env` files out of version control.

---

## 🧪 Testing

Backend tests live in `route-air-quality-backend/tests/` (unit, contract, and integration), including coverage for the advisory/freshness service:

```bash
cd route-air-quality-backend
python -m pytest tests/test_advisory_service.py tests/contract/test_advisory_contract.py
```

Frontend tests run with the Create React App test runner:

```bash
cd AQI-Project/frontend
npm test
```

---

## 📐 Spec-Driven Development

This project uses [GitHub Spec Kit](https://github.com/github/spec-kit) for spec-first development: specification → plan → tasks → implementation. The AQI health advisory feature was built this way — see [`specs/001-aqi-health-advisory/`](specs/001-aqi-health-advisory/) for its `spec.md`, `plan.md`, and `tasks.md`, and `.specify/memory/constitution.md` for the project principles (data honesty, secrets out of git, backend contract tests, small reviewable changes).

---

## 🗺️ Roadmap

- [ ] Expand historical AQI coverage and forecasting evaluation
- [ ] Improve route scoring with more granular pollution and travel data
- [ ] Add model evaluation metrics and reproducible experiments
- [ ] Improve monitoring, error handling, and test coverage

---

## 🤝 Contributing

Contributions and suggestions are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m "Add amazing feature"`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a pull request with a clear description of the change

Please open an issue first to discuss bugs or larger features. For health-advisory wording changes, reference the CPCB National AQI guidance.

---

## 🙏 Acknowledgements

- [CPCB National AQI](https://cpcb.nic.in/) — AQI bands and health guidance
- [OpenAQ](https://openaq.org/) · [WAQI](https://aqicn.org/) · [OpenWeather](https://openweathermap.org/) — air-quality and weather data
- [Leaflet](https://leafletjs.com/) · [OSRM](http://project-osrm.org/) — maps and routing
- [FastAPI](https://fastapi.tiangolo.com/) · [React](https://react.dev/) · [Supabase](https://supabase.com/) · [Vercel](https://vercel.com/)

---

<div align="center">

**Stay informed. Make cleaner travel choices.** 🌿

<a href="https://github.com/Takurreddy">Built by Mukku Takur Reddy</a>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:22C55E,50:0EA5A4,100:0D1117&height=100&section=footer" width="100%" alt="Footer banner" />

</div>
