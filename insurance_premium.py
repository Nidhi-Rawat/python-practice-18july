# Insurance Premium Decision

age = int(input("Enter Customer Age: "))
smoking = input("Smoking Habit (Yes/No): ").lower()
bmi = float(input("Enter BMI: "))
disease = input("Severe Pre-existing Disease (Yes/No): ").lower()

if disease == "yes" and age > 60:
    print("\nDecision : REJECT")

elif smoking == "yes" and age > 50:
    print("\nDecision : HIGH PREMIUM")

elif bmi > 25:
    print("\nDecision : MEDIUM PREMIUM")

elif age < 30 and smoking == "no" and bmi >= 18.5 and bmi <= 24.9 and disease == "no":
    print("\nDecision : LOW PREMIUM")

else:
    print("\nDecision : STANDARD PREMIUM")