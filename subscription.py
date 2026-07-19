
monthly_usage = int(input("Enter Monthly Usage (Hours): "))
missed_payments = int(input("Enter Number of Missed Payments: "))
support_tickets = int(input("Enter Support Tickets Count: "))
satisfaction_score = int(input("Enter Satisfaction Score (1-10): "))

if monthly_usage >= 50 and satisfaction_score >= 8:
    print("\nPrediction: LIKELY RENEW")

elif monthly_usage < 20 and support_tickets >= 5:
    print("\nPrediction: HIGH CHURN RISK")

elif missed_payments > 2:
    print("\nPrediction: PAYMENT RISK")

else:
    print("\nPrediction: MODERATE RENEWAL PROBABILITY")