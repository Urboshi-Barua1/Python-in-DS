items = []

while True:
    print("\n1. Add an item")
    print("2. Remove an item ")
    print("3. Display the list")
    print("4. Quit")
    
    selection = input("Enter your chosen option 1, 2, 3 or 4: ")
    
    if selection == "1":
        item = input("Enter item to add: ").capitalize()
        items.append(item)
        print(item, "added.")
    elif selection == "2":
        item = input("Enter item to remove: ").capitalize()
        if item in items:
            items.remove(item)
            print(item, "removed.")
        else:
            print(item, "not found.")
    elif selection == "3":
        print("Current list:", items)
    elif selection == "4":
        print("Quitting system...")
        break
    else:
        print("Invalid choice!")