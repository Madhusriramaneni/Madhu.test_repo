# Student Management System

# Function to calculate grade
def calculate_grade(marks):
    if marks >= 90:
        return "A Grade"
    elif marks >= 75:
        return "B Grade"
    elif marks >= 60:
        return "C Grade"
    elif marks >= 35:
        return "D Grade"
    else:
        return "Fail" 


# Get student details
name = input("Enter Student Name: ")
roll_number = int(input("Enter Roll Number: "))

# Get marks
marks = []

for i in range(1, 4):
    mark = float(input(f"Enter Subject {i} Marks: "))
    marks.append(mark)

# Calculate total and average
total = sum(marks)
average = total / len(marks)

# Calculate grade
grade = calculate_grade(average)

# Display student report
print("\n------ STUDENT REPORT ------")
print("Student Name:", name)
print("Roll Number:", roll_number)
print("Subject Marks:", marks)
print("Total Marks:", total)
print("Average Marks:", average)
print("Grade:", grade)