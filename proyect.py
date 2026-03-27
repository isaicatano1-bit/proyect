from stats import calculate_stats
from sells import sell
its_ok = True
products = []
inventory =[]
sales_history = []


def add_product():
    name = input("enter name of product: ").lower()
    while its_ok:
        try:
            quantity = int(input("enter the quantity of product : "))
            if quantity <=0:
                print("ERROR. enter a valid number")
            else:
                break
        except ValueError:
            print("not enter a character")
    while its_ok:
        try:
            price = float(input("enter the price of product: "))
            if price <=0:
                print("ERROR. enter a valid number")
            else:
                 break
        except ValueError:
            print("not enter a character")
    
    product ={
        "name" : name,
        "quantity" : quantity,
        "price" : price
    }
    inventory.append(product)
    return



#explain sells

def show_inventory():
    if len(inventory) == 0:
        print("inventory empty")
        return

    for product in inventory:
        print("Name:", product["name"])
        print("Price:", product["price"])
        print("Quantity:", product["quantity"])
        print("----------------")

def total_sales():
    total = 0

    for sale in sales_history:
        total += sale["total"]

    print("total money from sales:", total)

#explain sells
def record():
    if len(sales_history) == 0:
        print("no sales yet")
    else:
        for sale in sales_history:
            print("product:", sale["name"])
            print("quantity:", sale["quantity"])
            print("total:", sale["total"])
            print("------")




def update_product():
    name = input("enter product name to update: ").lower()

    for product in inventory:
        if product["name"] == name:

            while its_ok:
                try:
                    new_quantity = int(input("enter new quantity: "))
                    if new_quantity < 0:
                        print("ERROR. invalid number")
                    else:
                        product["quantity"] += new_quantity
                        print("product updated")
                        return
                except ValueError:
                    print("not a number")

    print("product not found")



    

#menu
while its_ok:
    print("-----------------------------------------")
    print("WELCOME TO THE MENU")
    print("")
    print("-----------------------------------------")
    print("1. add product")
    print("2. sell")
    print("3. stats")
    print("4. update product")
    print("5. record")
    print("6. show inventory")
    print("7. exit")
    option = input("enter a option: ")
    print("")


    if option == "1":
        add_product()
    elif option == "2":
        sell()
    elif option == "3":
        calculate_stats()
    elif option == "4":
        update_product()
    elif option =="5":
        record()
    elif option == "6":
        show_inventory()
    elif option == "7":
        print("welcome soon")
        break
    else:
        print("ERROR. enter a valid option")