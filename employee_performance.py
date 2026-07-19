employee_name = input("Enter Employee Name: ")
employee_rating = int(input("Enter Employee Rating (1-5): "))
years_of_experience = int(input("Enter Years of Experience: "))
project_delivery = input("Enter Project Delivery Status (on time/delayed): ").lower()

if employee_rating == 5 and years_of_experience > 10 and project_delivery == "on time":
    bonus = 30
    print("\nEmployee Name:", employee_name)
    print("Bonus Awarded:", bonus, "%")

elif employee_rating == 4 and years_of_experience > 7:
    bonus = 20
    print("\nEmployee Name:", employee_name)
    print("Bonus Awarded:", bonus, "%")

elif employee_rating == 3 and project_delivery == "delayed":
    bonus = 5
    print("\nEmployee Name:", employee_name)
    print("Bonus Awarded:", bonus, "%")

else:
    print("\nEmployee Name:", employee_name)
    print("Bonus Awarded: No Bonus")