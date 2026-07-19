cart_value = float(input("Enter Cart Value: "))
customer_type = input("Enter Customer Type: ")
coupon = input("Enter Coupon Code: ").upper()
membership = input("Enter Membership Status (Premium/Regular): ").lower()

discount = 0
shipping = 100

if cart_value > 5000:
    discount = cart_value * 0.20

elif cart_value > 2000:
    discount = cart_value * 0.10

if membership == "premium":
    shipping = 0

coupon_discount = 0
if coupon == "SAVE100":
    coupon_discount = 100

final_amount = cart_value - discount - coupon_discount + shipping

print("\nDiscount:", discount)
print("Coupon Discount:", coupon_discount)
print("Shipping Charge:", shipping)
print("Final Payable Amount: ₹", final_amount)