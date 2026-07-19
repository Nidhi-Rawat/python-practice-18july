issue_severity = input("Enter Issue Severity (Critical/Medium/Low): ").lower()
department = input("Enter Department: ")
business_impact = input("Enter Business Impact (High/Medium/Low): ").lower()
vip_user = input("Is the User VIP? (Yes/No): ").lower()

if issue_severity == "critical" and vip_user == "yes":
    print("\nTicket Priority: P1")

elif issue_severity == "critical" and business_impact == "high":
    print("\nTicket Priority: P1")

elif issue_severity == "medium":
    print("\nTicket Priority: P3")

elif issue_severity == "low":
    print("\nTicket Priority: P4")

else:
    print("\nTicket Priority: P2")