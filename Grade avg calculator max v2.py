#grade average calculator
print("WELCOME TO THE GRADE ANALYZER!")
sUser = (input("What is your name?: "))

print(sUser, ("Please enter 4 whole numbers for your test scores(0-100)."))
try:
    score1 = int(input("Enter Test Score 1.:  "))
    score2 = int(input("Enter Test Score 2.:  "))
    score3 = int(input("Enter Test Score 3.:  "))
    score4 = int(input("Enter Test Score 4. :  "))
except ValueError:
    print("ERROR: Only whole numbers should be accepted for test scores.")
    raiseSystemExit
drop_lowest_input = input("Do you want to drop the lowest grade. (Y/N)")
if score1< 0 or score2 < 0 or score3 < 0 or score4 < 0:
    print("Error: test scores must be greater than 0")
    raiseSystemExit

if  drop_lowest_input != "Y" and drop_lowest_input != "y" and drop_lowest_input != "N" and drop_lowest_input != "n":
        print("Error: enter Y or N to drop the lowest grade.")
        raiseSystemExit
final_average = 0.0
letter_grade = ""
dropped_score = None

if drop_lowest_input == "Y":
    print("Lowest Grade will be dropped for the average calculation")

    lowest_score = score1

    if score2 < lowest_score:
                lowest_score = score2

    if score3 < lowest_score:
                lowest_score = score3

    if  score4 < lowest_score:
                 lowest_score = score4

    dropped_score = lowest_score

#averaging zone
    total_sum = score1 + score2 +score3 + score4
    sum_of_three = total_sum - lowest_score
    final_average = (sum_of_three) / 3
    print(f"Lowest score dropped: {dropped_score}")

else:
   print("all 4 grades will be averaged.")
total_sum = score1 + score2 + score3 + score4
final_average = (total_sum) / 4
    
#print letter grade

if final_average >= 97.0:
    letter_grade = "A+"
elif final_average >= 94.0:
    letter_grade = "A"
elif final_average >= 90.0:
    letter_grade = "A-"
elif final_average >= 87.0:
    letter_grade = "B+"
elif final_average >= 84.0:
    letter_grade = "B"
elif final_average >= 80.0:
    letter_grade = "B-"
elif final_average >= 77.0:
    letter_grade = "C+"
elif final_average >= 74.0:
    letter_grade = "C"
elif final_average >= 70.0:
    letter_grade = "C-"
elif final_average >= 67.0:
    letter_grade = "D+"
elif final_average >= 64.0:
    letter_grade = "D"
elif final_average >= 60.0:
    letter_grade = "D-"
else:
    letter_grade = "F"

print("\n" + "="*40)
print(f"Grade Analysis For: {sUser}")
print("-" * 40)
print(f"Test Scores Entered: {score1}, {score2}, {score3}, {score4}")
if dropped_score is not None:
       print(f"Dropped Score: {dropped_score}")
print(f"Computed Average: {final_average:.2f}")
print(f"Final Letter Grade: {letter_grade}")
print("="*40)
    

