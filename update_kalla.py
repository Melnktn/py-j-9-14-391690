


from data import data
from vorodi import get_int, get_daste


def update_tamam_kalla(product_id:int):
    if product_id not in data:
        print("kala peyda nashod.")
        return
    print("ghabl:",data[product_id])
    esm=input("name jadid:")
    daste=get_daste()
    if daste is None:
        return
    price=get_int("gheymat jadid:")
    data[product_id].update({"name":esm,"daste":daste,"price":price})
    print("bad:",data[product_id])