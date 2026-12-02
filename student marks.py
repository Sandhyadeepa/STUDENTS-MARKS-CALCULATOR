Vvmaths = float(input("Enter marks for Mathematics: "))
python_marks = float(input("Enter marks for Python: "))
chemistry = float(input("Enter marks for Chemistry: "))
total = maths + python_marks + chemistry
average = total / 3

if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

print("Total Marks:", total)
print("Average Marks:", average)
print("Grade:", grade)
