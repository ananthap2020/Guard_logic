import json
from pathlib import Path
from collections import defaultdict


# ============================================================
# FILES
# ============================================================

BASE_DIR = Path(__file__).parent

DATA_FILE = BASE_DIR / "data" / "placement_data.json"
OUTPUT_FILE = BASE_DIR / "data" / "schedule.json"


# ============================================================
# DATA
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


def minutes_to_time(minutes):
    hours = minutes // 60
    mins = minutes % 60

    return f"{hours:02d}:{mins:02d}"


def overlaps(start1, end1, start2, end2):
    return (
        start1 < end2
        and end1 > start2
    )


# ============================================================
# RESOURCE AVAILABILITY
# ============================================================

def resource_available(
    bookings,
    key,
    date,
    start,
    end
):
    for booking in bookings.get(
        (key, date),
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
# SCHEDULER
# ============================================================

def generate_schedule():

    data = load_data()

    companies = data["companies"]
    students = data["students"]
    rooms = data["rooms"]
    time_slots = data["time_slots"]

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
    # Student lookup
    # --------------------------------------------------------

    students_by_id = {
        student["id"]: student
        for student in students
    }

    # --------------------------------------------------------
    # Create interview requests
    # --------------------------------------------------------

    requests = []

    for student in students:

        for company_id in student[
            "shortlisted_companies"
        ]:

            company = companies_by_id[
                company_id
            ]

            requests.append({
                "student": student,
                "company": company,
                "shortlist_count": len(
                    student[
                        "shortlisted_companies"
                    ]
                )
            })

    # --------------------------------------------------------
    # Priority
    #
    # P1 = most important
    # P2 = medium
    # P3 = lower
    # --------------------------------------------------------

    priority_score = {
        "P1": 1,
        "P2": 2,
        "P3": 3
    }

    # --------------------------------------------------------
    # Smart ordering
    #
    # First:
    #   - Higher priority companies
    #   - Students with fewer alternatives
    #
    # This prevents highly constrained students from
    # being pushed to the end.
    # --------------------------------------------------------

    requests.sort(
        key=lambda request: (
            priority_score[
                request["company"]["priority"]
            ],
            request["shortlist_count"],
            request["company"]["interview_duration"]
        )
    )

    # --------------------------------------------------------
    # Booking trackers
    # --------------------------------------------------------

    student_bookings = defaultdict(list)

    room_bookings = defaultdict(list)

    panel_bookings = defaultdict(list)

    # Track how busy each room is.
    room_usage = defaultdict(int)

    # --------------------------------------------------------
    # Schedule requests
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
        # Create panels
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
        # Search slots
        # ----------------------------------------------------

        for slot in time_slots:

            date = slot["date"]

            start = time_to_minutes(
                slot["start"]
            )

            end = (
                start + duration
            )

            end_time = minutes_to_time(
                end
            )

            # ------------------------------------------------
            # Student check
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
            # Find available panels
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
            # Find available rooms
            #
            # Sort by usage so that interviews are
            # distributed across rooms.
            # ------------------------------------------------

            sorted_rooms = sorted(
                rooms,
                key=lambda room:
                room_usage[
                    room["id"]
                ]
            )

            available_room = None

            for room in sorted_rooms:

                if resource_available(
                    room_bookings,
                    room["id"],
                    date,
                    start,
                    end
                ):

                    available_room = room
                    break

            if available_room is None:

                failure_reasons.add(
                    "No room available"
                )

                continue

            # ------------------------------------------------
            # Choose the least-used panel
            # ------------------------------------------------

            selected_panel = min(
                available_panels,
                key=lambda panel:
                len(
                    panel_bookings[
                        (panel, date)
                    ]
                )
            )

            # ------------------------------------------------
            # Create interview
            # ------------------------------------------------

            interview = {
                "id": (
                    f"I{len(schedule) + 1:04d}"
                ),

                "company_id": company_id,

                "company_name":
                    company["name"],

                "student_id":
                    student_id,

                "student_name":
                    student["name"],

                "room_id":
                    available_room["id"],

                "room_name":
                    available_room["name"],

                "panel_id":
                    selected_panel,

                "date":
                    date,

                "start":
                    slot["start"],

                "end":
                    end_time,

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
            # Register student booking
            # ------------------------------------------------

            student_bookings[
                (student_id, date)
            ].append({
                "start": start,
                "end": end
            })

            # ------------------------------------------------
            # Register room booking
            # ------------------------------------------------

            room_bookings[
                (
                    available_room["id"],
                    date
                )
            ].append({
                "start": start,
                "end": end
            })

            room_usage[
                available_room["id"]
            ] += 1

            # ------------------------------------------------
            # Register panel booking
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
        # Unscheduled request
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
        "schedule": schedule,
        "unscheduled": unscheduled
    }


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    result = generate_schedule()

    # --------------------------------------------------------
    # Save result
    # --------------------------------------------------------

    with open(
        OUTPUT_FILE,
        "w"
    ) as file:

        json.dump(
            result,
            file,
            indent=2
        )

    # --------------------------------------------------------
    # Statistics
    # --------------------------------------------------------

    scheduled_count = len(
        result["schedule"]
    )

    unscheduled_count = len(
        result["unscheduled"]
    )

    total_requests = (
        scheduled_count
        + unscheduled_count
    )

    success_rate = (
        scheduled_count
        / total_requests
        * 100
        if total_requests
        else 0
    )

    # --------------------------------------------------------
    # Output
    # --------------------------------------------------------

    print()

    print("=" * 55)
    print("PLACELY SMART SCHEDULER")
    print("=" * 55)

    print()

    print(
        f"Total requests        : "
        f"{total_requests}"
    )

    print(
        f"Scheduled interviews  : "
        f"{scheduled_count}"
    )

    print(
        f"Unscheduled interviews: "
        f"{unscheduled_count}"
    )

    print(
        f"Scheduling success    : "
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

    print(
        "Sample unscheduled interviews"
    )

    print("-" * 55)

    for item in result[
        "unscheduled"
    ][:5]:

        print(
            f"{item['company_name']} | "
            f"{item['student_name']} | "
            f"{item['reason']}"
        )

    print()