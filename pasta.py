


from math import ceil 

resid=[]

def pasta_mohasebe (tedad_pasta:int , gheymate_pasta:int)-> list :
    """تابع

    Args:
        tedad_pasta (int): تعداد سفارش پارستا
        gheymate_pasta (int): قیمت پاستا

    """

    global resid
        
    mablagh=ceil(tedad_pasta*gheymate_pasta*1.1)
    resid.append ("tedad:")
    resid.append(tedad_pasta)
    resid.append("pasta : 995")
    resid.append("mablaghe ghable pardakht :")
    resid.append(mablagh)
    print(resid)


