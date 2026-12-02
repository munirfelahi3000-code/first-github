# restaurant_bill_calculator

set_menu_price = float(input("please enter price:"))

print("set_menu_price:", set_menu_price)

quantity = int(input('please enter quantity:'))

print("quantity:", quantity)

subtotal = set_menu_price * quantity

print("subtotal:", subtotal)

vat= subtotal*0.05

print("vat:", vat)

service_charge = subtotal * 0.10

print("service_charge:", service_charge)

total_bill = subtotal + vat + service_charge

print("total_bill:", total_bill)
