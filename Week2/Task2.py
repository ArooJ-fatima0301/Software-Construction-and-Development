def calculate_gross_salary(basic_salary, allowance):
    return basic_salary + allowance


def calculate_tax(gross_salary, tax_rate):
    return gross_salary * tax_rate / 100


def calculate_net_salary(gross_salary, tax):
    return gross_salary - tax


def display_salary_slip(name, gross_salary, tax, net_salary):
    print(f"Employee: {name}")
    print(f"Gross Salary: {gross_salary:.2f}")
    print(f"Tax: {tax:.2f}")
    print(f"Net Salary: {net_salary:.2f}")


def main():
    name = input("Employee name: ")
    basic_salary = float(input("Basic salary: "))
    allowance = float(input("Allowance: "))
    tax_rate = float(input("Tax rate (%): "))

    gross = calculate_gross_salary(basic_salary, allowance)
    tax = calculate_tax(gross, tax_rate)
    net = calculate_net_salary(gross, tax)
    display_salary_slip(name, gross, tax, net)


if __name__ == "__main__":
    main()