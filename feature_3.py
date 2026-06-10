inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]


def update_stock(inventory):
    name = input("Nhap ID de tim")
    for index,item in enumerate(inventory,start=1):
        if name == item['id']:
            try:
                quantity = int(input)
            except TypeError:
                
print(update_stock(inventory))