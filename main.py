import json


def load_inventory(FILE_NAME, inventory):
    try: 
        with open(FILE_NAME, 'r') as file:
            data = json.load(file)
        print("inventory.json found.")
        for item in data:
            inventory[item["id"]] = item
        print("Inventory loaded successfully.")
        return inventory
    
    except json.JSONDecodeError:
        print("invalid file!")


def display_product(inventory):
    print("-------------------------------------------------------------------")
    print("Current Inventory")
    for item in inventory.values():
        print(f"ID: {item["id"]}, Name: {item["name"]}, Price: ${item["price"]} Stock: {item["stock"]}")


def load_id(inventory):
    if len(inventory) == 0:
        return 1001
    elif len(inventory) > 0:
        id = []
        for item in inventory.values():
            id.append(item["id"])
        return max(id) + 1


def todict(id, name, price, stock):
    data = {}
    data["id"] = id
    data["name"] = name
    data["price"] = price
    data["stock"] = stock
    return data


def add_product(latest_id, inventory):
    while True:
        try:
            id = latest_id
            name = str(input("Enter Name: "))
            price = float(input("Enter price: "))
            stock = int(input("Enter Stock: "))
            data = todict(id, name, price, stock)
            inventory[id] = data
            break
        except ValueError:
            print("invalid input!, stock must be a number!")


def update_stock(inventory):
    if len(inventory) <= 0:
        print("Inventory is empty")
    
    if len(inventory) > 0: 
        while True:
            try:
                id = int(input("Enter ID: "))
                for item in inventory.values():
                    if id == item["id"]:
                        print("-----------------------------------------------------------")
                        print("Product Found:")
                        print(f"ID: {item["id"]}, Name: {item["name"]}, Price: ${item["price"]}, Stock: {item["stock"]}")
                        stock = int(input("Enter Stock: "))
                        item["stock"] = stock
                        print("Stock Updated successfully.")
                break

            except ValueError:
                print("invalid input! stock/id must be a number")


def search_product(inventory):
    if len(inventory) <= 0:
        print("Inventory is empty")

    elif len(inventory) > 0:
        while True:
            try:
                id = int(input("Enter ID: "))
                for item in inventory.values():
                    if id == item["id"]:
                        print("--------------------------------------------------------------------")
                        print("Product Found:")
                        print(f"ID: {item["id"]}, Name: {item["name"]}, Price: ${item["price"]}, Stock: {item["stock"]}")
                break

            except ValueError:
                print("invalid input! id must be a number")


def save_inventory(FILE_NAME, inventory): 
    print("Saving inventory...")
    data = []
    for item in inventory.values():
        data.append(item)
    with open(FILE_NAME, 'w') as file:
        json.dump(data, file, indent=4)
    print("Inventory saved successfully to inventory.json")


def quit(FILE_NAME, inventory):
    save_inventory(FILE_NAME, inventory)
    print("Thank you for using Inventory Management System.")
    print("Program terminated.")

    
def mainmenu():
    print("---------Menu-----------")
    print("1. Display product")
    print("2. Add product")
    print("3. Update stock")
    print("4. Search product")
    print("5. Save Inventory")
    print("6. Quit")


def main():
    print("========================================================================")
    print("INVENTORY MANAGEMENT SYSTEM")
    print("========================================================================")
    FILE_NAME = "inventory.json"
    inventory = {}
    load_inventory(FILE_NAME, inventory)

    mainmenu()
    while True:
        try:
            latest_id = load_id(inventory)
            print("-------------------------------------------------------------------")
            choice = int(input("choice: "))
            if choice == 1:
                display_product(inventory)
            elif choice == 2:
                add_product(latest_id, inventory)
            elif choice == 3:
                update_stock(inventory)
            elif choice == 4:
                search_product(inventory)
            elif choice == 5:
                save_inventory(FILE_NAME, inventory)
            elif choice == 6:
                quit(FILE_NAME, inventory)
                break
        except ValueError:
            print("invalid input! choice must be a number!")


main()