

from math import ceil

faktor_list = []

def chap_faktor():
    """چاپ جمع فاکتور و تخفیف"""
    print("*" * 30)
    print("mablaghe sefaresh shoma:")
    res_faktor = sum(faktor_list)
    print(res_faktor)
    if res_faktor > 250:
        print("5 darsad takhfif")
        print(res_faktor * 95 / 100)
    print("*" * 30)

def resid_esperso(tedad: int, mablagh_esperso=100):
    """محاسبه قیمت اسپرسو

    Args:
        tedad (int): تعداد اسپرسو
        mablagh_esperso (int, optional): قیمت اسپرسو. Defaults to 100.
    """
    mohasebe_esperso = ceil(tedad * mablagh_esperso * 110 / 100)
    faktor_list.append(mohasebe_esperso)
    chap_faktor()

def resid_mocha(tedad: int, mablagh_mocha=200):
    """محاسبه قیمت موکا

    Args:
        tedad (int): تعداد موکا
        mablagh_mocha (int, optional): قیمت موکا. Defaults to 200.
    """
    mohasebe_mocha = ceil(tedad * mablagh_mocha * 110 / 100)
    faktor_list.append(mohasebe_mocha)
    chap_faktor()

def resid_late(tedad: int, mablagh_late=180):
    """محاسبه قیمت لاته

    Args:
        tedad (int): تعداد لاته
        mablagh_late (int, optional): قیمت لاته. Defaults to 180.
    """
    mohasebe_late = ceil(tedad * mablagh_late * 110 / 100)
    faktor_list.append(mohasebe_late)
    chap_faktor()

def resid_cappuccino(tedad: int, mablagh_cappuccino=170):
    """محاسبه قیمت کاپوچینو

    Args:
        tedad (int): تعداد کاپوچینو
        mablagh_cappuccino (int, optional): قیمت کاپوچینو. Defaults to 170.
    """
    mohasebe_cappuccino = ceil(tedad * mablagh_cappuccino * 110 / 100)
    faktor_list.append(mohasebe_cappuccino)
    chap_faktor()

def resid_americano(tedad: int, mablagh_americano=130):
    """محاسبه قیمت آمریکانو

    Args:
        tedad (int): تعداد آمریکانو
        mablagh_americano (int, optional): قیمت آمریکانو. Defaults to 130.
    """
    mohasebe_americano = ceil(tedad * mablagh_americano * 110 / 100)
    faktor_list.append(mohasebe_americano)
    chap_faktor()

def resid_hot_chocolate(tedad: int, mablagh_hot_chocolate=190):
    """محاسبه قیمت هات چاکلت

    Args:
        tedad (int): تعداد هات چاکلت
        mablagh_hot_chocolate (int, optional): قیمت هات چاکلت. Defaults to 190.
    """
    mohasebe_hot_chocolate = ceil(tedad * mablagh_hot_chocolate * 110 / 100)
    faktor_list.append(mohasebe_hot_chocolate)
    chap_faktor()

def resid_chai(tedad: int, mablagh_chai=50):
    """محاسبه قیمت چای

    Args:
        tedad (int): تعداد چای
        mablagh_chai (int, optional): قیمت چای. Defaults to 50.
    """
    mohasebe_chai = ceil(tedad * mablagh_chai * 110 / 100)
    faktor_list.append(mohasebe_chai)
    chap_faktor()

def resid_damnoosh(tedad: int, mablagh_damnoosh=80):
    """محاسبه قیمت دمنوش

    Args:
        tedad (int): تعداد دمنوش
        mablagh_damnoosh (int, optional): قیمت دمنوش. Defaults to 80.
    """
    mohasebe_damnoosh = ceil(tedad * mablagh_damnoosh * 110 / 100)
    faktor_list.append(mohasebe_damnoosh)
    chap_faktor()

def resid_ice_coffee(tedad: int, mablagh_ice_coffee=180):
    """محاسبه قیمت آیس کافی

    Args:
        tedad (int): تعداد آیس کافی
        mablagh_ice_coffee (int, optional): قیمت آیس کافی. Defaults to 180.
    """
    mohasebe_ice_coffee = ceil(tedad * mablagh_ice_coffee * 110 / 100)
    faktor_list.append(mohasebe_ice_coffee)
    chap_faktor()

def resid_ice_mocha(tedad: int, mablagh_ice_mocha=220):
    """محاسبه قیمت آیس موکا

    Args:
        tedad (int): تعداد آیس موکا
        mablagh_ice_mocha (int, optional): قیمت آیس موکا. Defaults to 220.
    """
    mohasebe_ice_mocha = ceil(tedad * mablagh_ice_mocha * 110 / 100)
    faktor_list.append(mohasebe_ice_mocha)
    chap_faktor()

def resid_milkshake(tedad: int, mablagh_milkshake=230):
    """محاسبه قیمت میلک‌شیک

    Args:
        tedad (int): تعداد میلک‌شیک
        mablagh_milkshake (int, optional): قیمت میلک‌شیک. Defaults to 230.
    """
    mohasebe_milkshake = ceil(tedad * mablagh_milkshake * 110 / 100)
    faktor_list.append(mohasebe_milkshake)
    chap_faktor()

def resid_limonad(tedad: int, mablagh_limonad=140):
    """محاسبه قیمت لیموناد

    Args:tedad (int): تعداد لیموناد
        mablagh_limonad (int, optional): قیمت لیموناد. Defaults to 140.
    """
    mohasebe_limonad = ceil(tedad * mablagh_limonad * 110 / 100)
    faktor_list.append(mohasebe_limonad)
    chap_faktor()

def resid_ab_porteghal(tedad: int, mablagh_ab_porteghal=150):
    """محاسبه قیمت آب پرتقال

    Args:
        tedad (int): تعداد آب پرتقال
        mablagh_ab_porteghal (int, optional): قیمت آب پرتقال. Defaults to 150.
    """
    mohasebe_ab_porteghal = ceil(tedad * mablagh_ab_porteghal * 110 / 100)
    faktor_list.append(mohasebe_ab_porteghal)
    chap_faktor()

def resid_cheesecake(tedad: int, mablagh_cheesecake=160):
    """محاسبه قیمت چیزکیک

    Args:
        tedad (int): تعداد چیزکیک
        mablagh_cheesecake (int, optional): قیمت چیزکیک. Defaults to 160.
    """
    mohasebe_cheesecake = ceil(tedad * mablagh_cheesecake * 110 / 100)
    faktor_list.append(mohasebe_cheesecake)
    chap_faktor()

def resid_cake_shokolati(tedad: int, mablagh_cake_shokolati=130):
    """محاسبه قیمت کیک شکلاتی

    Args:
        tedad (int): تعداد کیک شکلاتی
        mablagh_cake_shokolati (int, optional): قیمت کیک شکلاتی. Defaults to 130.
    """
    mohasebe_cake_shokolati = ceil(tedad * mablagh_cake_shokolati * 110 / 100)
    faktor_list.append(mohasebe_cake_shokolati)
    chap_faktor()

def resid_chelo_koobide(tedad: int, mablagh_chelo_koobide=350):
    """محاسبه قیمت چلو کوبیده

    Args:
        tedad (int): تعداد چلو کوبیده
        mablagh_chelo_koobide (int, optional): قیمت چلو کوبیده. Defaults to 350.
    """
    mohasebe_chelo_koobide = ceil(tedad * mablagh_chelo_koobide * 110 / 100)
    faktor_list.append(mohasebe_chelo_koobide)
    chap_faktor()

def resid_chelo_joojeh(tedad: int, mablagh_chelo_joojeh=320):
    """محاسبه قیمت چلو جوجه

    Args:
        tedad (int): تعداد چلو جوجه
        mablagh_chelo_joojeh (int, optional): قیمت چلو جوجه. Defaults to 320.
    """
    mohasebe_chelo_joojeh = ceil(tedad * mablagh_chelo_joojeh * 110 / 100)
    faktor_list.append(mohasebe_chelo_joojeh)
    chap_faktor()

def resid_chelo_barg(tedad: int, mablagh_chelo_barg=550):
    """محاسبه قیمت چلو برگ

    Args:
        tedad (int): تعداد چلو برگ
        mablagh_chelo_barg (int, optional): قیمت چلو برگ. Defaults to 550.
    """
    mohasebe_chelo_barg = ceil(tedad * mablagh_chelo_barg * 110 / 100)
    faktor_list.append(mohasebe_chelo_barg)
    chap_faktor()

def resid_ghorme_sabzi(tedad: int, mablagh_ghorme_sabzi=250):
    """محاسبه قیمت قورمه سبزی

    Args:
        tedad (int): تعداد قورمه سبزی
        mablagh_ghorme_sabzi (int, optional): قیمت قورمه سبزی. Defaults to 250.
    """
    mohasebe_ghorme_sabzi = ceil(tedad * mablagh_ghorme_sabzi * 110 / 100)
    faktor_list.append(mohasebe_ghorme_sabzi)
    chap_faktor()

def resid_gheyme(tedad: int, mablagh_gheyme=240):
    """محاسبه قیمت قیمه

    Args:
        tedad (int): تعداد قیمه
        mablagh_gheyme (int, optional): قیمت قیمه. Defaults to 240.
    """
    mohasebe_gheyme = ceil(tedad * mablagh_gheyme * 110 / 100)
    faktor_list.append(mohasebe_gheyme)
    chap_faktor()

def resid_zereshk_polo(tedad: int, mablagh_zereshk_polo=280):
    """محاسبه قیمت زرشک پلو

    Args:
        tedad (int): تعداد زرشک پلو
        mablagh_zereshk_polo (int, optional): قیمت زرشک پلو. Defaults to 280.
    """
    mohasebe_zereshk_polo = ceil(tedad * mablagh_zereshk_polo * 110 / 100)
    faktor_list.append(mohasebe_zereshk_polo)
    chap_faktor()

def resid_pizza(tedad: int, mablagh_pizza=340):
    """محاسبه قیمت پیتزا

    Args:
        tedad (int): تعداد پیتزا
        mablagh_pizza (int, optional): قیمت پیتزا. Defaults to 340.
    """
    mohasebe_pizza = ceil(tedad * mablagh_pizza * 110 / 100)
    faktor_list.append(mohasebe_pizza)
    chap_faktor()

def resid_hamburger(tedad: int, mablagh_hamburger=220):
    """محاسبه قیمت همبرگر

    Args:
        tedad (int): تعداد همبرگر
        mablagh_hamburger (int, optional): قیمت همبرگر. Defaults to 220.
    """
    mohasebe_hamburger = ceil(tedad * mablagh_hamburger * 110 / 100)
    faktor_list.append(mohasebe_hamburger)
    chap_faktor()

def resid_pasta(tedad: int, mablagh_pasta=270):
    """محاسبه قیمت پاستا

    Args:
        tedad (int): تعداد پاستا
        mablagh_pasta (int, optional): قیمت پاستا. Defaults to 270.
    """
    mohasebe_pasta = ceil(tedad * mablagh_pasta * 110 / 100)
    faktor_list.append(mohasebe_pasta)
    chap_faktor()

def resid_salad(tedad: int, mablagh_salad=200):
    """محاسبه قیمت سالاد

    Args:
        tedad (int): تعداد سالاد
        mablagh_salad (int, optional): قیمت سالاد. Defaults to 200.
    """
    mohasebe_salad = ceil(tedad * mablagh_salad * 110 / 100)
    faktor_list.append(mohasebe_salad)
    chap_faktor()

def resid_soup(tedad: int, mablagh_soup=90):
    """محاسبه قیمت سوپ

    Args:
        tedad (int): تعداد سوپ
        mablagh_soup (int, optional): قیمت سوپ. Defaults to 90.
    """
    mohasebe_soup = ceil(tedad * mablagh_soup * 110 / 100)
    faktor_list.append(mohasebe_soup)
    chap_faktor()

def resid_sib_zamini(tedad: int, mablagh_sib_zamini=130):
    """محاسبه قیمت سیب زمینی

    Args:
        tedad (int): تعداد سیب زمینی
        mablagh_sib_zamini (int, optional): قیمت سیب زمینی. Defaults to 130.
    """
    mohasebe_sib_zamini = ceil(tedad * mablagh_sib_zamini * 110 / 100)
    faktor_list.append(mohasebe_sib_zamini)
    chap_faktor()

def resid_noshabe(tedad: int, mablagh_noshabe=40):
    """محاسبه قیمت نوشابه

    Args:
        tedad (int): تعداد نوشابه
        mablagh_noshabe (int, optional): قیمت نوشابه. Defaults to 40.
    """
    mohasebe_noshabe = ceil(tedad * mablagh_noshabe * 110 / 100)
    faktor_list.append(mohasebe_noshabe)
    chap_faktor()

def resid_doogh(tedad: int, mablagh_doogh=35):
    """محاسبه قیمت دوغ

    Args:
        tedad (int): تعداد دوغ
        mablagh_doogh (int, optional): قیمت دوغ. Defaults to 35.
    """
    mohasebe_doogh = ceil(tedad * mablagh_doogh * 110 / 100)
    faktor_list.append(mohasebe_doogh)
    chap_faktor()

def resid_ab_madani(tedad: int, mablagh_ab_madani=15):
    """محاسبه قیمت آب معدنی

    Args:
        tedad (int): تعداد آب معدنی
        mablagh_ab_madani (int, optional): قیمت آب معدنی. Defaults to 15.
    """
    mohasebe_ab_madani = ceil(tedad * mablagh_ab_madani * 110 / 100)
    faktor_list.append(mohasebe_ab_madani)
    chap_faktor()