defect_count = int(input("Enter Defect Count: "))
machine_temperature = float(input("Enter Machine Temperature (°C): "))
production_speed = int(input("Enter Production Speed (units/hour): "))
operator_experience = int(input("Enter Operator Experience (years): "))

if defect_count > 10:
    print("\nResult: REJECT BATCH")

elif machine_temperature > 80 and production_speed > 100:
    print("\nResult: RISK")

elif operator_experience < 2 and defect_count > 5:
    print("\nResult: WARNING")

else:
    print("\nResult: ACCEPT BATCH")