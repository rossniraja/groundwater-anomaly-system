from fastapi import APIRouter, HTTPException
from app.services.ml_service import get_stations_data

router = APIRouter()


@router.get("/stations")
def get_stations():
    df = get_stations_data()
    df = df.astype(object).where(df.notna(), None)
    return df.to_dict(orient="records")


@router.get("/stations/{station_code}")
def get_station(station_code: str):
    df = get_stations_data()
    row = df[df["station_code"].astype(str) == station_code]
    if row.empty:
        raise HTTPException(status_code=404, detail="Station not found")
    row = row.astype(object).where(row.notna(), None)
    return row.iloc[0].to_dict()
