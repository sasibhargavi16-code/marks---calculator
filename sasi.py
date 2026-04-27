name = input("Enter Student Name: ")

marks = []
for i in range(1, 6):
    mark = int(input(f"Enter marks for Subject {i}: "))
    marks.append(mark)

total = sum(marks)
average = total / 5

if average >= 90:
    grade = 'A'
elif average >= 75:
    grade = 'B'
elif average >= 60:
    grade = 'C'
elif average >= 40:
    grade = 'D'
else:
    grade = 'Fail'

print("\n----- Result -----")
print("Student Name:", name)
print("Total Marks:", total)
print("Average:", average)
print("Grade:", grade)