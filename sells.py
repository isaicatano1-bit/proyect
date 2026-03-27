
def sell():
   inventory =[]
   its_ok = True
   sales_history = []
   name = input("name of product to buy: ")
   while its_ok:
        try:
            quantity = int(input("quantity of product: "))
            if quantity <= 0:
                print("quantity must be greater than 0")
            else:
                break
        except ValueError:
            print("enter a valid number")
       
   for product in inventory:
        if product["name"] == name:

            if product["quantity"] >= quantity:
                total = product["price"] * quantity
                product["quantity"] -= quantity
                sale = {
                    "name": name,
                    "quantity": quantity,
                    "total": total
                }

                sales_history.append(sale)

                print("sale completed")
                print("total to pay:", total)
                print("remaining stock:", product["quantity"])
                return
            
            else:
                print("not enough stock")
                return

   print("product not found")