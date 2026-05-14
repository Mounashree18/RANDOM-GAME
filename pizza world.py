print("HELLO WELCOME PIZZA WORLD ")
print("menu")
print("1.small pizza")
print("2.medium pizza")
print("3.large pizza")
print("spical pizza with addition")
print("4.small with peppperonni pizza")
print("5.medium with peppperonni pizza")
print("6.large with peppperonni pizza")
print("7.small with chesses pizza")
print("8 medium with chesses pizza")
print("9.large with chesses pizza")
pizza=str(input("which pizza you want to order:" ))
small_pizza=100
medium_pizza=200
large_pizza=300
bill=0
if pizza == "small":
    bill = 100
    add = input("Do you want to add pepperoni or cheese? ").lower()
    if add == "pepperoni":
        bill += 30
    elif add== "cheese":
        bill += 20
    else:
        print("No extra toppings added.")
    print("Total bill:", bill, "Rs")
elif pizza == "medium":
    bill = 200
    add= input("Do you want to add pepperoni or cheese? ").lower()

    if add== "pepperoni":
        bill += 30
    elif add== "cheese":
        bill += 20
    else:
        print("No extra toppings added.")

    print("Total bill:", bill, "Rs")
elif pizza == "large":
    bill = 300
    add = input("Do you want to add pepperoni or cheese? ").lower()

    if add == "pepperoni":
        bill += 30
    elif add == "cheese":
        bill += 20
    else:
        print("No extra toppings added.")

    print("Total bill:", bill, "Rs")
else:
   print("sorry , only above menu is served")

if bill>0:
 print("thank you for ordering \n vist again")