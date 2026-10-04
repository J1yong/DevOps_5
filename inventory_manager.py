# import json


my_inventory = []



def add_product(def_add_status,def_ID):


    while True:
        print("\n")
        print("___________________________________________________________________________________________________________________________________")
        productname = input("Input a product name or quit: ")

        if productname == "quit":
            return def_add_status, def_ID, main()

        price = float(input("input a price for product: "))
        quantity = int(input("input a quantity for product: "))

        def_add_status.extend([{"ID": def_ID,
                                "productname": productname,
                                "price": price,
                                "quantity": quantity}])
        my_inventory.extend(def_add_status)
        print("\n")
        for item in def_add_status:
            print(f"ID: {item['ID']}, Product Name: {item['productname']}, Price: {item['price']}, Quantity: {item['quantity']}", "updated successfully to current inventory.")

        def_add_status = []

        def_ID += 1

        return def_add_status, def_ID

def update_stock():
    product_id = int(input("Enter product ID: "))
    for item in my_inventory:

        print()
        if item['ID'] == product_id:
            new_name = input("Enter new product name: ")
            new_price = float(input("Enter new price: "))
            new_quantity = int(input("Enter new quantity: "))
            item['productname'] = new_name
            item['price'] = new_price
            item['quantity'] = new_quantity
            print("Stock updated successfully.")
            return
    print("Product not found.")


def display_all():
    if not my_inventory:
        print("no product in inventory")
        return main()
    else:
        print("------------------------------------------------------------------------------------------------------------------------------------")
        print("current inventory")
        print("------------------------------------------------------------------------------------------------------------------------------------")
        for item in my_inventory:
            print(f"ID: {item['ID']}, Product Name: {item['productname']}, Price: {item['price']}, Quantity: {item['quantity']}")
        print("\n")
        

    

def search_inventory():
    print("search_inventory")


def save_inventory():
    print("save_inventory")


def main():
    add_status = []

    ID = 1000



    while True:
        print("-----------MENU-----------------------------------------------------------------------------------------------------------------------")
        print("1.Display all product")
        print("2.Add product")
        print("3.Update stock")
        print("4.Search inventory")
        print("5.Save inventory")
        print("6.Exit")

        iu_input = int(input("Select choice 1-6 or type 'quit' to quit:"))

        if iu_input == 1:
            display_all()

        elif iu_input ==2:
            add_status, ID = add_product(add_status,ID)





        elif iu_input ==3:
            update_stock()

        elif iu_input == 4:
            search_inventory()

        elif iu_input ==5:
            save_inventory()

        elif iu_input ==6:
            print("you have quited")
            return exit


        else:
            exit


main()