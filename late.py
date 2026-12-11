


from math import ceil 

resid=[]

def late_mohasebe (tedad_cafe_late:int , gheymate_late:int)-> list :
    """تابع

    Args:
        tedad_cafe_late (int): تعداد سفارش لته
        gheymate_late (int): قیمت لته

    """
    global resid

    mablagh = ceil(tedad_cafe_late*gheymate_late*1.1)
    resid.append("tedad:")
    resid.append(tedad_cafe_late)
    resid.append("late:350")
    resid.append("mablaghe ghable pardakht :")
    resid.append(mablagh)
    print(resid)
   


    