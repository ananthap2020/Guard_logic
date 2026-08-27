import json
from pathlib import Path
from collections import defaultdict


SCHEDULE_FILE = (
    Path(__file__).parent
    / "data"
    / "schedule_v2.json"
)


def load_schedule():

    with open(SCHEDULE_FILE, "r") as file:
        return json.load(file)


def find_conflicts(interviews, resource_key):
    """
    Find overlapping interviews for a resource.

    resource_key can be:
    - student_id
    - room_id
    - panel_id
    """

    grouped = defaultdict(list)

    for interview in interviews:

        resource_id = interview[resource_key]

        key = (
            resource_id,
            interview["date"]
        )

        grouped[key].append(interview)

    conflicts = []

    for (resource_id, date), bookings in grouped.items():

        bookings.sort(
            key=lambda item:
            item["start"]
        )

        for index in range(
            len(bookings) - 1
        ):

            current = bookings[index]
            next_booking = bookings[index + 1]

            current_end = current["end"]
            next_start = next_booking["start"]

            if current_end > next_start:

                conflicts.append({
                    "resource": resource_id,
                    "date": date,
                    "first_interview": current["id"],
                    "second_interview": next_booking["id"]
                })

    return conflicts


def validate_schedule():

    data = load_schedule()

    interviews = data["schedule"]

    student_conflicts = find_conflicts(
        interviews,
        "student_id"
    )

    room_conflicts = find_conflicts(
        interviews,
        "room_id"
    )

    panel_conflicts = find_conflicts(
        interviews,
        "panel_id"
    )

    return {
        "total_interviews": len(interviews),

        "student_conflicts":
            student_conflicts,

        "room_conflicts":
            room_conflicts,

        "panel_conflicts":
            panel_conflicts
    }


if __name__ == "__main__":

    result = validate_schedule()

    student_count = len(
        result["student_conflicts"]
    )

    room_count = len(
        result["room_conflicts"]
    )

    panel_count = len(
        result["panel_conflicts"]
    )

    total_conflicts = (
        student_count
        + room_count
        + panel_count
    )

    print()
    print("=" * 45)
    print("PLACELY SCHEDULE VALIDATION")
    print("=" * 45)

    print(
        f"Scheduled interviews : "
        f"{result['total_interviews']}"
    )

    print(
        f"Student conflicts    : "
        f"{student_count}"
    )

    print(
        f"Room conflicts       : "
        f"{room_count}"
    )

    print(
        f"Panel conflicts      : "
        f"{panel_count}"
    )

    print()

    if total_conflicts == 0:

        print(
            "VALIDATION RESULT    : PASS ✓"
        )

        print(
            "The schedule has no "
            "resource conflicts."
        )

    else:

        print(
            "VALIDATION RESULT    : FAIL ✗"
        )

        print(
            f"Total conflicts      : "
            f"{total_conflicts}"
        )

    print()