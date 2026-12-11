
# Matthew Cires
# CMP 131
# Weeks 13 and 14
# Lab 1
# Grocery List Manager
# Date: 12/11/2026

def main():

    groceries = []

    print("-----------------------------------")
    print("GROCERY LIST MANAGER")
    print("-----------------------------------")

    while True:

        print("\n1. Add an item")
        print("2. View the list")
        print("3. Remove an item")
        print("4. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            item = input("Enter the grocery item: ").strip()

            if item == "":
                print("Error: Item cannot be empty.")
            else:
                groceries.append(item)
                print(item, "was added to the grocery list.")

        elif choice == "2":

            if len(groceries) == 0:
                print("The grocery list is currently empty.")
            else:
                print("\nGROCERY LIST")

                for i in range(len(groceries)):
                    print(str(i + 1) + ".", groceries[i])

        elif choice == "3":

            if len(groceries) == 0:
                print("The grocery list is empty.")
                print("There are no items to remove.")
            else:
                print("\nGROCERY LIST")

                for i in range(len(groceries)):
                    print(str(i + 1) + ".", groceries[i])

                number = input("Enter the item number to remove: ")

                try:
                    number = int(number)

                    if 1 <= number <= len(groceries):
                        removed = groceries.pop(number - 1)
                        print(removed, "was removed from the grocery list.")
                    else:
                        print("Invalid item number.")

                except ValueError:
                    print("Error: Please enter a valid number.")

        elif choice == "4":
            print("\nThank you for using the Grocery List Manager.")
            break

        else:
            print("Invalid selection. Please enter 1 through 4.")


main()
