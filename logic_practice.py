#Garrett Ford 3/24/2026
#1
age = int(input("Enter your age: "))
if age >= 18:
    print("You are able to vote!")
else:
    print("You are not able to vote yet!")
#2
x = int(input("Enter a number: "))
y = int(input("Enter another number: "))
if x > y:
    print(f"{x} is greater than {y}.")
if x < y:
    print(f"{x} is less than {y}.")
if x == y:
    print(f"{x} is equal to {y}.")
if x >= y:
    print(f"{x} is greater than or equal to {y}.")
if x <= y:
    print(f"{x} is less than or equal to {y}.")
if x != y:
    print(f"{x} is not equal to {y}.")
#3
testScore = int(input("Enter your test score: "))
attendance = int(input("Enter your attendance percentage: "))
if testScore >= 70 and attendance >= 80:
    print("You passed the class!")
else:
    print("You did not pass the class!")
#4
studentID = input("Do you have a student ID? (y/n) ")
libraryCard = input("Do you have a library card? (y/n) ")
if studentID.lower() == 'y' or libraryCard.lower() == 'y':
    print("You can enter the library!")
else:
    print("You cannot enter the library!")
#5
banned = input("Are you banned? (y/n) ")
if not banned.lower() == 'y':
    print("You can access the system!")
else:
    print("You cannot access the system!")
#6
gpa = float(input("Enter your GPA: "))
volunteerHours = int(input("Enter your volunteer hours: "))
leadershipRole = input("Do you have a leadership role? (y/n) ")
if gpa >= 3.5 and (volunteerHours >= 50 or leadershipRole == 'y'):
    print("You are eligible for the scholarship!")
else:
    print("You are not eligible for the scholarship!")