principle=int(input("Enter the principle amount:"))
rate=int(input("Enter the rate of interest:"))
time=int(input("Enter the time in years:"))
simple_interest=(principle*rate*time)/100
print(f"The simple interest is: {simple_interest}")
compound_interest=principle*(1+(rate/100))**time-principle
print(f"The compound interest is: {compound_interest}")