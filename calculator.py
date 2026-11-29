student_name = input("Enter student name: ")

maths = float(input("Enter Maths marks: "))
science = float(input("Enter Science marks: "))
english = float(input("Enter English marks: "))

total = maths + science + english
average = total / 3

print("\n--- Student Result ---")
print("Student Name:", student_name)
print("Total Marks:", total, "/ 300")
print("Average Marks:", round(average, 2))