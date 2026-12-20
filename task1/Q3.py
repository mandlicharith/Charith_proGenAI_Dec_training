# Q3: Online Shopping Discount Eligibility

amount = float(input("Enter order amount (in Rs.): "))
membership = input("Are you a member? (yes/no): ").strip().lower()


is_valid = amount >= 0 and amount <= 100000

if not is_valid:
    print("Invalid order amount. Amount must be between 0 and 1,00,000.")
else:
    if amount >= 5000:
        discount_percent = 15
        status = "Eligible: 15% discount (order of Rs.5000 or more)"
    elif membership == "yes" and amount >= 2000:        
        discount_percent = 10
        status = "Eligible: 10% member discount"
    else:
        discount_percent = 0
        status = "Not eligible for any discount"
    discount_amount = amount * discount_percent / 100
    final_amount = amount - discount_amount
    print("Original amount :", amount)
    print("Discount amount :", discount_amount)
    print("Final payable   :", final_amount)
    print("Status          :", status)
