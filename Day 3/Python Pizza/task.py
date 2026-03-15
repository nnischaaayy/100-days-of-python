print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")

final_bill = 0
small_price, medium_price, large_price = 15, 20, 25
if pepperoni == "Y":
    if size == "S":
        final_bill = small_price + 2
    else:
        if size =="M":
            final_bill = medium_price +3
        elif size == "L":
            final_bill = large_price + 3
if extra_cheese == "Y":
    final_bill += 1
print("Your final bill is:", final_bill)