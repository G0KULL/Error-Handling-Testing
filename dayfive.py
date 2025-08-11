inventory ={}

class InventoryError(Exception):
    pass

def add_items(name,quantity,price,category):
    try:
        if not isinstance(name,str) or not name.strip():
            raise InventoryError("Name is not string")
        if not isinstance(quantity,int) or quantity < 0:
            raise InventoryError('format is wrong or value less than zero')
        if not isinstance(price,int) or price < 0:
            raise InventoryError('format is wrong or value less than zero')
        if not isinstance(category,str) or not name.strip():
            raise InventoryError("category is not in string format")
        if name in inventory:
            print(f"{name} Already exist,updated quantity")
            inventory[name]['quantity']+=quantity
        else:
            inventory[name]={
                'quantity':quantity,
                'price':price,
                'category':category
            }
        print(f"{name} added/updated")
    except InventoryError as e:
        print("Error:{e}")

def remove_items(name):
    try:
        if name in inventory:
            del inventory[name]
            print(f"{name} deleted")
        else:
            print(f"{name} not found")
    except InventoryError as e:
        print(f"Error:{e}")

def update_items(name,quantity=None,price=None):
    try:
        if name in inventory:
            if quantity is not None:
                inventory[name]['quantity']= quantity
            if price is not None:
                inventory[name]['price']=price
            print(f"{name} updated")
        else:
            print(f"{name} not found")
    except InventoryError as e:
        print (f"Error:{e}")

def sortlist_():
    return list(inventory.items())


add_items('shorts',4,150,'Dress')
remove_items('shirt')
update_items('shorts',20,250)
for x,y in sortlist_():

    print(f"{x}:{y}")
