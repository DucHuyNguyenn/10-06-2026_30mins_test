inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]


def show_inventory(inventory):
    if not len(inventory):
        print("Empty list")
        return None
    print("--- DANH SACH HANG TON KHO ---")
    print(f"{'ID':<5} | {'Name':<20} | {'Stock':<10}") 
    print("-"*50)
    for item in inventory:
        print(f"{item['id']:<5} | {item['name']:<20} | {item['quantity']:<10}")
    print("-"*50)

show_inventory(inventory) 