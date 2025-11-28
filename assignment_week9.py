# Variant Specifications: Write a function that parses a multi-line string representing a restaurant bill
# to calculate the final amount to be charged to a credit card. The bill includes food items, a tip percentage, and a voucher deduction.

# Bill String Format:

# Food lines format: "Dish # Quantity @ $Price" (Note the separators used).
# Tip line format: "TIP: Percentage%"
# Voucher line format: "VOUCHER: $Amount"
# Write a function calculate_bill(bill_text) to return the final cost.

# Calculation Logic:

# Subtotal: Sum of Quantity * Price for all food lines.
# Voucher Deduction: Subtract the voucher amount from the subtotal.
# Tip Application: The tip percentage is applied to the amount after the voucher is subtracted.
# Grand Total: (Subtotal - Voucher) * (1 + Tip Rate)
# Requirements:

# Accept one argument bill_text (multi-line string).
# Use .split('\n') to process lines.
# Parse lines to identify food, tip, and vouchers.
# Perform the math as described.
# Return the total as a string formatted with a dollar sign and two decimals (e.g., "$45.00").
# Testing Inputs:

# # Test Case 1: Standard bill
# bill1 = """Burger # 2 @ $12.50
# Fries # 2 @ $4.00
# TIP: 15%
# VOUCHER: $5.00"""
# print(calculate_bill(bill1))

# # Test Case 2: No voucher
# bill2 = """Steak # 1 @ $30.00
# Wine # 1 @ $10.00
# TIP: 20%"""
# print(calculate_bill(bill2))

# # Test Case 3: Voucher, no tip
# bill3 = """Pizza # 1 @ $18.00
# Soda # 2 @ $2.50
# VOUCHER: $3.00
# TIP: 0%"""
# print(calculate_bill(bill3))
# Expected Output:

# $32.20
# $48.00
# $20.00
def calculate_bill(bill_text):
    bill_text = bill_text.split('\n')
    subtotal = 0
    tip_rate = 0
    voucher_amount = 0
    for i in range(len(bill_text)):
        line = bill_text[i]
        parts = line.split()
        if len(parts) >= 4 and parts[3] == "@":
            quantity = int(parts[2])
            price_str = parts[4].replace("$", "")
            price = float(price_str)
            subtotal += price * quantity
        elif parts[0] == "VOUCHER:":
            voucher_str = parts[1].replace("$", "")
            voucher_amount = float(voucher_str)
        elif parts[0] == "TIP:":
            tip_str = parts[1].replace("%", "")
            tip_rate = float(tip_str) / 100
    final_amount = (subtotal - voucher_amount) * (1 + tip_rate)
    return f"${final_amount:.2f}"
        
bill1 = """Burger # 2 @ $12.50
Fries # 2 @ $4.00
TIP: 15%
VOUCHER: $5.00"""
print(calculate_bill(bill1))
bill2 = """Steak # 1 @ $30.00
Wine # 1 @ $10.00
TIP: 20%"""
print(calculate_bill(bill2))
bill3 = """Pizza # 1 @ $18.00
Soda # 2 @ $2.50
VOUCHER: $3.00
TIP: 0%"""
print(calculate_bill(bill3))