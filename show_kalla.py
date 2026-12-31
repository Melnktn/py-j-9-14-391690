


from data import data


def show(daste=None):
    # age daste bedim faghat hamon daste ra neshan midahad
    for p_id,kala in data.items():
        if daste is None or kala["daste"]==daste:
            print(f'id:{p_id}  name:{kala["name"]}  daste:{kala["daste"]}  gheymat:{kala["price"]}')