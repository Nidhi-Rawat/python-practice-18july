
test_coverage = int(input("Enter Test Coverage Percentage: "))
security_scan = input("Enter Security Scan Status (Pass/Fail): ").lower()
code_review = input("Enter Code Review Status (Approved/Pending): ").lower()
environment = input("Enter Environment (Production/Staging/Development): ").lower()

if security_scan == "fail":
    print("\nDeployment Status: REJECTED")

elif (environment == "production"
      and test_coverage >= 80
      and security_scan == "pass"
      and code_review == "approved"):
    print("\nDeployment Status: PRODUCTION DEPLOYMENT APPROVED")

elif environment == "staging":
    print("\nDeployment Status: STAGING DEPLOYMENT APPROVED WITH WARNING")

elif environment == "development" and code_review == "pending":
    print("\nDeployment Status: CONDITIONAL APPROVAL")

else:
    print("\nDeployment Status: DEPLOYMENT NOT APPROVED")