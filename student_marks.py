students = {
    "Rahul": 85,
    "Amit": 72,
    "Priya": 95,
    "Neha": 48,
    "Rohan": 65
}
print(students.keys())
print(students.values())
for name,marks in students.items():
    print(name,marks)
total=0
for marks in students.values():
    total+=marks
average=total/len(students)
print(average)
highest_marks = 0
top_student = ""
for name,marks in students.items():
    if marks>highest_marks:
        highest_marks=marks
        top_student=name
print(f"Top student: {top_student}, Highest score: {highest_marks}")
passed=0
failed=0
for name,marks in students.items():
    if marks>=50:
        print(f"{name} {marks} Result: Pass")
        passed+=1
    else:
        print(f"{name} {marks} Result: Fail")
        failed+=1
print(f"Total Passed: {passed}, Total Failed: {failed}")
unique_marks = set(students.values())
print(f"Unique marks: {unique_marks}")
print(f"Total unique marks: {len(unique_marks)}")
unique_marks.add(100)
print(f"Unique marks after adding 100: {unique_marks}")
