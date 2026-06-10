inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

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
    result = add_item(inventory)
    if result:
        
        inventory.append(result)
        break

print(result)
