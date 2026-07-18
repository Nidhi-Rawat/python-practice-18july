applicant_name = input("Enter the applicant's name: ")
applicant_age = int(input("Enter the applicant's age: "))
applicant_salary = int(input("Enter the applicant's salary: "))
applicant_work_experience = int(input("Enter the applicant's work experience in years: "))
applicant_credit_score = int(input("Enter the applicant's credit score: "))
applicant_existing_emi = int(input("Enter the applicant's existing EMI: "))


if applicant_age >= 21 and applicant_age <= 58:

    if applicant_salary >= 25000 and applicant_salary <= 39999:
        maximum_loan_eligibility = 200000

    elif applicant_salary >= 40000 and applicant_salary <= 59999:
        maximum_loan_eligibility = 500000

    elif applicant_salary >= 60000 and applicant_salary <= 99999:
        maximum_loan_eligibility = 1000000

    elif applicant_salary >= 100000:
        maximum_loan_eligibility = 1500000

    else:
        print("Applicant is not eligible because the salary is below ₹25,000.")
        exit()

   
    if applicant_work_experience >= 2:

        if applicant_credit_score >= 650:

           
            if applicant_existing_emi <= 0.4 * applicant_salary:
                print(f"The applicant {applicant_name} is eligible for a loan.")
                print(f"Maximum Loan Amount: ₹{maximum_loan_eligibility}")

            else:
                print(f"The applicant {applicant_name} is not eligible due to high existing EMI.")

        else:
            print(f"The applicant {applicant_name} is not eligible due to low credit score.")

    else:
        print(f"The applicant {applicant_name} is not eligible due to insufficient work experience.")

else:
    print(f"The applicant {applicant_name} is not eligible due to age.")