


from admin import panel_admin
from kharid import kharid
from resid import chap_resid, jam_kol

print("welcome...")
while True:
    menu=input("1.kharid  2.resid  3.admin  4.exit: ")
    match menu:
        case "1":
            kharid()
        case "2":
            chap_resid()
        case "3":
            panel_admin()
        case "4":
            print("jam kol:",jam_kol())
            break
        case _:
            print("something went wrong.")