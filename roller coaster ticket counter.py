print("Welcome to the roller coaster!")
height = int(input("What is your height in cm? "))
bill = 0
if height >= 120:
    print("You can ride the roller coaster!")
    age = int(input("What is your age? "))
    if age <= 12:
        bill = 5
        print("Please pay $5.")
    elif age >= 12 and age <= 18:
        bill = 7
        print("Please pay $7.")
    else:
        bill = 12
        print("Please pay $12.")
    if age >= 45 and age <= 55:
        bill = 0
        print("Your ticket is free!")
    photo = input("Do you want a photo taken? Y or N. ")
    if photo == "Y":
        print("Please pay an additional $3 for the photo.")
        total_ticket_price = bill + 3
        print(f"Your total ticket price is ${total_ticket_price}.")
    else:
        print(f"Your total ticket price is ${bill}.")

else:    
    print("Sorry, you have to grow taller before you can ride.")
    
