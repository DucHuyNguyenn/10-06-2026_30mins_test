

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


def add_item(inventory):
    print("--- NHAP HANG HOA MOI ___")
    id_value = input("Input ID Please do not empty value")
    if id_value =="":
        print("Not Empty")
        return None
    for item in inventory:
        if "G"+ id_value == item['id']:
            print("Is Duplicate")
            return None
    if int(id_value) < 0 or not id_value.isdigit():
        print("Value can be lowwer than 0 and have char")
        return None
    new_id = "G"+id_value
    name_value = input("Input name")
    if not name_value:
        print("Can not empty name: ")
        return None
    if not name_value.isalpha():
        print("Chi duoc moi chu thoi")
        return None
    new_name = name_value.lower().title()
    
    try:
        
        quantity_value = int(input("Input stock"))
    except TypeError:
        print("Khong duoc co chu nhap lai")
        return None
    if quantity_value < 0:
        print("can not be < 0")
        return None
    new_stock = quantity_value
    new_item = {'id' : new_id,'name' : new_name,'quantity':new_stock}
    return new_item

while True:
    print("--- Quan Ly Kho Hang ---")
    print("1. xem danh sach ton kho")
    print("2. them hang moi")
    print("3. cap nhat so luong")
    print("4. thoat")
    user_choice = input("Nhap lua chon")

    match user_choice:
        case '1':
            show_inventory(inventory) 
        case '2':
            while True:
                result = add_item(inventory)
                if result:
                    inventory.append(result)
                    break
            print("Them Thanh Cong")
            
        case '3':
            pass
        case '4':
            print("Out")
            break
        case _:
            print("Nhap cho dung")