# import json


my_inventory = []



def add_product(def_add_status,def_ID):


    while True:
        productname = input("Input a product name or quit: ")

        if productname == "quit":
            return def_add_status, def_ID, main()

        price = float(input("input a price for product: "))
        quantity = int(input("input a quantity for product: "))

        def_add_status.extend([{"ID": def_ID, "productname": productname, "price": price, "quantity": quantity}])

        def_ID += 1

        return def_add_status, def_ID

def update_stock(def_add_status):
    my_inventory.extend(def_add_status)
    def_add_status = []
    return my_inventory, def_add_status

def display_all():
    if not my_inventory:
        print("no product in inventory")
        return main()
    else:
        print(my_inventory)

    

def search_inventory():
    print("search_inventory")


def save_inventory():
    print("save_inventory")


def main():
    add_status = []

    ID = 1000



    while True:
        print("-----------MENU------------")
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
            print(add_status)



        elif iu_input ==3:
            my_inventory1, add_status = update_stock(add_status)
            print(my_inventory1, "updated successfully to inventory.")

        elif iu_input == 4:
            search_inventory()

        elif iu_input ==5:
            save_inventory()

        elif iu_input ==6:
            return 'quit'


        else:
            exit


main()