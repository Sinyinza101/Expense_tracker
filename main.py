
items = []
def display():
    for entry in items:
        for category,details in entry.items():
            print(f"category: {category}| item: {details['item']}| price: {details['price']}")

def list_of_items(category,item,price):
    items.append({category:{"item":item,"price":price}})

def ask_text(prompt):
    while True:
        value = input(prompt)
        if value:
            return value
        return print("invalid input")
    
def check_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("invalid input")

def get_expense():
    while True:
        category = ask_text("Enter category (or 'done' to finish):")
        if category.lower() == "done":
            break

        name = ask_text("item: ")
        price = check_int("price")
        list_of_items(category,name,price)

def main():
    get_expense()
    display()
main()