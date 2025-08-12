def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)  # Calculate the discount amount.
        final_price = price - discount_amount   # Subtract the discount from the original price.
        return final_price
    else:
        return price  # If the discount is less than 20%, return the original price.

# Test the function with some examples
print(calculate_discount(100, 25))  # Should apply 25% discount → 75.0
print(calculate_discount(100, 15))  # Should return original price → 100
print(calculate_discount(200, 20))  # Should apply 20% discount → 160.0