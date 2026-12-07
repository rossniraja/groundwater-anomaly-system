from fastapi import APIRouter
from app.services.ml_service import get_stations_data

router = APIRouter()


@router.get("/overview")
def get_overview():
    df = get_stations_data()
    c = df["risk_level"].value_counts()
    return {
        "totalStations": int(len(df)),
        "safeStations": int(c.get("SAFE", 0)),
        "watchStations": int(c.get("WATCH", 0)),
        "warningStations": int(c.get("WARNING", 0)),
        "criticalStations": int(c.get("CRITICAL", 0)),
    }
