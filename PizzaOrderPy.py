print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")

# Initialize the bill
Bill = 0

# Determine the base price based on size
if size == "S":
    Bill += 15
elif size == "M":
    Bill += 20
elif size == "L":
    Bill += 25
else:
    print("You have chosen an invalid size.")

# Add cost for pepperoni
if pepperoni == "Y":
    if size == "S":
        Bill += 2
    else:
        Bill += 3

# Add cost for extra cheese
if extra_cheese == "Y":
    Bill += 1

# Print the final bill
print(f"Your final bill is: ${Bill}.")
