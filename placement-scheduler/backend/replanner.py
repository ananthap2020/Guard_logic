import json
from pathlib import Path
from collections import defaultdict


BASE_DIR = Path(__file__).parent

SCHEDULE_FILE = (
    BASE_DIR
    / "data"
    / "schedule_v2.json"
)

OUTPUT_FILE = (
    BASE_DIR
    / "data"
    / "replanned_schedule.json"
)


# ============================================================
# TIME HELPERS
# ============================================================

def time_to_minutes(value):
    hours, minutes = map(int, value.split(":"))
    return hours * 60 + minutes


def minutes_to_time(value):
    hours = value // 60
    minutes = value % 60
    return f"{hours:02d}:{minutes:02d}"


def overlaps(start1, end1, start2, end2):
    return start1 < end2 and end1 > start2


# ============================================================
# LOAD
# ============================================================

def load_schedule():

    with open(SCHEDULE_FILE, "r") as file:
        return json.load(file)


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

    for booking in bookings.get(
        (resource_id, date),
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
# BUILD BOOKINGS FROM FROZEN INTERVIEWS
# ============================================================

def build_bookings(interviews):

    student_bookings = defaultdict(list)
    room_bookings = defaultdict(list)
    panel_bookings = defaultdict(list)

    for interview in interviews:

        date = interview["date"]

        start = time_to_minutes(
            interview["start"]
        )

        end = time_to_minutes(
            interview["end"]
        )

        student_bookings[
            (interview["student_id"], date)
        ].append({
            "start": start,
            "end": end
        })

        room_bookings[
            (interview["room_id"], date)
        ].append({
            "start": start,
            "end": end
        })

        panel_bookings[
            (interview["panel_id"], date)
        ].append({
            "start": start,
            "end": end
        })

    return (
        student_bookings,
        room_bookings,
        panel_bookings
    )


# ============================================================
# FIND ALTERNATIVE ROOM
# ============================================================

def find_available_room(
    room_bookings,
    date,
    start,
    end,
    preferred_room=None
):

    # First try the original room.
    if preferred_room:

        if resource_available(
            room_bookings,
            preferred_room,
            date,
            start,
            end
        ):

            return preferred_room

    # Otherwise try another room.
    room_ids = sorted({
        room_id
        for room_id, _ in room_bookings.keys()
    })

    for room_id in room_ids:

        if resource_available(
            room_bookings,
            room_id,
            date,
            start,
            end
        ):

            return room_id

    return None


# ============================================================
# REPLAN COMPANY DELAY
# ============================================================

def company_delay(
    company_name,
    delay_hours
):

    data = load_schedule()

    schedule = data["schedule"]

    affected = [
        item
        for item in schedule
        if item["company_name"]
        == company_name
    ]

    if not affected:
        raise ValueError(
            f"No interviews found for {company_name}"
        )

    frozen = [
        item
        for item in schedule
        if item["company_name"]
        != company_name
    ]

    (
        student_bookings,
        room_bookings,
        panel_bookings
    ) = build_bookings(frozen)

    final_schedule = list(frozen)
    changes = []

    for interview in affected:

        old_start = time_to_minutes(
            interview["start"]
        )

        old_end = time_to_minutes(
            interview["end"]
        )

        duration = old_end - old_start

        earliest = (
            old_start
            + delay_hours * 60
        )

        moved = False

        for start in range(
            earliest,
            17 * 60,
            10
        ):

            end = start + duration

            if end > 17 * 60:
                continue

            date = interview["date"]

            if not resource_available(
                student_bookings,
                interview["student_id"],
                date,
                start,
                end
            ):
                continue

            if not resource_available(
                panel_bookings,
                interview["panel_id"],
                date,
                start,
                end
            ):
                continue

            room = find_available_room(
                room_bookings,
                date,
                start,
                end,
                interview["room_id"]
            )

            if room is None:
                continue

            updated = interview.copy()

            updated["start"] = minutes_to_time(start)
            updated["end"] = minutes_to_time(end)
            updated["room_id"] = room
            updated["status"] = "replanned"

            final_schedule.append(updated)

            student_bookings[
                (
                    interview["student_id"],
                    date
                )
            ].append({
                "start": start,
                "end": end
            })

            room_bookings[
                (room, date)
            ].append({
                "start": start,
                "end": end
            })

            panel_bookings[
                (
                    interview["panel_id"],
                    date
                )
            ].append({
                "start": start,
                "end": end
            })

            changes.append({
                "interview_id": interview["id"],
                "student": interview["student_name"],
                "old_start": interview["start"],
                "new_start": updated["start"],
                "old_room": interview["room_id"],
                "new_room": room,
                "status": "moved",
                "reason": (
                    f"{company_name} delayed "
                    f"by {delay_hours} hours"
                )
            })

            moved = True
            break

        if not moved:

            changes.append({
                "interview_id": interview["id"],
                "student": interview["student_name"],
                "old_start": interview["start"],
                "new_start": None,
                "old_room": interview["room_id"],
                "new_room": None,
                "status": "unscheduled",
                "reason": (
                    "No feasible slot after delay"
                )
            })

    return {
        "schedule": final_schedule,
        "changes": changes
    }


# ============================================================
# REPLAN STUDENT WITHDRAWAL
# ============================================================

def student_withdrawal(student_name):

    data = load_schedule()

    schedule = data["schedule"]

    final_schedule = []

    changes = []

    for interview in schedule:

        if interview["student_name"] == student_name:

            changes.append({
                "interview_id": interview["id"],
                "student": student_name,
                "status": "cancelled",
                "reason": "Student withdrew"
            })

        else:

            final_schedule.append(interview)

    return {
        "schedule": final_schedule,
        "changes": changes
    }


# ============================================================
# REPLAN ROOM UNAVAILABLE
# ============================================================

def room_unavailable(room_id):

    data = load_schedule()

    schedule = data["schedule"]

    affected = [
        item
        for item in schedule
        if item["room_id"] == room_id
    ]

    frozen = [
        item
        for item in schedule
        if item["room_id"] != room_id
    ]

    (
        student_bookings,
        room_bookings,
        panel_bookings
    ) = build_bookings(frozen)

    final_schedule = list(frozen)

    changes = []

    # Get all rooms from existing schedule.
    all_rooms = sorted({
        item["room_id"]
        for item in schedule
        if item["room_id"] != room_id
    })

    for interview in affected:

        start = time_to_minutes(
            interview["start"]
        )

        end = time_to_minutes(
            interview["end"]
        )

        date = interview["date"]

        replacement = None

        for new_room in all_rooms:

            if resource_available(
                room_bookings,
                new_room,
                date,
                start,
                end
            ):

                replacement = new_room
                break

        if replacement:

            updated = interview.copy()

            updated["room_id"] = replacement
            updated["status"] = "replanned"

            final_schedule.append(updated)

            room_bookings[
                (replacement, date)
            ].append({
                "start": start,
                "end": end
            })

            changes.append({
                "interview_id": interview["id"],
                "student": interview["student_name"],
                "old_room": room_id,
                "new_room": replacement,
                "status": "moved",
                "reason": (
                    f"Room {room_id} unavailable"
                )
            })

        else:

            changes.append({
                "interview_id": interview["id"],
                "student": interview["student_name"],
                "old_room": room_id,
                "new_room": None,
                "status": "unscheduled",
                "reason": (
                    "No replacement room available"
                )
            })

    return {
        "schedule": final_schedule,
        "changes": changes
    }


# ============================================================
# REPLAN PANEL UNAVAILABLE
# ============================================================

def panel_unavailable(panel_id):

    data = load_schedule()

    schedule = data["schedule"]

    affected = [
        item
        for item in schedule
        if item["panel_id"] == panel_id
    ]

    frozen = [
        item
        for item in schedule
        if item["panel_id"] != panel_id
    ]

    (
        student_bookings,
        room_bookings,
        panel_bookings
    ) = build_bookings(frozen)

    final_schedule = list(frozen)

    changes = []

    # Find other panels.
    all_panels = sorted({
        item["panel_id"]
        for item in schedule
        if item["panel_id"] != panel_id
    })

    for interview in affected:

        start = time_to_minutes(
            interview["start"]
        )

        end = time_to_minutes(
            interview["end"]
        )

        date = interview["date"]

        replacement = None

        for new_panel in all_panels:

            # Only use a panel that belongs to
            # the same company.
            if not new_panel.startswith(
                interview["company_id"]
            ):
                continue

            if resource_available(
                panel_bookings,
                new_panel,
                date,
                start,
                end
            ):

                replacement = new_panel
                break

        if replacement:

            updated = interview.copy()

            updated["panel_id"] = replacement
            updated["status"] = "replanned"

            final_schedule.append(updated)

            panel_bookings[
                (replacement, date)
            ].append({
                "start": start,
                "end": end
            })

            changes.append({
                "interview_id": interview["id"],
                "student": interview["student_name"],
                "old_panel": panel_id,
                "new_panel": replacement,
                "status": "moved",
                "reason": (
                    f"Panel {panel_id} unavailable"
                )
            })

        else:

            changes.append({
                "interview_id": interview["id"],
                "student": interview["student_name"],
                "old_panel": panel_id,
                "new_panel": None,
                "status": "unscheduled",
                "reason": (
                    "No replacement panel available"
                )
            })

    return {
        "schedule": final_schedule,
        "changes": changes
    }


# ============================================================
# SAVE RESULT
# ============================================================

def save_result(result):

    with open(
        OUTPUT_FILE,
        "w"
    ) as file:

        json.dump(
            result,
            file,
            indent=2
        )


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    print()
    print("=" * 60)
    print("PLACELY DISRUPTION TEST")
    print("=" * 60)

    print()
    print("1. Company Delay")
    print("2. Panel Unavailable")
    print("3. Student Withdrawal")
    print("4. Room Unavailable")

    print()

    choice = input(
        "Select disruption (1-4): "
    ).strip()

    try:

        if choice == "1":

            company = input(
                "Company name: "
            ).strip()

            delay = int(
                input(
                    "Delay in hours: "
                )
            )

            result = company_delay(
                company,
                delay
            )

        elif choice == "2":

            panel = input(
                "Panel ID (example C001-P01): "
            ).strip()

            result = panel_unavailable(
                panel
            )

        elif choice == "3":

            student = input(
                "Student name: "
            ).strip()

            result = student_withdrawal(
                student
            )

        elif choice == "4":

            room = input(
                "Room ID (example R01): "
            ).strip()

            result = room_unavailable(
                room
            )

        else:

            print(
                "Invalid selection."
            )

            raise SystemExit

        save_result(result)

        print()
        print("=" * 60)
        print("REPLAN RESULT")
        print("=" * 60)

        print()

        print(
            f"Total changes: "
            f"{len(result['changes'])}"
        )

        print()

        for change in result["changes"][:10]:

            print(change)

        print()

        print(
            "Saved to:"
        )

        print(
            OUTPUT_FILE
        )

    except Exception as error:

        print()
        print(
            f"Error: {error}"
        )