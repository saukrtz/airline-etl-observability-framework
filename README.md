# Airline ETL Monitoring API (AI-Powered)

## Project Overview
This project implements a production-grade monitoring service for an **Airline Reservation System's ETL pipelines**. It leverages **FastAPI** for high-performance API endpoints and **AI (Groq Llama 3.1 8b)** to generate intelligent monitoring logic and SLA metrics.

### Domain: Airline Reservation System
In the aviation industry, data integrity and freshness are non-negotiable. This API ensures that:
- Flight schedules are synced on time.
- Passenger manifests are processed within SLA thresholds.
- Pipeline failures are detected and alerted in real-time.

## Architecture
- **Framework:** FastAPI (Asynchronous Python)
- **AI Engine:** Groq (Llama 3.1 8b) for logic generation.
- **Observability:** Built-in Swagger/OpenAPI documentation.
- **Metadata Layer:** Simulated pipeline metrics (Bronze -> Silver -> Gold progression).

## Features
- **Pipeline Status:** Real-time health check of ETL jobs.
- **Failure Alerts:** AI-generated descriptions and remediation steps for failed jobs.
- **SLA Metrics:** Tracking of data freshness, latency, and throughput against predefined SLAs.

## Project Structure
```text
airline-monitor-api/
├── main.py              # FastAPI Application (AI-Generated)
├── generate_api.py      # Script to generate API via Groq
├── requirements.txt     # Dependencies
├── .env                 # Environment variables (API Keys)
└── .gitignore           # Git exclusions
archive/
└── archive.md           # Detailed iteration log
```

## Setup Instructions
1. **Clone the repository.**
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure Environment:** Create a `.env` file with your `GROQ_API_KEY`.
4. **Run the API:**
   ```bash
   uvicorn main:app --reload
   ```

## Documentation & Logs
Detailed project evolution and technical decisions are documented in [archive.md](../archive/archive.md).
