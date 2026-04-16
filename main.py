# Question 1: Read and convert input
score = int(input("Enter an exam score: ")) # [cite: 6]

# Question 2: Assign letter grade
if score >= 90:
    grade = 'A' # [cite: 7]
elif score >= 80:
    grade = 'B' # [cite: 8]
elif score >= 70:
    grade = 'C' # [cite: 8]
elif score >= 60:
    grade = 'D' # [cite: 8]
else:
    grade = 'F' #

print("Grade:", grade)

# Pass/Fail check
if grade == 'A' or grade == 'B' or grade == 'C':
    print("Pass") #
else:
    print("Fail") #