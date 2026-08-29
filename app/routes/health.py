from fastapi import APIRouter
from datetime import datetime, timezone
import time

router = APIRouter()

# Store the time when the API starts
START_TIME = time.time()


@router.get("/api/health")
def health_check():
    current_time = time.time()
    uptime = current_time - START_TIME

    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "uptime_seconds": round(uptime, 2)
    }   