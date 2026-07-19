age = int(input("Enter Patient Age: "))
oxygen = int(input("Enter Oxygen Level (%): "))
heart_rate = int(input("Enter Heart Rate (bpm): "))
symptom = input("Enter Symptom Severity (Mild/Moderate/Severe): ").lower()

if oxygen < 90:
    print("\nPriority: EMERGENCY")

elif age >= 60 and symptom == "severe":
    print("\nPriority: HIGH PRIORITY")

elif symptom == "mild":
    print("\nPriority: GENERAL QUEUE")

else:
    print("\nPriority: MEDIUM PRIORITY")