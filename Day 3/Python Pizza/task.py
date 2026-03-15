print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")

bill = 0
if size == "S":
    bill += 15
elif size == "M":
    bill += 20
elif size == "L":
    bill += 25
else: print("You have chose an invalid value")

if pepperoni == "Y":
    bill += 2 if size == "Y" else 3

bill += 1 if extra_cheese == "Y" else 0

print(f"Your final bill is: ${bill}.")