import json
from pathlib import Path
from collections import Counter


SCHEDULE_FILE = (
    Path(__file__).parent
    / "data"
    / "schedule.json"
)


def load_schedule():

    with open(SCHEDULE_FILE, "r") as file:
        return json.load(file)


def analyze_unscheduled():

    data = load_schedule()

    scheduled = data["schedule"]
    unscheduled = data["unscheduled"]

    reasons = Counter()

    for interview in unscheduled:

        reason_text = interview["reason"]

        if "No panel available" in reason_text:
            reasons["No panel available"] += 1

        if "Student unavailable" in reason_text:
            reasons["Student unavailable"] += 1

        if "No room available" in reason_text:
            reasons["No room available"] += 1

        if (
            "No compatible slot available"
            in reason_text
        ):
            reasons["No compatible slot"] += 1

    total_requests = (
        len(scheduled)
        + len(unscheduled)
    )

    scheduled_percentage = (
        len(scheduled)
        / total_requests
        * 100
        if total_requests
        else 0
    )

    unscheduled_percentage = (
        len(unscheduled)
        / total_requests
        * 100
        if total_requests
        else 0
    )

    return {
        "total_requests": total_requests,
        "scheduled": len(scheduled),
        "unscheduled": len(unscheduled),
        "scheduled_percentage": scheduled_percentage,
        "unscheduled_percentage": unscheduled_percentage,
        "reasons": reasons
    }


if __name__ == "__main__":

    result = analyze_unscheduled()

    print()
    print("=" * 50)
    print("PLACELY UNSCHEDULED INTERVIEW ANALYTICS")
    print("=" * 50)

    print()

    print(
        f"Total interview requests : "
        f"{result['total_requests']}"
    )

    print(
        f"Scheduled                 : "
        f"{result['scheduled']}"
    )

    print(
        f"Unscheduled               : "
        f"{result['unscheduled']}"
    )

    print()

    print(
        f"Scheduled percentage      : "
        f"{result['scheduled_percentage']:.2f}%"
    )

    print(
        f"Unscheduled percentage    : "
        f"{result['unscheduled_percentage']:.2f}%"
    )

    print()

    print("UNSCHEDULED REASONS")
    print("-" * 50)

    for reason, count in result["reasons"].most_common():

        percentage = (
            count
            / result["unscheduled"]
            * 100
            if result["unscheduled"]
            else 0
        )

        print(
            f"{reason:<25} "
            f"{count:>5} "
            f"({percentage:.2f}%)"
        )

    print()