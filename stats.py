inventory =[]
def calculate_stats():
    if len(inventory) ==0:
        print("inventory empty")
        return
    total_quantity = 0
    total_price = 0
    for product in inventory:
        total_quantity += int(product["quantity"])
        total_price += float(product["price"])
        total_of_products = total_price * total_quantity

    print("total products: ",len(inventory))
    print("total quantity: ", total_quantity)
    print("total price: ",total_price)
    print("total: ", total_of_products)

    most_expensive = inventory[0]

    for product in inventory:
        if product["price"] > most_expensive["price"]:
            most_expensive = product

    print("most expensive product:", most_expensive["name"])
    print("price:", most_expensive["price"])

    most_quantity = inventory[0]

    for product in inventory:
      if product["quantity"] > most_quantity["quantity"]:
        most_quantity = product

    print("product with most quantity:", most_quantity["name"])
    print("quantity:", most_quantity["quantity"]) 