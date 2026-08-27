print("***Online Shopping Cart***")
print()

cart = []
items = ((101, "Chips", 20.00),
         (102, "Icecream", 50.00),
         (103, "Pizza", 200.50),
         (104, "Burger", 80.00))

while True:
    print("****MENU****")
    print("1. View available products")
    print("2. Add items to your cart")
    print("3. Remove items from your cart")
    print("4. View Cart")
    print("5. Checkout")
    print("6. EXIT \n")

    choice = int(input("Enter your choice: \n"))

    if choice == 1:
        print("------------AVAILABLE PRODUCTS------------")
        print()
        for i in range(len(items)):
            print("Item ID: ", items[i][0],"Name: ", items[i][1], " Price: ", items[i][2], "\n")

    elif choice == 2:        
        for i in range(len(items)):
            print(i+1, ". ", items[i][1], "Price: ", items[i][2])

        num = int(input("\nEnter Item Number to add: "))

        if num >= 1 and num <= len(items):
            cart.append(items[num - 1])
            print(items[num-1], "added successfully!\n")

        else:
            print("Invalid Item number\n")

    elif choice == 3:
        print("------------CART ITEMS------------\n\n")
        

        for i in range(len(cart)):
            print(i+1," - ", cart[i])

        num = int(input("\nEnter item number to remove: "))

        if num >= 1 and num <= len(cart):
            remove = cart.pop(num-1)
            print("Removed item: ", remove[0], "\n")

        else:
            print("Invalid Item number\n")

    elif choice == 4:
        print("*************CART*************\n")
        if len(cart) == 0:
            print("Cart is empty\n")

        else:
            for i in range(len(cart)):
                print(i+1,":", cart[i])

    elif choice == 5:
        print("------------CHECKOUT------------\n")
        print("*************CART*************\n")
        if len(cart) == 0:
            print("Cart is empty\n")
        
        else:
            for i in range(len(cart)):
                print(i+1,":", cart[i])

            total = 0
            for i in range(len(cart)):
                total += cart[i][2]

            print("Total amount = ", total, "\n")
            ch = input("Do you want to proceed? : yes/no - ")

            if ch == "yes":
                print("Order Confirmed\n")
                cart.clear()

            elif ch == "no":
                print("Order cancelled\n")

    elif choice == 6:
        print("Exiting\n")
        break

    else:
        print("Invalid Option\n")
        


