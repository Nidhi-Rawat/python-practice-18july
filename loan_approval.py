applicant_name = input("Enter Applicant Name: ")
monthly_salary = int(input("Enter Monthly Salary: "))
credit_score = int(input("Enter Credit Score: "))
existing_loan = int(input("Enter Existing Loan Amount: "))
employment_type = input("Enter Employment Type (Salaried/Self-Employed): ")

if monthly_salary > 80000 and credit_score > 750 and existing_loan < 20000:
    print("\nApplicant Name:", applicant_name)
    print("Loan Status: Approved Immediately")

elif monthly_salary > 50000 and credit_score > 650:
    print("\nApplicant Name:", applicant_name)
    print("Loan Status: Approved with Caution")

elif credit_score < 600:
    print("\nApplicant Name:", applicant_name)
    print("Loan Status: Rejected")
    print("Reason: Credit Score is below 600")

else:
    print("\nApplicant Name:", applicant_name)
    print("Loan Status: Manual Review Required")