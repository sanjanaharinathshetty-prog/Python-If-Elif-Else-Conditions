
# Program using if, elif and else

marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade A - Excellent")
elif marks >= 75:
    print("Grade B - Very Good")
elif marks >= 60:
    print("Grade C - Good")
elif marks >= 35:
    print("Grade D - Pass")
else:
    print("Fail")
