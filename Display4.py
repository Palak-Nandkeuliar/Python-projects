Marks = int(input("Enter your marks:"))

if (Marks >= 90):
    Grade = "A"
elif (Marks >= 80 and Marks < 90):
    Grade = "B"
elif (Marks >= 70 and Marks < 80):
    Grade = "C"
else :
    Grade = "D"

print("Grade of student:", Grade)