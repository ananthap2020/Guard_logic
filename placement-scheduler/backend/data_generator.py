import random
from datetime import datetime, timedelta


# ---------------------------------------------------------
# CONFIGURATION
# ---------------------------------------------------------

RANDOM_SEED = 42

random.seed(RANDOM_SEED)

NUMBER_OF_COMPANIES = 35
NUMBER_OF_STUDENTS = 800
NUMBER_OF_ROOMS = 20


# ---------------------------------------------------------
# BASIC DATA
# ---------------------------------------------------------

FIRST_NAMES = [
    "Aarav", "Aditya", "Akash", "Ananya", "Arjun",
    "Aryan", "Aditi", "Bhavya", "Charan", "Deepak",
    "Dev", "Diya", "Harish", "Ishaan", "Karthik",
    "Kavya", "Manish", "Meera", "Nikhil", "Pooja",
    "Rahul", "Riya", "Rohan", "Sanjay", "Sneha",
    "Tanvi", "Varun", "Vishal", "Yash", "Zoya"
]

LAST_NAMES = [
    "Sharma", "Patel", "Kumar", "Reddy", "Nair",
    "Menon", "Iyer", "Rao", "Das", "Singh",
    "Gupta", "Joshi", "Pillai", "Bhat", "Verma"
]

BRANCHES = [
    "Computer Science",
    "Information Science",
    "Electronics",
    "Electrical",
    "Mechanical",
    "Civil"
]

COMPANY_NAMES = [
    "Microsoft",
    "Amazon",
    "Google",
    "Infosys",
    "TCS",
    "Wipro",
    "Accenture",
    "Deloitte",
    "IBM",
    "Oracle",
    "Cognizant",
    "Capgemini",
    "EY",
    "KPMG",
    "PwC",
    "Adobe",
    "Cisco",
    "Intel",
    "SAP",
    "Siemens",
    "Bosch",
    "Dell",
    "HP",
    "Qualcomm",
    "Zoho",
    "Flipkart",
    "PhonePe",
    "Paytm",
    "Razorpay",
    "Juspay",
    "Swiggy",
    "Walmart",
    "Myntra",
    "Freshworks",
    "TechNova"
]


# ---------------------------------------------------------
# COMPANY GENERATOR
# ---------------------------------------------------------

def generate_companies():
    companies = []

    for index in range(NUMBER_OF_COMPANIES):

        name = COMPANY_NAMES[index]

        # Top companies have higher CGPA requirements
        if index < 5:
            cgpa_cutoff = round(random.uniform(7.5, 8.5), 2)
            priority = "P1"
        elif index < 15:
            cgpa_cutoff = round(random.uniform(6.5, 7.5), 2)
            priority = "P2"
        else:
            cgpa_cutoff = round(random.uniform(5.5, 6.8), 2)
            priority = "P3"

        panel_count = random.randint(1, 4)

        interview_duration = random.choice(
            [20, 30, 30, 45, 60]
        )

        companies.append({
            "id": f"C{index + 1:03d}",
            "name": name,
            "cgpa_cutoff": cgpa_cutoff,
            "panel_count": panel_count,
            "interview_duration": interview_duration,
            "priority": priority
        })

    return companies


# ---------------------------------------------------------
# STUDENT GENERATOR
# ---------------------------------------------------------

def generate_students(companies):
    students = []

    for index in range(NUMBER_OF_STUDENTS):

        first_name = random.choice(FIRST_NAMES)
        last_name = random.choice(LAST_NAMES)

        cgpa = round(
            random.uniform(5.5, 9.8),
            2
        )

        branch = random.choice(BRANCHES)

        # Strong students are shortlisted by more companies
        if cgpa >= 8.5:
            shortlist_count = random.randint(5, 10)

        elif cgpa >= 7.5:
            shortlist_count = random.randint(3, 7)

        elif cgpa >= 6.5:
            shortlist_count = random.randint(2, 5)

        else:
            shortlist_count = random.randint(1, 3)

        eligible_companies = [
            company
            for company in companies
            if cgpa >= company["cgpa_cutoff"]
        ]

        shortlist_count = min(
            shortlist_count,
            len(eligible_companies)
        )

        shortlisted = random.sample(
            eligible_companies,
            shortlist_count
        )

        students.append({
            "id": f"S{index + 1:04d}",
            "name": f"{first_name} {last_name}",
            "cgpa": cgpa,
            "branch": branch,
            "shortlisted_companies": [
                company["id"]
                for company in shortlisted
            ]
        })

    return students


# ---------------------------------------------------------
# ROOM GENERATOR
# ---------------------------------------------------------

def generate_rooms():
    rooms = []

    for index in range(NUMBER_OF_ROOMS):

        floor = (index // 5) + 1

        rooms.append({
            "id": f"R{index + 1:02d}",
            "name": f"Room {index + 1:02d}",
            "floor": floor,
            "capacity": random.choice(
                [2, 3, 4, 5]
            )
        })

    return rooms


# ---------------------------------------------------------
# TIME SLOT GENERATOR
# ---------------------------------------------------------

def generate_time_slots():

    slots = []

    start_time = datetime(
        2026,
        8,
        25,
        9,
        0
    )

    for day in range(4):

        current_time = start_time + timedelta(
            days=day
        )

        for slot in range(16):

            slot_start = current_time + timedelta(
                minutes=30 * slot
            )

            slot_end = slot_start + timedelta(
                minutes=30
            )

            slots.append({
                "id": f"T{len(slots) + 1:03d}",
                "date": slot_start.strftime("%Y-%m-%d"),
                "start": slot_start.strftime("%H:%M"),
                "end": slot_end.strftime("%H:%M")
            })

    return slots


# ---------------------------------------------------------
# COMPLETE DATASET
# ---------------------------------------------------------

def generate_dataset():

    companies = generate_companies()

    students = generate_students(
        companies
    )

    rooms = generate_rooms()

    time_slots = generate_time_slots()

    return {
        "companies": companies,
        "students": students,
        "rooms": rooms,
        "time_slots": time_slots
    }


# ---------------------------------------------------------
# TEST
# ---------------------------------------------------------

if __name__ == "__main__":

    import json
    import os

    data = generate_dataset()

    os.makedirs("data", exist_ok=True)

    with open(
        "data/placement_data.json",
        "w"
    ) as file:

        json.dump(
            data,
            file,
            indent=2
        )

    print("\n================================")
    print("PLACEMENT DATA GENERATED")
    print("================================")

    print(
        f"Companies : {len(data['companies'])}"
    )

    print(
        f"Students  : {len(data['students'])}"
    )

    print(
        f"Rooms     : {len(data['rooms'])}"
    )

    print(
        f"Time slots: {len(data['time_slots'])}"
    )

    print(
        "\nSaved to:"
        " data/placement_data.json"
    )