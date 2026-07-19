
power = float(input("Enter Total Power Consumption (kW): "))
cooling = float(input("Enter Cooling Efficiency (%): "))
rack_load = float(input("Enter Rack Load Percentage (%): "))

if power > 1000 and cooling < 60:
    print("\nStatus : CRITICAL")

elif rack_load > 85:
    print("\nStatus : WARNING")

elif cooling >= 80 and rack_load <= 70:
    print("\nStatus : NORMAL")

else:
    print("\nStatus : MODERATE RISK")