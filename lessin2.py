# 
# 
# 
# def zarb (a,b):
    # c = a*b
    # print(c)
# 
# x = int(input("adad:"))
# y = int(input("adad2:"))
# 
# zarb(x,y)
# 
# 
# def tafrigh (a,b):
    # c = a-b
    # print(c)
# 
# x = int(input("adad:"))
# y = int(input("adad2:"))
# 
# tafrigh(x,y)
# 
# def jam (a,b):
    # c = a+b
    # print(c)
# 
# x = int(input("adad:"))
# y = int(input("adad2:"))
# 
# jam(x,y)
# 
# 
# def taghsim (a,b):
    # c = a/b
    # print(c)
# 
# x = int(input("adad:"))
# y = int(input("adad2:"))
# 
# taghsim(x,y)



from late import late_mohasebe
from ice_caramelmak import ice_caramelmak_mohasebe
from pasta import pasta_mohasebe
from kabab import kabab_mohasebe


while True :
    print("*"*30)
    print("Welcome to chakavak cafe")
    print("*"*30)
    while True :
        menu_asli_cafe_resturant_chakavak=input("1.cafe 2.rest 3.exits:")
        match menu_asli_cafe_resturant_chakavak:
            case"1" :
                menu_asli_cafe_resturant_chakavak_cafe=input("1.late 2.ice caramalmak 3.exit:")
                match menu_asli_cafe_resturant_chakavak_cafe :
                    case"1":
                        tedad_late=int(input("tedade late:"))
                        price_late=int(input("gheymat late:"))
                        late_mohasebe(tedad_late,price_late)

                    case "2" :
                        tedad_ice_caramelmak=int(input("tedade ice caramelmak :"))
                        price_ice_caramelmak=int(input("gheymate ice caramelmak :"))
                        ice_caramelmak_mohasebe(tedad_ice_caramelmak,price_ice_caramelmak)

            case "2":
                menu_asli_cafe_resturant_chakavak_resturan=input("1.pasta 2.kabab 3.exit:")
                match menu_asli_cafe_resturant_chakavak_resturan :
                    case"1":
                        tedad_pasta=int(input("tedade pasta :"))
                        price_pasta=int(input("gheymate pasta :"))
                        pasta_mohasebe(tedad_pasta,price_pasta)

                    case "2 " :
                        tedad_kabab=int(input("tedadekabab :"))
                        price_kabab=int(input("gheymate kabab :"))
                        kabab_mohasebe(tedad_kabab,price_kabab)

                    


            




                        



