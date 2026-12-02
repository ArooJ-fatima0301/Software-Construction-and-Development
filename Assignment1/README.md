# Week 4 Assignment: From a Monolithic Program to Cohesive Python Modules

## Project structure
```
week4_student_marks/
├── main.py              coordinates the app (input prompts + calls other modules)
├── validation.py        mark rules and the error message
├── calculations.py      total, average, grade
├── display.py           printing the result
├── original_monolith.py the original code, kept for comparison
├── test_cases.py        Part G checks (old vs new output)
└── README.md
```
Run: `python main.py`   Test: `python test_cases.py`

## Part A: Code Archaeology
```python
def main():
    name = input("Enter student name: ")                         # INPUT
    marks = []
    for i in range(3):
        mark = float(input(f"Enter marks for subject {i + 1}: "))  # INPUT
        while mark < 0 or mark > 100:                            # VALIDATION
            print("Invalid marks. Enter 0-100.")                 # VALIDATION (message)
            mark = float(input(f"Enter marks for subject {i + 1}: "))  # INPUT
        marks.append(mark)
    total = sum(marks)                                           # CALCULATION
    average = total / len(marks)                                 # CALCULATION
    if average >= 80:                                            # GRADING / BUSINESS RULE
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"
    print("\nStudent Result")                                   # DISPLAY
    print("----------------")                                   # DISPLAY
    print("Name:", name)                                        # DISPLAY
    print("Total:", total)                                      # DISPLAY
    print("Average:", average)                                  # DISPLAY
    print("Grade:", grade)                                      # DISPLAY
main()
```

## Part B: Responsibility Map
| Responsibility | What it does | Where it should live |
|---|---|---|
| Input | Reads name and marks from the user | main.py (`read_mark`, the coordinator talks to the user) |
| Validation | Decides if a mark is between 0 and 100, owns the error message | validation.py |
| Calculation | Total and average of marks | calculations.py |
| Grading rule | Converts average into A/B/C/D/F | calculations.py (business rule, changes independently of printing) |
| Display | Prints the result in a format | display.py |

## Part C: Design the Modules
1. **Why each module exists:** validation.py holds the rules about what a valid mark is. calculations.py holds the business logic. display.py holds presentation. main.py wires them together. Each has one reason to change.
2. **In calculations.py:** `calculate_total`, `calculate_average`, `calculate_grade`.
3. **Should display.py calculate the grade?** No. Display only receives finished values and prints them. If it calculated grades, a grading change would force edits in the printing code, and a GUI would have to copy the grading logic.
4. **main.py coordinates:** asks for the name, collects the marks (re-asking while validation fails), calls the calculations in order, and hands the results to display.
5. **Hidden details:** display does not know how the grade is computed. calculations does not know how results are shown or how input is collected. main does not know the grade boundaries or the print format. validation hides the 0 to 100 range.

## Part D: Implementation
See the code files. The test_cases.py script runs the original and the modular version with the same inputs and the output is identical in every case, so behaviour is unchanged.

## Part E: Dependency Mapping
```
          main.py
        /    |    \
       v     v     v
 validation  calculations  display
```
No arrows between validation, calculations and display. They are independent.

6. **main.py depends on:** validation, calculations, display.
7. **Does display need to know how the grade is calculated?** No. It only receives the grade as a value.
8. **Does calculations need to know how results are printed?** No. It only returns values.
9. **If display.py became a GUI:** only display.py (and a small part of main.py that calls it) changes. Validation and calculations stay untouched.
10. **Necessary vs unnecessary:** Necessary: main to each of the three modules (it coordinates them). Unnecessary (and avoided): display to calculations, calculations to display, validation to display, calculations to validation. These would create hidden coupling.

## Part F: Change Request Test
11. **Change 1 (new grade boundaries):** calculations.py, only `calculate_grade`.
12. **Change 2 (result format):** display.py.
13. **Change 3 (validation message):** validation.py (`INVALID_MESSAGE`).
14. **Change 4 (GUI later):** display.py is the replaceable part. A GUI module with the same `display_result(name, total, average, grade)` function can replace it, and calculations.py does not change.

## Part G: Verify
Run `python test_cases.py`. Cases covered: normal (75, 82, 68 gives total 225, average 75, grade B), boundaries (50, 60, 70 and 80, 80, 80 give C and A), invalid marks -5 and 105 (rejected, re-prompted), and a second student (40, 45, 30 gives 115, average 38.33, grade F).

## Reflection
15. **Functions vs modules:** a function groups a few lines into one task inside a file. A module groups related functions into a separate file with its own responsibility, so it can be changed, tested and reused on its own and gives a clear boundary between parts of the program.
16. **Strongest cohesion:** calculations.py. Every function in it is about computing results from marks, and all of them change for the same kind of reason (business rules).
17. **Example of coupling:** main.py is coupled to the function names and argument order of `display_result(name, total, average, grade)`. If that signature changes, main.py must change too. This coupling is small and necessary.
18. **How modularity helps:** a requirement change usually touches one module (new grading in calculations, new format in display), so there is less risk of breaking other parts and less code to retest.
19. **Too broad or too small?** validation.py is small (one function and a constant), but it is justified because validation rules are likely to grow (for example, non-numeric input). main.py is slightly broad because it also holds `read_mark`; input could be moved to its own input_handler.py if the app grew.

## Semester Project Connection
(Add your own: list the major responsibilities of your project, e.g. authentication, data access, business logic, UI, and the modules and dependencies between them.)
