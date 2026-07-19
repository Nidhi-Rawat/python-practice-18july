# Server Health Monitoring Decision

cpu = int(input("Enter CPU Usage (%): "))
memory = int(input("Enter Memory Usage (%): "))
disk = int(input("Enter Disk Usage (%): "))
latency = int(input("Enter Network Latency (ms): "))

if cpu > 90 and memory > 85:
    print("\nStatus : CRITICAL ALERT")

elif disk > 95:
    print("\nStatus : STORAGE CRITICAL")

elif latency > 200:
    print("\nStatus : NETWORK ISSUE")

elif cpu <= 70 and memory <= 70 and disk <= 80 and latency <= 200:
    print("\nStatus : HEALTHY")

else:
    print("\nStatus : WARNING")