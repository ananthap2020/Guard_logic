import json
import os
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from replanner import (
    company_delay,
    panel_unavailable,
    student_withdrawal,
    room_unavailable,
    save_result,
)

class ReplanRequest(BaseModel):
    disruption_type: str
    company_name: str | None = None
    delay_hours: int | None = None
    panel_id: str | None = None
    student_name: str | None = None
    room_id: str | None = None

# ============================================================
# APP
# ============================================================


app = FastAPI(
    title="Placely Placement Scheduler",
    version="1.0.0"
)


# ============================================================
# CORS
# ============================================================

CORS_ORIGINS = os.getenv(
    "CORS_ORIGINS",
    "http://localhost:5173"
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        origin.strip()
        for origin in CORS_ORIGINS
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================
# FILES
# ============================================================

BASE_DIR = Path(__file__).parent

DATA_DIR = BASE_DIR / "data"

DATA_FILE = (
    DATA_DIR / "placement_data.json"
)

SCHEDULE_FILE = (
    DATA_DIR / "schedule_v2.json"
)

REPLAN_FILE = (
    DATA_DIR / "replanned_schedule.json"
)


# ============================================================
# HELPERS
# ============================================================

def load_json(file_path):

    with open(file_path, "r") as file:
        return json.load(file)


def update_active_schedule(schedule_data):
    """
    Update the active schedule file with new schedule data.
    This is called after a successful replan to make the replanned schedule
    the active schedule returned by /api/schedule.
    """
    with open(SCHEDULE_FILE, "w") as file:
        json.dump(schedule_data, file, indent=2)


# ============================================================
# ROOT
# ============================================================

@app.get("/")
def root():

    return {
        "message": "Placely API is running",
        "status": "healthy"
    }


# ============================================================
# HEALTH
# ============================================================

@app.get("/api/health")
def health():

    return {
        "status": "healthy",
        "service": "Placely Placement Scheduler"
    }


# ============================================================
# STATS
# ============================================================

@app.get("/api/stats")
def get_stats():

    data = load_json(
        DATA_FILE
    )

    schedule_data = load_json(
        SCHEDULE_FILE
    )

    scheduled = len(
        schedule_data["schedule"]
    )

    unscheduled = len(
        schedule_data["unscheduled"]
    )

    total = (
        scheduled
        + unscheduled
    )

    success_rate = (
        scheduled / total * 100
        if total
        else 0
    )

    return {

        "companies":
            len(data["companies"]),

        "students":
            len(data["students"]),

        "rooms":
            len(data["rooms"]),

        "scheduled":
            scheduled,

        "unscheduled":
            unscheduled,

        "total_requests":
            total,

        "success_rate":
            round(
                success_rate,
                2
            )
    }


# ============================================================
# COMPANIES
# ============================================================

@app.get("/api/companies")
def get_companies():

    data = load_json(
        DATA_FILE
    )

    return {
        "companies":
            data["companies"]
    }


# ============================================================
# STUDENTS
# ============================================================

@app.get("/api/students")
def get_students():

    data = load_json(
        DATA_FILE
    )

    return {
        "students":
            data["students"]
    }


# ============================================================
# ROOMS
# ============================================================

@app.get("/api/rooms")
def get_rooms():

    data = load_json(
        DATA_FILE
    )

    return {
        "rooms":
            data["rooms"]
    }


# ============================================================
# SCHEDULE
# ============================================================

@app.get("/api/schedule")
def get_schedule():

    data = load_json(
        SCHEDULE_FILE
    )

    return {
        "schedule":
            data["schedule"],

        "unscheduled":
            data["unscheduled"]
    }


# ============================================================
# RECENT SCHEDULE
# ============================================================

@app.get("/api/schedule/recent")
def get_recent_schedule():

    data = load_json(
        SCHEDULE_FILE
    )

    return {
        "schedule":
            data["schedule"][:20]
    }


# ============================================================
# REPLAN RESULT
# ============================================================

@app.get("/api/replan/result")
def get_replan_result():

    if not REPLAN_FILE.exists():

        return {
            "schedule": [],
            "changes": [],
            "summary": {}
        }

    return load_json(
        REPLAN_FILE
    )
    
@app.post("/api/replan")
def replan(request: ReplanRequest):

    try:

        if request.disruption_type == "company_delay":

            if not request.company_name:
                raise HTTPException(
                    status_code=400,
                    detail="Company name is required"
                )

            if request.delay_hours is None:
                raise HTTPException(
                    status_code=400,
                    detail="Delay hours are required"
                )

            result = company_delay(
                request.company_name,
                request.delay_hours
            )

        elif request.disruption_type == "panel_unavailable":

            if not request.panel_id:
                raise HTTPException(
                    status_code=400,
                    detail="Panel ID is required"
                )

            result = panel_unavailable(
                request.panel_id
            )

        elif request.disruption_type == "student_withdrawal":

            if not request.student_name:
                raise HTTPException(
                    status_code=400,
                    detail="Student name is required"
                )

            result = student_withdrawal(
                request.student_name
            )

        elif request.disruption_type == "room_unavailable":

            if not request.room_id:
                raise HTTPException(
                    status_code=400,
                    detail="Room ID is required"
                )

            result = room_unavailable(
                request.room_id
            )

        else:

            raise HTTPException(
                status_code=400,
                detail="Unknown disruption type"
            )

        save_result(result)

        # Update the active schedule with the replanned schedule
        # This ensures /api/schedule returns the new replanned schedule
        if "schedule" in result:
            update_active_schedule(result)

        return {
            "success": True,
            "result": result
        }

    except HTTPException:
        raise

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )