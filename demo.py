# Employee Salary Calculator

# Get employee details
emp_name = input("Enter Employee Name: ")
emp_id = int(input("Enter Employee ID: "))

# Get basic salary
basic_salary = float(input("Enter Basic Salary: "))

# Calculate allowances
hra = basic_salary * 0.20
da = basic_salary * 0.10
bonus = basic_salary * 0.05

# Calculate gross salary
gross_salary = basic_salary + hra + da + bonus

# Calculate deductions
pf = basic_salary * 0.12

# Calculate net salary
net_salary = gross_salary - pf

# Display salary details
print("\n===== EMPLOYEE SALARY DETAILS =====")

print("Employee Name:", emp_name)
print("Employee ID:", emp_id)
print("Basic Salary:", basic_salary)
print("HRA:", hra)
print("DA:", da)
print("Bonus:", bonus)
print("Gross Salary:", gross_salary)
print("PF Deduction:", pf)
print("Net Salary:", net_salary)
