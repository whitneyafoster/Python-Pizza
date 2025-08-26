print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")

price = 0
# What size pizza do they want? Work out how much they need to pay based on size choice.
if size == "S":
    price = 15
elif size == "M":
    price = 20
elif size == "L":
    price = 25

print("A " + size + " pizza would be $" + str(price))

pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
if pepperoni == "Y" and size == "S":
    pepperoni_price = 2
elif pepperoni == "Y" and size == "M" or pepperoni == "Y" and size == "L":
    pepperoni_price = 3
else: pepperoni_price = 0

extra_cheese = input("Do you want extra cheese? Y or N: ")
if extra_cheese == "Y":
    cheese_price =  1
else: cheese_price = 0

print("Your final bill is: $" + str(price + cheese_price + pepperoni_price))
