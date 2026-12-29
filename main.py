
# Student Marks Calculator

print("===== STUDENT MARKS CALCULATOR =====")

name = input("Enter Student Name: ")

marks = []

for i in range(1, 6):
    mark = float(input(f"Enter Subject {i} Marks: "))

    if mark < 0 or mark > 100:
        print("Invalid marks! Enter marks between 0 and 100.")
        exit()

    marks.append(mark)

total = sum(marks)
percentage = total / 5

print("\n===== STUDENT RESULT =====")
print("Student Name:", name)
print("Total Marks:", total)
print("Percentage:", percentage, "%")

if all(mark >= 35 for mark in marks):
    print("Result: PASS")

    if percentage >= 90:
        print("Grade: A+")
    elif percentage >= 80:
        print("Grade: A")
    elif percentage >= 70:
        print("Grade: B")
    elif percentage >= 60:
        print("Grade: C")
    else:
        print("Grade: D")
else:
    print("Result: FAIL")
    print("Grade: F")
