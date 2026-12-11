

from math import ceil 

resid=[]


def ice_caramelmak_mohasebe(tedad_ice_caramelmak:int , gheymate_ice_caramelmak:int) -> list:
    """تابع

    Args:
        tedad_ice_caramelmak (int):تعداد سفارش ایس کارامل ماکیاتو
        gheymate_ice_caramelmak (int): قیمت ایس کارامل ماکیاتو
    """
    global resid

    mablagh=ceil(tedad_ice_caramelmak*gheymate_ice_caramelmak*1.1)
    resid.append ("tedad:")
    resid.append(tedad_ice_caramelmak)
    resid.append("ice_caramelmak : 400")
    resid.append("mablaghe ghable pardakht :")
    resid.append(mablagh)
    print(resid)

    
    