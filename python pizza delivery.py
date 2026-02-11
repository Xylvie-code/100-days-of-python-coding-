print("Welcome to Python Pizza Delivery!")
size = input("What size pizza do you want? S, M, or L ")
add_pepperoni = input("Do you want pepperoni? Y or N ")
extra_cheese = input("Do you want extra cheese? Y or N ")
bill = 0
if size == "S":
    bill += 15
    print("Small is for $15")
elif size == "M":
    bill += 20
    print("Medium is for $20")
elif size == "L":
    bill += 25
    print("Large is for $25")
if add_pepperoni == "Y":
    if size == "S":
        bill += 2
        print("Pepperoni for small pizza is $2")
    else:
        bill += 3
        print("Pepperoni for medium or large pizza is $3")
if extra_cheese == "Y":
    bill += 1
    print("Extra cheese is $1")
print(f"Your final bill is: ${bill}")