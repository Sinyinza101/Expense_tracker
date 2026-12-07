
items = []
def display():
    for entry in items:
        for category,details in entry.items():
            print(f"category: {category}| item: {details['item']}| price: {details['price']}")

def list_of_items(category,item,price):
    items.append({category:{"item":item,"price":price}})

def get_expense():
    category = input("category: ")
    name = input("item: ")
    price = int(input("cost: "))
    list_of_items(category,name,price)

def main():
    get_expense()
    display()
main()