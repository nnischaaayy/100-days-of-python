#len(123)
#THis gives an error because the len function can only take in strings

print(len("abc"))
#this returns 3 as the number of characters in the string is 3

print(type("abc"))
print(type(123))
print(type(True))
print(type(3.14))

num = 7
print(float(num))

print("Number of letters in your name: " + str(len(input("Enter your name:"))))