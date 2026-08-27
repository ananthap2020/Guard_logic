import json
from pathlib import Path
from collections import defaultdict


SCHEDULE_FILE = (
    Path(__file__).parent
    / "data"
    / "replanned_schedule.json"
)


def load_schedule():

    with open(SCHEDULE_FILE, "r") as file:
        return json.load(file)


def time_to_minutes(value):

    hours, minutes = map(
        int,
        value.split(":")
    )

    return hours * 60 + minutes


def overlaps(start1, end1, start2, end2):

    return (
        start1 < end2
        and end1 > start2
    )


def find_conflicts(
    interviews,
    resource_key
):

    grouped = defaultdict(list)

    for interview in interviews:

        key = (
            interview[resource_key],
            interview["date"]
        )

        grouped[key].append(
            interview
        )

    conflicts = []

    for resource, bookings in grouped.items():

        bookings.sort(
            key=lambda item:
            time_to_minutes(
                item["start"]
            )
        )

        for i in range(
            len(bookings) - 1
        ):

            current = bookings[i]
            next_booking = bookings[i + 1]

            current_end = time_to_minutes(
                current["end"]
            )

            next_start = time_to_minutes(
                next_booking["start"]
            )

            if current_end > next_start:

                conflicts.append({
                    "resource": resource,
                    "first": current["id"],
                    "second": next_booking["id"]
                })

    return conflicts


def validate():

    data = load_schedule()

    schedule = data["schedule"]

    student_conflicts = find_conflicts(
        schedule,
        "student_id"
    )

    room_conflicts = find_conflicts(
        schedule,
        "room_id"
    )

    panel_conflicts = find_conflicts(
        schedule,
        "panel_id"
    )

    return (
        student_conflicts,
        room_conflicts,
        panel_conflicts
    )


if __name__ == "__main__":

    students, rooms, panels = validate()

    print()
    print("=" * 55)
    print("PLACELY REPLANNED SCHEDULE VALIDATION")
    print("=" * 55)

    print()

    print(
        f"Student conflicts : {len(students)}"
    )

    print(
        f"Room conflicts    : {len(rooms)}"
    )

    print(
        f"Panel conflicts   : {len(panels)}"
    )

    print()

    total = (
        len(students)
        + len(rooms)
        + len(panels)
    )

    if total == 0:

        print(
            "VALIDATION RESULT : PASS ✓"
        )

        print(
            "Replanned schedule "
            "has no conflicts."
        )

    else:

        print(
            "VALIDATION RESULT : FAIL ✗"
        )

        print(
            f"Total conflicts   : {total}"
        )

    print()