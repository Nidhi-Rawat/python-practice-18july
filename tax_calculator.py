# Income Tax Calculator

income = float(input("Enter Annual Income: "))
age = int(input("Enter Age: "))
investment = float(input("Enter Investment Amount: "))

if age >= 60:
    income = income - 50000

income = income - investment

if income < 0:
    income = 0


if income < 500000:
    tax = 0

elif income <= 1000000:
    tax = income * 0.10

elif income <= 2000000:
    tax = income * 0.20

else:
    tax = income * 0.30

print("\nTaxable Income = ₹", income)
print("Tax Amount = ₹", tax)