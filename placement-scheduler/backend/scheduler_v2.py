import json
from pathlib import Path
from collections import defaultdict


# ============================================================
# FILES
# ============================================================

BASE_DIR = Path(__file__).parent

DATA_FILE = BASE_DIR / "data" / "placement_data.json"

OUTPUT_FILE = BASE_DIR / "data" / "schedule_v2.json"


# ============================================================
# LOAD DATA
# ============================================================

def load_data():

    with open(DATA_FILE, "r") as file:
        return json.load(file)


# ============================================================
# TIME HELPERS
# ============================================================

def time_to_minutes(time_value):

    hours, minutes = map(
        int,
        time_value.split(":")
    )

    return hours * 60 + minutes


def minutes_to_time(total_minutes):

    hours = total_minutes // 60
    minutes = total_minutes % 60

    return f"{hours:02d}:{minutes:02d}"


def overlaps(
    start1,
    end1,
    start2,
    end2
):

    return (
        start1 < end2
        and end1 > start2
    )


# ============================================================
# BUILD CONTINUOUS TIME SLOTS
# ============================================================

def build_time_slots():

    slots = []

    # Assignment has 4 placement days.
    #
    # We use the same 09:00–17:00 working window
    # as the generated dataset.
    #
    # But instead of only allowing 30-minute starts,
    # we allow a new interview every 10 minutes.

    dates = [
        "2026-08-25",
        "2026-08-26",
        "2026-08-27",
        "2026-08-28"
    ]

    for date in dates:

        current = 9 * 60
        end_of_day = 17 * 60

        while current < end_of_day:

            slots.append({
                "date": date,
                "start": current
            })

            current += 10

    return slots


# ============================================================
# RESOURCE CHECK
# ============================================================

def resource_available(
    bookings,
    resource_id,
    date,
    start,
    end
):

    key = (
        resource_id,
        date
    )

    for booking in bookings.get(
        key,
        []
    ):

        if overlaps(
            start,
            end,
            booking["start"],
            booking["end"]
        ):

            return False

    return True


# ============================================================
# MAIN SCHEDULER
# ============================================================

def generate_schedule():

    data = load_data()

    companies = data["companies"]

    students = data["students"]

    rooms = data["rooms"]

    schedule = []

    unscheduled = []

    # --------------------------------------------------------
    # Company lookup
    # --------------------------------------------------------

    companies_by_id = {
        company["id"]: company
        for company in companies
    }

    # --------------------------------------------------------
    # Create interview requests
    # --------------------------------------------------------

    requests = []

    for student in students:

        shortlist_count = len(
            student[
                "shortlisted_companies"
            ]
        )

        for company_id in student[
            "shortlisted_companies"
        ]:

            company = companies_by_id[
                company_id
            ]

            requests.append({

                "student": student,

                "company": company,

                "shortlist_count":
                    shortlist_count
            })

    # --------------------------------------------------------
    # Priority
    # --------------------------------------------------------

    priority_score = {
        "P1": 1,
        "P2": 2,
        "P3": 3
    }

    # --------------------------------------------------------
    # Sort by constraint
    #
    # Students with fewer alternatives are more
    # difficult to schedule, so we schedule them first.
    # --------------------------------------------------------

    requests.sort(
        key=lambda request: (
            priority_score[
                request["company"]["priority"]
            ],

            request["shortlist_count"],

            request["company"][
                "interview_duration"
            ]
        )
    )

    # --------------------------------------------------------
    # Booking trackers
    # --------------------------------------------------------

    student_bookings = defaultdict(list)

    room_bookings = defaultdict(list)

    panel_bookings = defaultdict(list)

    # --------------------------------------------------------
    # Generate continuous slots
    # --------------------------------------------------------

    time_slots = build_time_slots()

    # --------------------------------------------------------
    # Schedule
    # --------------------------------------------------------

    for request in requests:

        student = request["student"]

        company = request["company"]

        student_id = student["id"]

        company_id = company["id"]

        duration = company[
            "interview_duration"
        ]

        # ----------------------------------------------------
        # Panels
        # ----------------------------------------------------

        panels = [
            f"{company_id}-P{number:02d}"
            for number in range(
                1,
                company["panel_count"] + 1
            )
        ]

        scheduled = False

        failure_reasons = set()

        # ----------------------------------------------------
        # Candidate slots
        # ----------------------------------------------------

        for slot in time_slots:

            date = slot["date"]

            start = slot["start"]

            end = start + duration

            # ------------------------------------------------
            # Don't allow an interview to run past 17:00
            # ------------------------------------------------

            if end > 17 * 60:

                continue

            # ------------------------------------------------
            # Student
            # ------------------------------------------------

            if not resource_available(
                student_bookings,
                student_id,
                date,
                start,
                end
            ):

                failure_reasons.add(
                    "Student unavailable"
                )

                continue

            # ------------------------------------------------
            # Panels
            # ------------------------------------------------

            available_panels = []

            for panel_id in panels:

                if resource_available(
                    panel_bookings,
                    panel_id,
                    date,
                    start,
                    end
                ):

                    available_panels.append(
                        panel_id
                    )

            if not available_panels:

                failure_reasons.add(
                    "No panel available"
                )

                continue

            # ------------------------------------------------
            # Rooms
            # ------------------------------------------------

            available_rooms = []

            for room in rooms:

                if resource_available(
                    room_bookings,
                    room["id"],
                    date,
                    start,
                    end
                ):

                    available_rooms.append(
                        room
                    )

            if not available_rooms:

                failure_reasons.add(
                    "No room available"
                )

                continue

            # ------------------------------------------------
            # Choose least-used room
            # ------------------------------------------------

            selected_room = min(
                available_rooms,
                key=lambda room:
                len(
                    room_bookings[
                        (
                            room["id"],
                            date
                        )
                    ]
                )
            )

            # ------------------------------------------------
            # Choose least-used panel
            # ------------------------------------------------

            selected_panel = min(
                available_panels,
                key=lambda panel:
                len(
                    panel_bookings[
                        (
                            panel,
                            date
                        )
                    ]
                )
            )

            # ------------------------------------------------
            # Create interview
            # ------------------------------------------------

            interview = {

                "id":
                    f"I{len(schedule) + 1:04d}",

                "company_id":
                    company_id,

                "company_name":
                    company["name"],

                "student_id":
                    student_id,

                "student_name":
                    student["name"],

                "room_id":
                    selected_room["id"],

                "room_name":
                    selected_room["name"],

                "panel_id":
                    selected_panel,

                "date":
                    date,

                "start":
                    minutes_to_time(start),

                "end":
                    minutes_to_time(end),

                "duration":
                    duration,

                "priority":
                    company["priority"],

                "status":
                    "scheduled"
            }

            schedule.append(
                interview
            )

            # ------------------------------------------------
            # Register student
            # ------------------------------------------------

            student_bookings[
                (
                    student_id,
                    date
                )
            ].append({

                "start": start,

                "end": end
            })

            # ------------------------------------------------
            # Register room
            # ------------------------------------------------

            room_bookings[
                (
                    selected_room["id"],
                    date
                )
            ].append({

                "start": start,

                "end": end
            })

            # ------------------------------------------------
            # Register panel
            # ------------------------------------------------

            panel_bookings[
                (
                    selected_panel,
                    date
                )
            ].append({

                "start": start,

                "end": end
            })

            scheduled = True

            break

        # ----------------------------------------------------
        # Unscheduled
        # ----------------------------------------------------

        if not scheduled:

            if not failure_reasons:

                failure_reasons.add(
                    "No compatible slot available"
                )

            unscheduled.append({

                "company_id":
                    company_id,

                "company_name":
                    company["name"],

                "student_id":
                    student_id,

                "student_name":
                    student["name"],

                "reason":
                    ", ".join(
                        sorted(
                            failure_reasons
                        )
                    )
            })

    return {

        "schedule":
            schedule,

        "unscheduled":
            unscheduled
    }


# ============================================================
# SAVE + REPORT
# ============================================================

if __name__ == "__main__":

    result = generate_schedule()

    with open(
        OUTPUT_FILE,
        "w"
    ) as file:

        json.dump(
            result,
            file,
            indent=2
        )

    scheduled = len(
        result["schedule"]
    )

    unscheduled = len(
        result["unscheduled"]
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

    print()

    print("=" * 55)
    print("PLACELY SCHEDULER V2")
    print("=" * 55)

    print()

    print(
        f"Total requests         : {total}"
    )

    print(
        f"Scheduled interviews   : {scheduled}"
    )

    print(
        f"Unscheduled interviews : {unscheduled}"
    )

    print(
        f"Scheduling success     : "
        f"{success_rate:.2f}%"
    )

    print()

    print("FIRST 10 INTERVIEWS")
    print("-" * 55)

    for interview in result[
        "schedule"
    ][:10]:

        print(
            f"{interview['date']} "
            f"{interview['start']}-"
            f"{interview['end']} | "
            f"{interview['company_name']} | "
            f"{interview['student_name']} | "
            f"{interview['room_name']} | "
            f"{interview['panel_id']}"
        )

    print()

    print(
        "Schedule saved to:"
    )

    print(
        OUTPUT_FILE
    )

    print()