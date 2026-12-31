


from math import ceil

from data import data, models, colors, size_lebas, size_kodak, size_kafsh
from show_kalla import show
from vorodi import get_int, get_daste, entekhab

list_kharid=[]


def kharid():
    daste=get_daste()
    if daste is None:
        return
    show(daste)
    p_id=get_int("id kala:")
    if p_id not in data or data[p_id]["daste"]!=daste:
        print("in kala dar in daste nist.")
        return

    model=entekhab(models,"model:")
    if model is None:
        return

    if daste=="kodak":
        sizes=size_kodak
    elif daste=="kafsh":
        sizes=size_kafsh
    else:
        sizes=size_lebas
    size=entekhab(sizes,"size:")
    if size is None:
        return

    rang=entekhab(colors,"rang:")
    if rang is None:
        return

    tedad=get_int("tedad:")
    # 10 darsad maliyat (ba adad sahih, bedone khataye ashari)
    mablagh=ceil(data[p_id]["price"]*tedad*110/100)

    list_kharid.append({"name":data[p_id]["name"],"model":model,"size":size,
                        "rang":rang,"tedad":tedad,"mablagh":mablagh})
    print("be list kharid ezafe shod:",list_kharid[-1])