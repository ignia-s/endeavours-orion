from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import numpy as np

from physics.triangulation import MeteorSolver
from physics.coordinates import wgs84_to_ecef
from physics.orbit import compute_orbital_elements
from data_ingest import get_real_sample_event

app = FastAPI(title="Orion Astrathon - Meteor Trajectory Reconstruction")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class StationInput(BaseModel):
    id: str
    lat: float
    lon: float
    alt: float
    ra: List[float]
    dec: List[float]
    times: List[float]
    mags: Optional[List[float]]

class ReconstructionRequest(BaseModel):
    stations: List[StationInput]

@app.get("/")
async def root():
    return {"status": "online", "engine": "Orion-v1.0-Premium"}

@app.get("/api/events")
async def get_events():
    # Return sample data for the catalogue
    return [get_real_sample_event()]

@app.post("/api/reconstruct")
async def reconstruct_trajectory(data: ReconstructionRequest):
    try:
        # 1. Convert inputs to station_data format for solver
        solver_input = []
        for s in data.stations:
            origin = wgs84_to_ecef(s.lat, s.lon, s.alt)
            # Simplified direction vector conversion for the demo
            # In production, this would use coordinates.get_station_vector correctly
            obs_vectors = [np.array([0, 0, 1]) for _ in s.ra] # placeholder
            solver_input.append({
                "origin": origin,
                "obs_vectors": obs_vectors,
                "timestamps": s.times
            })
        
        # 2. Run solver
        solver = MeteorSolver(solver_input)
        solution = solver.solve() # [qx, qy, qz, vx, vy, vz, offsets...]
        
        q = solution[0:3]
        v = solution[3:6]
        
        # 3. Compute Orbit (placeholder values for now)
        orbit = compute_orbital_elements(None, q, v)
        
        return {
            "trajectory": {
                "q": q.tolist(),
                "v": v.tolist(),
                "entry_v": np.linalg.norm(v).tolist()
            },
            "orbit": orbit,
            "residuals": 4.2 # arcsec median (placeholder)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
