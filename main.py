from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict
from datetime import datetime, timedelta
import random

app = FastAPI(title="Airline ETL Monitor API")

# --- Mock Data Layer ---
pipelines_status = {
    'Passenger_Sync': {'status': 'SUCCESS', 'last_run_time': datetime.now() - timedelta(hours=1)},
    'Booking_ETL': {'status': 'RUNNING', 'last_run_time': datetime.now() - timedelta(minutes=30)},
    'Flight_Schedule_Update': {'status': 'FAILED', 'last_run_time': datetime.now() - timedelta(hours=2)},
}

failure_alerts = [
    {'pipeline_name': 'Passenger_Sync', 'error_message': 'Data inconsistency detected', 'remediation_step': 'Re-run the pipeline'},
    {'pipeline_name': 'Flight_Schedule_Update', 'error_message': 'API connection timeout', 'remediation_step': 'Check API credentials'},
]

sla_metrics = {
    'data_freshness_index': 0.8,
    'avg_latency_seconds': 10,
    'throughput_records_per_sec': 100,
}

# --- Pydantic Models ---
class PipelineStatusModel(BaseModel):
    status: str
    last_run_time: datetime

class FailureAlertModel(BaseModel):
    pipeline_name: str
    error_message: str
    remediation_step: str

class SLAMetricsModel(BaseModel):
    data_freshness_index: float
    avg_latency_seconds: float
    throughput_records_per_sec: int

# --- API Endpoints ---
@app.get("/")
async def root():
    return {"message": "Welcome to the Airline ETL Monitoring API", "docs": "/docs"}

@app.get("/status", response_model=Dict[str, PipelineStatusModel])
async def get_status():
    """Endpoint for Pipeline Status (Lab Step 3.1)"""
    return pipelines_status

@app.get("/alerts", response_model=List[FailureAlertModel])
async def get_alerts():
    """Endpoint for Failure Alerts (Lab Step 3.2)"""
    return failure_alerts

@app.get("/metrics", response_model=SLAMetricsModel)
async def get_metrics():
    """Endpoint for SLA Metrics (Lab Step 3.3)"""
    return sla_metrics
