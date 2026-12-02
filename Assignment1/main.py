"""Coordinates the Student Marks application."""
from validation import validate_mark, INVALID_MESSAGE
from calculations import calculate_total, calculate_average, calculate_grade
from display import display_result

SUBJECT_COUNT = 3


def read_mark(subject_number):
    mark = float(input(f"Enter marks for subject {subject_number}: "))
    while not validate_mark(mark):
        print(INVALID_MESSAGE)
        mark = float(input(f"Enter marks for subject {subject_number}: "))
    return mark


def main():
    name = input("Enter student name: ")
    marks = [read_mark(i + 1) for i in range(SUBJECT_COUNT)]

    total = calculate_total(marks)
    average = calculate_average(marks)
    grade = calculate_grade(average)

    display_result(name, total, average, grade)


if __name__ == "__main__":
    main()
