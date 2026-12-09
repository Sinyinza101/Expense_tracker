
items = []
def category_match(items):
    sorted_items = []
    categories = []

    for entry in items:
        for category in entry:
            if category not in categories:
                categories.append(category)

    for category in categories:
        organized_details = []
        for entry in items:
            for item,detail in entry.items():
                if category == item:
                    organized_details.append(detail)
        sorted_items.append({category:organized_details})
    return sorted_items
    
def display():
    values = category_match(items)
    for entry in values:
        for category,details in entry.items():
            print(f"category: {category} \ndetails: {details}\n")

def list_of_items(category,item,price):
    items.append({category:{"item":item,"price":price}})

def ask_text(prompt):
    while True:
        value = input(prompt)
        if value:
            return value
        print("invalid input")
    
def check_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("invalid input")

def get_expense():
    while True:
        category = ask_text("Enter category (or 'done' to finish):\n")
        if category.lower() == "done":
            break

        name = ask_text("item: ")
        price = check_int("price: ")
        list_of_items(category,name,price)

def main():
    get_expense()
    display()
main()