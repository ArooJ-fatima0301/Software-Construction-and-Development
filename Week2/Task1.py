def calculate_total(marks):
    return sum(marks)


def calculate_average(marks):
    return calculate_total(marks) / len(marks)


def determine_grade(average):
    if average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    return "F"


def display_result(name, total, average, grade):
    print(f"Student: {name}")
    print(f"Total: {total}")
    print(f"Average: {average:.2f}")
    print(f"Grade: {grade}")


def save_result(name, grade, filename="results.txt"):
    with open(filename, "a") as file:
        file.write(f"{name},{grade}\n")


def process_student(name, marks):
    total = calculate_total(marks)
    average = calculate_average(marks)
    grade = determine_grade(average)
    display_result(name, total, average, grade)
    save_result(name, grade)
    return grade


if __name__ == "__main__":
    process_student("Ali", [85, 78, 92, 88])