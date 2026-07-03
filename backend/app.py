import base64

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from services.ingestion.csv_loader import load_csv

app = FastAPI(title="Data Pilot API", description="API for Data Pilot application", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class UploadRequest(BaseModel):
    filename: str
    data: str

@app.post("/load_data")
async def load_data(payload: UploadRequest):

    """
    Load a CSV file and return the data as JSON.

    Returns:
    dict: A dictionary containing the data from the CSV file.
    """
    # file_path = "data/sample_data.csv"  # Update this path to your CSV file
    # Extract the base64-encoded data from the payload
    base64_data = payload.data
    if not base64_data:
        return {"error": "No data provided."}
    decoded_data = base64.b64decode(base64_data)

    df = load_csv(decoded_data)
    
    if df is not None:
        return df
    else:
        return {"error": "Failed to load CSV file."}