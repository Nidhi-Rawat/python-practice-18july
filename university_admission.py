
entrance_score = int(input("Enter Entrance Exam Score: "))
percentage = float(input("Enter 12th Percentage: "))
category = input("Enter Category (General/SC/ST/OBC): ").lower()
extra_score = int(input("Enter Extracurricular Score (0-10): "))

if entrance_score >= 80 and percentage >= 75:
    print("\nAdmission Status: DIRECT ADMISSION")

elif category == "sc" or category == "st" or category == "obc":
    print("\nAdmission Status: ADMISSION WITH CATEGORY RELAXATION")

elif entrance_score >= 60 and entrance_score < 80 and extra_score >= 8:
    print("\nAdmission Status: WAITLIST")

else:
    print("\nAdmission Status: REJECT")