import shopping_utils

price = int(input("Price:"))
qun = int(input("Quantity:"))

subtotal = shopping_utils.calculate_subtotal(price,qun)

dis_amt = shopping_utils.calculate_discount(subtotal)

final = shopping_utils.calculate_final_amount(subtotal,dis_amt)

print(shopping_utils.display_bill(subtotal,dis_amt,final))