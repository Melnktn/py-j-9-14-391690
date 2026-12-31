


from data import data


def hazf(product_id:int):
    res=data.pop(product_id,None)
    if res is None:
        print("kala peyda nashod.")
    else:
        print("hazf shod:",res)