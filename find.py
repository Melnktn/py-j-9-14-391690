


from data import data


def find_product_find_by_p_id(product_id:int):
    kala=data.get(product_id)
    if kala is None:
        print("kala peyda nashod.")
    else:
        print(product_id,kala)