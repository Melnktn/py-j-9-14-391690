

from faktor import resid_esperso
from faktor import resid_mocha
from faktor import resid_late
from faktor import resid_cappuccino
from faktor import resid_americano
from faktor import resid_hot_chocolate
from faktor import resid_chai
from faktor import resid_damnoosh
from faktor import resid_ice_coffee
from faktor import resid_ice_mocha
from faktor import resid_milkshake
from faktor import resid_limonad
from faktor import resid_ab_porteghal
from faktor import resid_cheesecake
from faktor import resid_cake_shokolati
from faktor import resid_chelo_koobide
from faktor import resid_chelo_joojeh
from faktor import resid_chelo_barg
from faktor import resid_ghorme_sabzi
from faktor import resid_gheyme
from faktor import resid_zereshk_polo
from faktor import resid_pizza
from faktor import resid_hamburger
from faktor import resid_pasta
from faktor import resid_salad
from faktor import resid_soup
from faktor import resid_sib_zamini
from faktor import resid_noshabe
from faktor import resid_doogh
from faktor import resid_ab_madani
from faktor import chap_faktor, faktor_list

while True:
    print("*" * 30)
    name = input("name: ")
    print(f"{name} jan be Melina cafe khosh amadid...")
    print("*" * 30)

    while True:
        menu_asli = input("1.cafe  2.resturan  3.exit: ")

        match menu_asli:
            case "1":
                while True:
                    print("1.esperso 100")
                    print("2.mocha 200")
                    print("3.late 180")
                    print("4.cappuccino 170")
                    print("5.americano 130")
                    print("6.hot chocolate 190")
                    print("7.chai 50")
                    print("8.damnoosh 80")
                    print("9.ice coffee 180")
                    print("10.ice mocha 220")
                    print("11.milkshake 230")
                    print("12.limonad 140")
                    print("13.ab porteghal 150")
                    print("14.cheesecake 160")
                    print("15.cake shokolati 130")
                    print("16.exit")
                    menu_cafe = input("entekhab: ")

                    match menu_cafe:
                        case "1":
                            num = int(input("num esperso: "))
                            resid_esperso(tedad=num)

                        case "2":
                            num = int(input("num mocha: "))
                            resid_mocha(tedad=num)

                        case "3":
                            num = int(input("num late: "))
                            resid_late(tedad=num)

                        case "4":
                            num = int(input("num cappuccino: "))
                            resid_cappuccino(tedad=num)

                        case "5":
                            num = int(input("num americano: "))
                            resid_americano(tedad=num)

                        case "6":
                            num = int(input("num hot chocolate: "))
                            resid_hot_chocolate(tedad=num)

                        case "7":
                            num = int(input("num chai: "))
                            resid_chai(tedad=num)

                        case "8":
                            num = int(input("num damnoosh: "))
                            resid_damnoosh(tedad=num)

                        case "9":
                            num = int(input("num ice coffee: "))
                            resid_ice_coffee(tedad=num)

                        case "10":
                            num = int(input("num ice mocha: "))
                            resid_ice_mocha(tedad=num)

                        case "11":
                            num = int(input("num milkshake: "))
                            resid_milkshake(tedad=num)

                        case "12":
                            num = int(input("num limonad: "))
                            resid_limonad(tedad=num)

                        case "13":
                            num = int(input("num ab porteghal: "))
                            resid_ab_porteghal(tedad=num)

                        case "14":
                            num = int(input("num cheesecake: "))
                            resid_cheesecake(tedad=num)

                        case "15":
                            num = int(input("num cake shokolati: "))
                            resid_cake_shokolati(tedad=num)

                        case "16":
                            break

                        case _:
                            print("gozine eshtebah ast!")

            case "2":
                while True:
                    print("1.chelo koobide 350")
                    print("2.chelo joojeh 320")
                    print("3.chelo barg 550")
                    print("4.ghorme sabzi 250")
                    print("5.gheyme 240")
                    print("6.zereshk polo 280")
                    print("7.pizza 340")
                    print("8.hamburger 220")
                    print("9.pasta 270")
                    print("10.salad 200")
                    print("11.soup 90")
                    print("12.sib zamini 130")
                    print("13.noshabe 40")
                    print("14.doogh 35")
                    print("15.ab madani 15")
                    print("16.exit")
                    menu_resturan = input("entekhab: ")

                    match menu_resturan:
                        case "1":
                            num = int(input("num chelo koobide: "))
                            resid_chelo_koobide(tedad=num)

                        case "2":
                            num = int(input("num chelo joojeh: "))
                            resid_chelo_joojeh(tedad=num)

                        case "3":
                            num = int(input("num chelo barg: "))
                            resid_chelo_barg(tedad=num)

                        case "4":
                            num = int(input("num ghorme sabzi: "))
                            resid_ghorme_sabzi(tedad=num)

                        case "5":
                            num = int(input("num gheyme: "))
                            resid_gheyme(tedad=num)

                        case "6":
                            num = int(input("num zereshk polo: "))
                            resid_zereshk_polo(tedad=num)

                        case "7":
                            num = int(input("num pizza: "))
                            resid_pizza(tedad=num)

                        case "8":
                            num = int(input("num hamburger: "))
                            resid_hamburger(tedad=num)

                        case "9":
                            num = int(input("num pasta: "))
                            resid_pasta(tedad=num)

                        case "10":
                            num = int(input("num salad: "))
                            resid_salad(tedad=num)

                        case "11":
                            num = int(input("num soup: "))
                            resid_soup(tedad=num)

                        case "12":
                            num = int(input("num sib zamini: "))
                            resid_sib_zamini(tedad=num)

                        case "13":
                            num = int(input("num noshabe: "))
                            resid_noshabe(tedad=num)

                        case "14":
                            num = int(input("num doogh: "))
                            resid_doogh(tedad=num)

                        case "15":
                            num = int(input("num ab madani: "))
                            resid_ab_madani(tedad=num)

                        case "16":
                            break

                        case _:
                            print("gozine eshtebah ast!")

            case "3":
                chap_faktor()
                faktor_list.clear()
                break

            case _:
                print("gozine eshtebah ast!")