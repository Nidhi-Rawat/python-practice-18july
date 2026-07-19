amount = float(input("Enter Transaction Amount: "))
location = input("Location Mismatch (Yes/No): ").lower()
login_time = input("Unusual Login Time (Yes/No): ").lower()
account_age = int(input("Enter Account Age (Months): "))

if amount > 100000 and location == "yes":
    print("\nResult : FRAUD ALERT")

elif account_age < 6 and login_time == "yes":
    print("\nResult : RISK ALERT")

elif amount >= 50000 and amount <= 100000 and location == "yes" and login_time == "yes":
    print("\nResult : REVIEW")

else:
    print("\nResult : APPROVE TRANSACTION")