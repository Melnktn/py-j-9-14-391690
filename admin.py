

from add_product import ezafe_kardan_kalla
from find import find_product_find_by_p_id
from show_kalla import show
from update_kalla import update_tamam_kalla
from deletete import hazf
from vorodi import get_int, get_daste

admins={"admin":"1234"}


def login():
    for i in range(3):
        username=input("username:")
        password=input("password:")
        if username in admins and admins[username]==password:
            return True
        print("username ya password eshtebah ast.")
    return False


def panel_admin():
    if not login():
        print("dastresi nadarid.")
        return
    while True:
        menu=input("1.add  2.find  3.show  4.update  5.hazf  6.exit: ")
        match menu:
            case "1":
                p_id=get_int("id kala:")
                name=input("name kala:")
                daste=get_daste()
                if daste is None:
                    continue
                gheymat=get_int("gheymate kala:")
                ezafe_kardan_kalla(product_id=p_id,esm=name,daste=daste,price=gheymat)
            case "2":
                find_product_find_by_p_id(get_int("id kala:"))
            case "3":
                show()
            case "4":
                update_tamam_kalla(get_int("id kala:"))
            case "5":
                hazf(get_int("id kala:"))
            case "6":
                break
            case _:
                print("something went wrong.")