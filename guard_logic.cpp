#include <iostream>
#include <string>

enum class Door {
    Exit,
    Trap,
    Start
};

struct GuardConditions {
    bool exitIsConfirmed;
    bool trapIsDetected;
    bool startMustBeAvoided;
};

std::string toString(Door door) {
    switch (door) {
        case Door::Exit:  return "Safe Exit";
        case Door::Trap:  return "Trap";
        case Door::Start: return "Starting Point";
    }
    return "Unknown";
}

Door chooseDoor(const GuardConditions& conditions) {
    if (conditions.exitIsConfirmed) {
        return Door::Exit;
    }

    if (conditions.trapIsDetected) {
        if (conditions.startMustBeAvoided) {
            return Door::Exit;
        }
        return Door::Start;
    }

    if (conditions.startMustBeAvoided) {
        return Door::Exit;
    }

    return Door::Start;
}

void printDecision(const GuardConditions& conditions) {
    Door result = chooseDoor(conditions);

    std::cout << "Guard decision: " << toString(result) << "\n";
    std::cout << "Conditions:\n";
    std::cout << "  Exit confirmed: " << (conditions.exitIsConfirmed ? "Yes" : "No") << "\n";
    std::cout << "  Trap detected: " << (conditions.trapIsDetected ? "Yes" : "No") << "\n";
    std::cout << "  Avoid start: " << (conditions.startMustBeAvoided ? "Yes" : "No") << "\n";
}

int main() {
    GuardConditions conditions{true, false, true};
    printDecision(conditions);
    return 0;
}
