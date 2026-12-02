#Step 1: Working version
def is_bonus_eligible_v1(employee):
    if employee.is_active:
        if employee.months_employed >= 12:
            if employee.performance_rating >= 4:
                if not employee.has_disciplinary_action:
                    if employee.attendance_percent >= 90:
                        return True
    return False


# Refactored: rule extracted into a function
def is_bonus_eligible(employee):
    return (
        employee.is_active
        and employee.months_employed >= 12
        and employee.performance_rating >= 4
        and not employee.has_disciplinary_action
        and employee.attendance_percent >= 90
    )

#Step 2: refactored Boolean logic, rule extracted into a function:
def is_bonus_eligible(employee):
    return (
        employee.is_active
        and employee.months_employed >= 12
        and employee.performance_rating >= 4
        and not employee.has_disciplinary_action
        and employee.attendance_percent >= 90
    )

#Step 3: test normal, boundary and failing cases:
from types import SimpleNamespace

def make_employee(**overrides):
    data = dict(
        is_active=True,
        months_employed=24,
        performance_rating=5,
        has_disciplinary_action=False,
        attendance_percent=95,
    )
    data.update(overrides)
    return SimpleNamespace(**data)

tests = [
    # (description, employee, expected)
    ("normal: all conditions met", make_employee(), True),
    ("boundary: exactly 12 months", make_employee(months_employed=12), True),
    ("boundary: rating exactly 4", make_employee(performance_rating=4), True),
    ("boundary: attendance exactly 90", make_employee(attendance_percent=90), True),
    ("fail: inactive", make_employee(is_active=False), False),
    ("fail: 11 months", make_employee(months_employed=11), False),
    ("fail: rating 3", make_employee(performance_rating=3), False),
    ("fail: disciplinary action", make_employee(has_disciplinary_action=True), False),
    ("fail: attendance 89", make_employee(attendance_percent=89), False),
]

for description, employee, expected in tests:
    assert is_bonus_eligible_v1(employee) == expected, f"v1 failed: {description}"
    assert is_bonus_eligible(employee) == expected, f"refactored failed: {description}"
    print(f"PASS: {description}")