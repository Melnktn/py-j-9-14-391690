


from data import data


def ezafe_kardan_kalla(product_id:int,esm:str,daste:str,price:int):
    if product_id in data:
        print("in id ghablan sabt shode.")
        return
    data.update({product_id:{"name":esm,"daste":daste,"price":price}})
    print("kala ezafe shod:",data[product_id])