from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from schema import TripRequest, TripResponse
from agent import run_travel_agent

app = FastAPI(title="AI Travel Agent")

app.add_middleware(
  CORSMiddleware,
  allow_origins=["*"],
  allow_credentials=True,
  allow_methods=["*"],
  allow_headers=["*"],
)

@app.post("/plan-trip", response_model=TripResponse)
def plan_trip(trip: TripRequest):
  result = run_travel_agent(trip)
  return result