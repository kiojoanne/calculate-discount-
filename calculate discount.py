# Function to calculate the final price after discount
def calculate_discount_price(original_price, discount_percent):
    # Apply discount only if it's 20% or higher
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * original_price
        final_price = original_price - discount_amount
        return final_price
    else:
        # No discount applied
        return original_price


# Prompt the user for input
original_price = float(input("Enter the original price of the item: "))
discount_percent = float(input("Enter the discount percentage: "))

# Calculate the final price using the function
final_price = calculate_discount_price(original_price, discount_percent)

# Output the result
if discount_percent >= 20:
    print(f"Final price after {discount_percent}% discount is: {final_price}")
else:
    print(f"No discount applied. The price remains: {final_price}")