compute_hours = int(input("Enter Compute Hours: "))
storage = float(input("Enter Storage Used (GB): "))
plan = input("Enter Support Plan (Basic/Premium/Enterprise): ").lower()

compute_cost = compute_hours * 10
storage_cost = storage * 5

if plan == "basic":
    support_fee = 500
    total_bill = compute_cost + storage_cost + support_fee

elif plan == "premium":
    support_fee = 1000
    compute_cost = compute_cost - (compute_cost * 0.20)
    total_bill = compute_cost + storage_cost + support_fee

elif plan == "enterprise":
    support_fee = 1500
    storage_cost = storage_cost - (storage_cost * 0.25)
    total_bill = compute_cost + storage_cost + support_fee

else:
    print("Invalid Support Plan")
    exit()

print("\nCompute Cost = ₹", compute_cost)
print("Storage Cost = ₹", storage_cost)
print("Support Fee = ₹", support_fee)
print("Final Bill = ₹", total_bill)