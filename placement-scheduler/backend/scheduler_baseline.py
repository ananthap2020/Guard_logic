import json
from pathlib import Path
from collections import defaultdict


DATA_FILE = Path(__file__).parent / "data" / "placement_data.json"
OUTPUT_FILE = Path(__file__).parent / "data" / "schedule.json"


def load_data():
    with open(DATA_FILE, "r") as file:
        return json.load(file)


def time_to_minutes(time_value):
    hours, minutes = map(int, time_value.split(":"))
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


def generate_schedule():

    data = load_data()

    companies = data["companies"]
    students = data["students"]
    rooms = data["rooms"]
    time_slots = data["time_slots"]

    schedule = []
    unscheduled = []

    # --------------------------------------------------
    # Fast lookup structures
    # --------------------------------------------------

    students_by_id = {
        student["id"]: student
        for student in students
    }

    rooms_by_id = {
        room["id"]: room
        for room in rooms
    }

    # --------------------------------------------------
    # Track occupied resources
    # --------------------------------------------------

    student_bookings = defaultdict(list)
    room_bookings = defaultdict(list)
    panel_bookings = defaultdict(list)

    # --------------------------------------------------
    # Company priority
    # --------------------------------------------------

    priority_order = {
        "P1": 1,
        "P2": 2,
        "P3": 3
    }

    companies = sorted(
        companies,
        key=lambda company: priority_order[
            company["priority"]
        ]
    )

    # --------------------------------------------------
    # Schedule companies
    # --------------------------------------------------

    for company in companies:

        company_id = company["id"]
        company_name = company["name"]

        panel_count = company["panel_count"]

        duration = company[
            "interview_duration"
        ]

        # Create actual panels for this company
        panels = [
            f"{company_id}-P{number:02d}"
            for number in range(1, panel_count + 1)
        ]

        shortlisted_students = [
            student
            for student in students
            if company_id in student[
                "shortlisted_companies"
            ]
        ]

        for student in shortlisted_students:

            scheduled = False

            failure_reasons = set()

            # --------------------------------------------------
            # Search every time slot
            # --------------------------------------------------

            for slot in time_slots:

                date = slot["date"]

                slot_start = time_to_minutes(
                    slot["start"]
                )

                slot_end = slot_start + duration

                end_time = minutes_to_time(
                    slot_end
                )

                # --------------------------------------------------
                # Check student
                # --------------------------------------------------

                student_key = (
                    student["id"],
                    date
                )

                student_available = True

                for booking in student_bookings[
                    student_key
                ]:

                    if overlaps(
                        slot_start,
                        slot_end,
                        booking["start"],
                        booking["end"]
                    ):
                        student_available = False
                        break

                if not student_available:
                    failure_reasons.add(
                        "Student unavailable"
                    )
                    continue

                # --------------------------------------------------
                # Find available panel
                # --------------------------------------------------

                available_panel = None

                for panel_id in panels:

                    panel_key = (
                        panel_id,
                        date
                    )

                    panel_available = True

                    for booking in panel_bookings[
                        panel_key
                    ]:

                        if overlaps(
                            slot_start,
                            slot_end,
                            booking["start"],
                            booking["end"]
                        ):
                            panel_available = False
                            break

                    if panel_available:

                        available_panel = panel_id
                        break

                if available_panel is None:

                    failure_reasons.add(
                        "No panel available"
                    )

                    continue

                # --------------------------------------------------
                # Find available room
                # --------------------------------------------------

                available_room = None

                for room in rooms:

                    room_key = (
                        room["id"],
                        date
                    )

                    room_available = True

                    for booking in room_bookings[
                        room_key
                    ]:

                        if overlaps(
                            slot_start,
                            slot_end,
                            booking["start"],
                            booking["end"]
                        ):
                            room_available = False
                            break

                    if room_available:

                        available_room = room
                        break

                if available_room is None:

                    failure_reasons.add(
                        "No room available"
                    )

                    continue

                # --------------------------------------------------
                # Schedule interview
                # --------------------------------------------------

                interview = {
                    "id": (
                        f"I{len(schedule) + 1:04d}"
                    ),
                    "company_id": company_id,
                    "company_name": company_name,
                    "student_id": student["id"],
                    "student_name": student["name"],
                    "room_id": available_room["id"],
                    "room_name": available_room["name"],
                    "panel_id": available_panel,
                    "date": date,
                    "start": slot["start"],
                    "end": end_time,
                    "duration": duration,
                    "priority": company["priority"],
                    "status": "scheduled"
                }

                schedule.append(interview)

                # --------------------------------------------------
                # Update resource bookings
                # --------------------------------------------------

                student_bookings[
                    student_key
                ].append({
                    "start": slot_start,
                    "end": slot_end
                })

                room_bookings[
                    (
                        available_room["id"],
                        date
                    )
                ].append({
                    "start": slot_start,
                    "end": slot_end
                })

                panel_bookings[
                    (
                        available_panel,
                        date
                    )
                ].append({
                    "start": slot_start,
                    "end": slot_end
                })

                scheduled = True
                break

            # --------------------------------------------------
            # Could not schedule
            # --------------------------------------------------

            if not scheduled:

                if not failure_reasons:
                    failure_reasons.add(
                        "No compatible slot available"
                    )

                unscheduled.append({
                    "company_id": company_id,
                    "company_name": company_name,
                    "student_id": student["id"],
                    "student_name": student["name"],
                    "reason": ", ".join(
                        sorted(failure_reasons)
                    )
                })

    return {
        "schedule": schedule,
        "unscheduled": unscheduled
    }


# --------------------------------------------------
# MAIN
# --------------------------------------------------

if __name__ == "__main__":

    result = generate_schedule()

    # Save schedule
    with open(
        OUTPUT_FILE,
        "w"
    ) as file:

        json.dump(
            result,
            file,
            indent=2
        )

    print()
    print("=" * 45)
    print("PLACELY PLACEMENT SCHEDULER")
    print("=" * 45)

    print(
        f"Scheduled interviews   : "
        f"{len(result['schedule'])}"
    )

    print(
        f"Unscheduled interviews : "
        f"{len(result['unscheduled'])}"
    )

    print()
    print("First 10 scheduled interviews")
    print("-" * 45)

    for interview in result["schedule"][:10]:

        print(
            f"{interview['date']} "
            f"{interview['start']}-{interview['end']} | "
            f"{interview['company_name']} | "
            f"{interview['student_name']} | "
            f"{interview['room_name']} | "
            f"{interview['panel_id']}"
        )

    print()
    print(
        f"Schedule saved to: "
        f"{OUTPUT_FILE}"
    )

    print()
    print("Sample unscheduled interviews")
    print("-" * 45)

    for item in result["unscheduled"][:5]:

        print(
            f"{item['company_name']} | "
            f"{item['student_name']} | "
            f"{item['reason']}"
        )