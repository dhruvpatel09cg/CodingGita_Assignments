def calculate_subtotal(price, quantity):
    return price*quantity

def calculate_discount(subtotal):
    return subtotal*0.1

def calculate_final_amount(subtotal, discount):
    return subtotal-discount

def display_bill(subtotal, discount, final_amount):
    return subtotal, discount, final_amount