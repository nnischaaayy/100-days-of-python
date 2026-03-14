print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm?"))

if height >= 120:
    age = int(input("What is your age:"))
    if age <= 12:
        print("Please pay 100 INR")
    elif age <= 18:
        print("Please pay 150 INR")
    else:
        print("Please pay 200 INR")
else:
    print("Sorry you gotta grow tall ;-;")