


from kharid import list_kharid


def jam_kol():
    return sum(item["mablagh"] for item in list_kharid)


def chap_resid():
    print("list kharid:")
    for item in list_kharid:
        print(item)
    print("jam kol (ba 10 darsad maliyat):",jam_kol())