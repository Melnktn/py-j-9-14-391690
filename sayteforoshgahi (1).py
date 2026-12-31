from math import ceil

list_kharid=[]
resid=[]

while True:

    menu=input("1.rasmi  2.sport  3.majlesi  4.banovan  5.kodak  6.zemestani  7.kafsh  8.resid  9.exit:")

    match menu:
        case "1":
            menu_rasmi=input("1.kot-shalvar  2.palto  3.kervat  4.exit:")

            match menu_rasmi:
            
                case"1":
                    model_kot_shalvar=input("1.asli  2.rasmi  3.exit:")
                    match model_kot_shalvar:
                        case"1":
                            model_entekhabi="asli"
                        case"2":
                            model_entekhabi="rasmi"
                        case _:
                            continue
                    
                    size_kot_shalvar=input("1.S  2.M  3.XL  4.XXL  5.exit:")
                    match size_kot_shalvar:
                        case"1":
                            size_entekhabi="S"
                        case"2":
                            size_entekhabi="M"
                        case"3":
                            size_entekhabi="XL"
                        case"4":
                            size_entekhabi="XXL"
                        case _:
                            continue
                    
                    rang_kot_shalvar=input("1.meshki  2.sefid  3.abi  4.exit:")
                    match rang_kot_shalvar:
                        case"1":
                            rang_entekhabi="meshki"
                        case"2":
                            rang_entekhabi="sefid"
                        case"3":
                            rang_entekhabi="abi"
                        case _:
                            continue
                    
                    mablagh_kot_shalvar=int(input("gheymat:"))
                    tedad_kot_shalvar=int(input("tedad:"))
                    mablagh_kot_shalvar_kol=ceil(mablagh_kot_shalvar*tedad_kot_shalvar*1.1)
                    list_kharid.append(["kot-shalvar",model_entekhabi,size_entekhabi,rang_entekhabi,tedad_kot_shalvar,mablagh_kot_shalvar_kol])
                    resid.append(mablagh_kot_shalvar_kol)
                    print(list_kharid)
                    continue

                case"2":
                    model_palto=input("1.asli  2.rasmi  3.exit:")
                    match model_palto:
                        case"1":
                            model_entekhabi="asli"
                        case"2":
                            model_entekhabi="rasmi"
                        case _:
                            continue
                    
                    size_palto=input("1.S  2.M  3.XL  4.XXL  5.exit:")
                    match size_palto:
                        case"1":
                            size_entekhabi="S"
                        case"2":
                            size_entekhabi="M"
                        case"3":
                            size_entekhabi="XL"
                        case"4":
                            size_entekhabi="XXL"
                        case _:
                            continue
                    
                    rang_palto=input("1.meshki  2.sefid  3.abi  4.exit:")
                    match rang_palto:
                        case"1":
                            rang_entekhabi="meshki"
                        case"2":
                            rang_entekhabi="sefid"
                        case"3":
                            rang_entekhabi="abi"
                        case _:
                            continue
                    
                    mablagh_palto=int(input("gheymat:"))
                    tedad_palto=int(input("tedad:"))
                    mablagh_palto_kol=ceil(mablagh_palto*tedad_palto*1.1)
                    list_kharid.append(["palto",model_entekhabi,size_entekhabi,rang_entekhabi,tedad_palto,mablagh_palto_kol])
                    resid.append(mablagh_palto_kol)
                    print(list_kharid)
                    continue

                case"3":
                    model_kervat=input("1.asli  2.rasmi  3.exit:")
                    match model_kervat:
                        case"1":
                            model_entekhabi="asli"
                        case"2":
                            model_entekhabi="rasmi"
                        case _:
                            continue
                    
                    size_kervat=input("1.S  2.M  3.XL  4.XXL  5.exit:")
                    match size_kervat:
                        case"1":
                            size_entekhabi="S"
                        case"2":
                            size_entekhabi="M"
                        case"3":
                            size_entekhabi="XL"
                        case"4":
                            size_entekhabi="XXL"
                        case _:
                            continue
                    
                    rang_kervat=input("1.meshki  2.sefid  3.abi  4.exit:")
                    match rang_kervat:
                        case"1":
                            rang_entekhabi="meshki"
                        case"2":
                            rang_entekhabi="sefid"
                        case"3":
                            rang_entekhabi="abi"
                        case _:
                            continue
                    
                    mablagh_kervat=int(input("gheymat:"))
                    tedad_kervat=int(input("tedad:"))
                    mablagh_kervat_kol=ceil(mablagh_kervat*tedad_kervat*1.1)
                    list_kharid.append(["kervat",model_entekhabi,size_entekhabi,rang_entekhabi,tedad_kervat,mablagh_kervat_kol])
                    resid.append(mablagh_kervat_kol)
                    print(list_kharid)
                    continue

                case _:
                    continue

        case "2":
            menu_sport=input("1.tishert  2.shalvar-varzeshi  3.set-varzeshi  4.exit:")

            match menu_sport:
                case"1":
                    model_tishert=input("1.asli  2.rasmi  3.exit:")
                    match model_tishert:
                        case"1":
                            model_entekhabi="asli"
                        case"2":
                            model_entekhabi="rasmi"
                        case _:
                            continue
                    
                    size_tishert=input("1.S  2.M  3.XL  4.XXL  5.exit:")
                    match size_tishert:
                        case"1":
                            size_entekhabi="S"
                        case"2":
                            size_entekhabi="M"
                        case"3":
                            size_entekhabi="XL"
                        case"4":
                            size_entekhabi="XXL"
                        case _:
                            continue
                    
                    rang_tishert=input("1.meshki  2.sefid  3.abi  4.exit:")
                    match rang_tishert:
                        case"1":
                            rang_entekhabi="meshki"
                        case"2":
                            rang_entekhabi="sefid"
                        case"3":
                            rang_entekhabi="abi"
                        case _:
                            continue
                    
                    mablagh_tishert=int(input("gheymat:"))
                    tedad_tishert=int(input("tedad:"))
                    mablagh_tishert_kol=ceil(mablagh_tishert*tedad_tishert*1.1)
                    list_kharid.append(["tishert",model_entekhabi,size_entekhabi,rang_entekhabi,tedad_tishert,mablagh_tishert_kol])
                    resid.append(mablagh_tishert_kol)
                    print(list_kharid)
                    continue

                case"2":
                    model_shalvar_varzeshi=input("1.asli  2.rasmi  3.exit:")
                    match model_shalvar_varzeshi:
                        case"1":
                            model_entekhabi="asli"
                        case"2":
                            model_entekhabi="rasmi"
                        case _:
                            continue
                    
                    size_shalvar_varzeshi=input("1.S  2.M  3.XL  4.XXL  5.exit:")
                    match size_shalvar_varzeshi:
                        case"1":
                            size_entekhabi="S"
                        case"2":
                            size_entekhabi="M"
                        case"3":
                            size_entekhabi="XL"
                        case"4":
                            size_entekhabi="XXL"
                        case _:
                            continue
                    
                    rang_shalvar_varzeshi=input("1.meshki  2.sefid  3.abi  4.exit:")
                    match rang_shalvar_varzeshi:
                        case"1":
                            rang_entekhabi="meshki"
                        case"2":
                            rang_entekhabi="sefid"
                        case"3":
                            rang_entekhabi="abi"
                        case _:
                            continue
                    
                    mablagh_shalvar_varzeshi=int(input("gheymat:"))
                    tedad_shalvar_varzeshi=int(input("tedad:"))
                    mablagh_shalvar_varzeshi_kol=ceil(mablagh_shalvar_varzeshi*tedad_shalvar_varzeshi*1.1)
                    list_kharid.append(["shalvar-varzeshi",model_entekhabi,size_entekhabi,rang_entekhabi,tedad_shalvar_varzeshi,mablagh_shalvar_varzeshi_kol])
                    resid.append(mablagh_shalvar_varzeshi_kol)
                    print(list_kharid)
                    continue

                case"3":
                    model_set_varzeshi=input("1.asli  2.rasmi  3.exit:")
                    match model_set_varzeshi:
                        case"1":
                            model_entekhabi="asli"
                        case"2":
                            model_entekhabi="rasmi"
                        case _:
                            continue
                    
                    size_set_varzeshi=input("1.S  2.M  3.XL  4.XXL  5.exit:")
                    match size_set_varzeshi:
                        case"1":
                            size_entekhabi="S"
                        case"2":
                            size_entekhabi="M"
                        case"3":
                            size_entekhabi="XL"
                        case"4":
                            size_entekhabi="XXL"
                        case _:
                            continue
                    
                    rang_set_varzeshi=input("1.meshki  2.sefid  3.abi  4.exit:")
                    match rang_set_varzeshi:
                        case"1":
                            rang_entekhabi="meshki"
                        case"2":
                            rang_entekhabi="sefid"
                        case"3":
                            rang_entekhabi="abi"
                        case _:
                            continue
                    
                    mablagh_set_varzeshi=int(input("gheymat:"))
                    tedad_set_varzeshi=int(input("tedad:"))
                    mablagh_set_varzeshi_kol=ceil(mablagh_set_varzeshi*tedad_set_varzeshi*1.1)
                    list_kharid.append(["set-varzeshi",model_entekhabi,size_entekhabi,rang_entekhabi,tedad_set_varzeshi,mablagh_set_varzeshi_kol])
                    resid.append(mablagh_set_varzeshi_kol)
                    print(list_kharid)
                    continue

                case _:
                    continue

        case "3":
            menu_majlesi=input("1.pirahan-majlesi  2.kot-majlesi  3.exit:")

            match menu_majlesi:
                case"1":
                    model_pirahan_majlesi=input("1.asli  2.rasmi  3.exit:")
                    match model_pirahan_majlesi:
                        case"1":
                            model_entekhabi="asli"
                        case"2":
                            model_entekhabi="rasmi"
                        case _:
                            continue
                    
                    size_pirahan_majlesi=input("1.S  2.M  3.XL  4.XXL  5.exit:")
                    match size_pirahan_majlesi:
                        case"1":
                            size_entekhabi="S"
                        case"2":
                            size_entekhabi="M"
                        case"3":
                            size_entekhabi="XL"
                        case"4":
                            size_entekhabi="XXL"
                        case _:
                            continue
                    
                    rang_pirahan_majlesi=input("1.meshki  2.sefid  3.abi  4.exit:")
                    match rang_pirahan_majlesi:
                        case"1":
                            rang_entekhabi="meshki"
                        case"2":
                            rang_entekhabi="sefid"
                        case"3":
                            rang_entekhabi="abi"
                        case _:
                            continue
                    
                    mablagh_pirahan_majlesi=int(input("gheymat:"))
                    tedad_pirahan_majlesi=int(input("tedad:"))
                    mablagh_pirahan_majlesi_kol=ceil(mablagh_pirahan_majlesi*tedad_pirahan_majlesi*1.1)
                    list_kharid.append(["pirahan-majlesi",model_entekhabi,size_entekhabi,rang_entekhabi,tedad_pirahan_majlesi,mablagh_pirahan_majlesi_kol])
                    resid.append(mablagh_pirahan_majlesi_kol)
                    print(list_kharid)
                    continue

                case"2":
                    model_kot_majlesi=input("1.asli  2.rasmi  3.exit:")
                    match model_kot_majlesi:
                        case"1":
                            model_entekhabi="asli"
                        case"2":
                            model_entekhabi="rasmi"
                        case _:
                            continue
                    
                    size_kot_majlesi=input("1.S  2.M  3.XL  4.XXL  5.exit:")
                    match size_kot_majlesi:
                        case"1":
                            size_entekhabi="S"
                        case"2":
                            size_entekhabi="M"
                        case"3":
                            size_entekhabi="XL"
                        case"4":
                            size_entekhabi="XXL"
                        case _:
                            continue
                    
                    rang_kot_majlesi=input("1.meshki  2.sefid  3.abi  4.exit:")
                    match rang_kot_majlesi:
                        case"1":
                            rang_entekhabi="meshki"
                        case"2":
                            rang_entekhabi="sefid"
                        case"3":
                            rang_entekhabi="abi"
                        case _:
                            continue
                    
                    mablagh_kot_majlesi=int(input("gheymat:"))
                    tedad_kot_majlesi=int(input("tedad:"))
                    mablagh_kot_majlesi_kol=ceil(mablagh_kot_majlesi*tedad_kot_majlesi*1.1)
                    list_kharid.append(["kot-majlesi",model_entekhabi,size_entekhabi,rang_entekhabi,tedad_kot_majlesi,mablagh_kot_majlesi_kol])
                    resid.append(mablagh_kot_majlesi_kol)
                    print(list_kharid)
                    continue

                case _:
                    continue

        case "4":
            menu_banovan=input("1.manto  2.rusari  3.sarafan  4.exit:")

            match menu_banovan:
                case"1":
                    model_manto=input("1.asli  2.rasmi  3.exit:")
                    match model_manto:
                        case"1":
                            model_entekhabi="asli"
                        case"2":
                            model_entekhabi="rasmi"
                        case _:
                            continue
                    
                    size_manto=input("1.S  2.M  3.XL  4.XXL  5.exit:")
                    match size_manto:
                        case"1":
                            size_entekhabi="S"
                        case"2":
                            size_entekhabi="M"
                        case"3":
                            size_entekhabi="XL"
                        case"4":
                            size_entekhabi="XXL"
                        case _:
                            continue
                    
                    rang_manto=input("1.meshki  2.sefid  3.abi  4.exit:")
                    match rang_manto:
                        case"1":
                            rang_entekhabi="meshki"
                        case"2":
                            rang_entekhabi="sefid"
                        case"3":
                            rang_entekhabi="abi"
                        case _:
                            continue
                    
                    mablagh_manto=int(input("gheymat:"))
                    tedad_manto=int(input("tedad:"))
                    mablagh_manto_kol=ceil(mablagh_manto*tedad_manto*1.1)
                    list_kharid.append(["manto",model_entekhabi,size_entekhabi,rang_entekhabi,tedad_manto,mablagh_manto_kol])
                    resid.append(mablagh_manto_kol)
                    print(list_kharid)
                    continue

                case"2":
                    model_rusari=input("1.asli  2.rasmi  3.exit:")
                    match model_rusari:
                        case"1":
                            model_entekhabi="asli"
                        case"2":
                            model_entekhabi="rasmi"
                        case _:
                            continue
                    
                    size_rusari=input("1.S  2.M  3.XL  4.XXL  5.exit:")
                    match size_rusari:
                        case"1":
                            size_entekhabi="S"
                        case"2":
                            size_entekhabi="M"
                        case"3":
                            size_entekhabi="XL"
                        case"4":
                            size_entekhabi="XXL"
                        case _:
                            continue
                    
                    rang_rusari=input("1.meshki  2.sefid  3.abi  4.exit:")
                    match rang_rusari:
                        case"1":
                            rang_entekhabi="meshki"
                        case"2":
                            rang_entekhabi="sefid"
                        case"3":
                            rang_entekhabi="abi"
                        case _:
                            continue
                    
                    mablagh_rusari=int(input("gheymat:"))
                    tedad_rusari=int(input("tedad:"))
                    mablagh_rusari_kol=ceil(mablagh_rusari*tedad_rusari*1.1)
                    list_kharid.append(["rusari",model_entekhabi,size_entekhabi,rang_entekhabi,tedad_rusari,mablagh_rusari_kol])
                    resid.append(mablagh_rusari_kol)
                    print(list_kharid)
                    continue

                case"3":
                    model_sarafan=input("1.asli  2.rasmi  3.exit:")
                    match model_sarafan:
                        case"1":
                            model_entekhabi="asli"
                        case"2":
                            model_entekhabi="rasmi"
                        case _:
                            continue
                    
                    size_sarafan=input("1.S  2.M  3.XL  4.XXL  5.exit:")
                    match size_sarafan:
                        case"1":
                            size_entekhabi="S"
                        case"2":
                            size_entekhabi="M"
                        case"3":
                            size_entekhabi="XL"
                        case"4":
                            size_entekhabi="XXL"
                        case _:
                            continue
                    
                    rang_sarafan=input("1.meshki  2.sefid  3.abi  4.exit:")
                    match rang_sarafan:
                        case"1":
                            rang_entekhabi="meshki"
                        case"2":
                            rang_entekhabi="sefid"
                        case"3":
                            rang_entekhabi="abi"
                        case _:
                            continue
                    
                    mablagh_sarafan=int(input("gheymat:"))
                    tedad_sarafan=int(input("tedad:"))
                    mablagh_sarafan_kol=ceil(mablagh_sarafan*tedad_sarafan*1.1)
                    list_kharid.append(["sarafan",model_entekhabi,size_entekhabi,rang_entekhabi,tedad_sarafan,mablagh_sarafan_kol])
                    resid.append(mablagh_sarafan_kol)
                    print(list_kharid)
                    continue

                case _:
                    continue

        case "5":
            menu_kodak=input("1.lebas-kodak  2.set-kodak  3.exit:")

            match menu_kodak:
                case"1":
                    model_lebas_kodak=input("1.asli  2.rasmi  3.exit:")
                    match model_lebas_kodak:
                        case"1":
                            model_entekhabi="asli"
                        case"2":
                            model_entekhabi="rasmi"
                        case _:
                            continue
                    
                    size_lebas_kodak=input("1.2  2.4  3.6  4.8  5.exit:")
                    match size_lebas_kodak:
                        case"1":
                            size_entekhabi="2"
                        case"2":
                            size_entekhabi="4"
                        case"3":
                            size_entekhabi="6"
                        case"4":
                            size_entekhabi="8"
                        case _:
                            continue
                    
                    rang_lebas_kodak=input("1.meshki  2.sefid  3.abi  4.exit:")
                    match rang_lebas_kodak:
                        case"1":
                            rang_entekhabi="meshki"
                        case"2":
                            rang_entekhabi="sefid"
                        case"3":
                            rang_entekhabi="abi"
                        case _:
                            continue
                    
                    mablagh_lebas_kodak=int(input("gheymat:"))
                    tedad_lebas_kodak=int(input("tedad:"))
                    mablagh_lebas_kodak_kol=ceil(mablagh_lebas_kodak*tedad_lebas_kodak*1.1)
                    list_kharid.append(["lebas-kodak",model_entekhabi,size_entekhabi,rang_entekhabi,tedad_lebas_kodak,mablagh_lebas_kodak_kol])
                    resid.append(mablagh_lebas_kodak_kol)
                    print(list_kharid)
                    continue

                case"2":
                    model_set_kodak=input("1.asli  2.rasmi  3.exit:")
                    match model_set_kodak:
                        case"1":
                            model_entekhabi="asli"
                        case"2":
                            model_entekhabi="rasmi"
                        case _:
                            continue
                    
                    size_set_kodak=input("1.2  2.4  3.6  4.8  5.exit:")
                    match size_set_kodak:
                        case"1":
                            size_entekhabi="2"
                        case"2":
                            size_entekhabi="4"
                        case"3":
                            size_entekhabi="6"
                        case"4":
                            size_entekhabi="8"
                        case _:
                            continue
                    
                    rang_set_kodak=input("1.meshki  2.sefid  3.abi  4.exit:")
                    match rang_set_kodak:
                        case"1":
                            rang_entekhabi="meshki"
                        case"2":
                            rang_entekhabi="sefid"
                        case"3":
                            rang_entekhabi="abi"
                        case _:
                            continue
                    
                    mablagh_set_kodak=int(input("gheymat:"))
                    tedad_set_kodak=int(input("tedad:"))
                    mablagh_set_kodak_kol=ceil(mablagh_set_kodak*tedad_set_kodak*1.1)
                    list_kharid.append(["set-kodak",model_entekhabi,size_entekhabi,rang_entekhabi,tedad_set_kodak,mablagh_set_kodak_kol])
                    resid.append(mablagh_set_kodak_kol)
                    print(list_kharid)
                    continue

                case _:
                    continue

        case "6":
            menu_zemestani=input("1.kapshan  2.poliver  3.kolah-dastkesh  4.exit:")

            match menu_zemestani:
                case"1":
                    model_kapshan=input("1.asli  2.rasmi  3.exit:")
                    match model_kapshan:
                        case"1":
                            model_entekhabi="asli"
                        case"2":
                            model_entekhabi="rasmi"
                        case _:
                            continue
                    
                    size_kapshan=input("1.S  2.M  3.XL  4.XXL  5.exit:")
                    match size_kapshan:
                        case"1":
                            size_entekhabi="S"
                        case"2":
                            size_entekhabi="M"
                        case"3":
                            size_entekhabi="XL"
                        case"4":
                            size_entekhabi="XXL"
                        case _:
                            continue
                    
                    rang_kapshan=input("1.meshki  2.sefid  3.abi  4.exit:")
                    match rang_kapshan:
                        case"1":
                            rang_entekhabi="meshki"
                        case"2":
                            rang_entekhabi="sefid"
                        case"3":
                            rang_entekhabi="abi"
                        case _:
                            continue
                    
                    mablagh_kapshan=int(input("gheymat:"))
                    tedad_kapshan=int(input("tedad:"))
                    mablagh_kapshan_kol=ceil(mablagh_kapshan*tedad_kapshan*1.1)
                    list_kharid.append(["kapshan",model_entekhabi,size_entekhabi,rang_entekhabi,tedad_kapshan,mablagh_kapshan_kol])
                    resid.append(mablagh_kapshan_kol)
                    print(list_kharid)
                    continue

                case"2":
                    model_poliver=input("1.asli  2.rasmi  3.exit:")
                    match model_poliver:
                        case"1":
                            model_entekhabi="asli"
                        case"2":
                            model_entekhabi="rasmi"
                        case _:
                            continue
                    
                    size_poliver=input("1.S  2.M  3.XL  4.XXL  5.exit:")
                    match size_poliver:
                        case"1":
                            size_entekhabi="S"
                        case"2":
                            size_entekhabi="M"
                        case"3":
                            size_entekhabi="XL"
                        case"4":
                            size_entekhabi="XXL"
                        case _:
                            continue
                    
                    rang_poliver=input("1.meshki  2.sefid  3.abi  4.exit:")
                    match rang_poliver:
                        case"1":
                            rang_entekhabi="meshki"
                        case"2":
                            rang_entekhabi="sefid"
                        case"3":
                            rang_entekhabi="abi"
                        case _:
                            continue
                    
                    mablagh_poliver=int(input("gheymat:"))
                    tedad_poliver=int(input("tedad:"))
                    mablagh_poliver_kol=ceil(mablagh_poliver*tedad_poliver*1.1)
                    list_kharid.append(["poliver",model_entekhabi,size_entekhabi,rang_entekhabi,tedad_poliver,mablagh_poliver_kol])
                    resid.append(mablagh_poliver_kol)
                    print(list_kharid)
                    continue

                case"3":
                    model_kolah_dastkesh=input("1.asli  2.rasmi  3.exit:")
                    match model_kolah_dastkesh:
                        case"1":
                            model_entekhabi="asli"
                        case"2":
                            model_entekhabi="rasmi"
                        case _:
                            continue
                    
                    size_kolah_dastkesh=input("1.S  2.M  3.XL  4.XXL  5.exit:")
                    match size_kolah_dastkesh:
                        case"1":
                            size_entekhabi="S"
                        case"2":
                            size_entekhabi="M"
                        case"3":
                            size_entekhabi="XL"
                        case"4":
                            size_entekhabi="XXL"
                        case _:
                            continue
                    
                    rang_kolah_dastkesh=input("1.meshki  2.sefid  3.abi  4.exit:")
                    match rang_kolah_dastkesh:
                        case"1":
                            rang_entekhabi="meshki"
                        case"2":
                            rang_entekhabi="sefid"
                        case"3":
                            rang_entekhabi="abi"
                        case _:
                            continue
                    
                    mablagh_kolah_dastkesh=int(input("gheymat:"))
                    tedad_kolah_dastkesh=int(input("tedad:"))
                    mablagh_kolah_dastkesh_kol=ceil(mablagh_kolah_dastkesh*tedad_kolah_dastkesh*1.1)
                    list_kharid.append(["kolah-dastkesh",model_entekhabi,size_entekhabi,rang_entekhabi,tedad_kolah_dastkesh,mablagh_kolah_dastkesh_kol])
                    resid.append(mablagh_kolah_dastkesh_kol)
                    print(list_kharid)
                    continue

                case _:
                    continue

        case "7":
            menu_kafsh=input("1.kafsh-sport  2.kafsh-majlesi  3.boot  4.exit:")

            match menu_kafsh:
                case"1":
                    model_kafsh_sport=input("1.asli  2.rasmi  3.exit:")
                    match model_kafsh_sport:
                        case"1":
                            model_entekhabi="asli"
                        case"2":
                            model_entekhabi="rasmi"
                        case _:
                            continue
                    
                    size_kafsh_sport=input("1.38  2.40  3.42  4.44  5.exit:")
                    match size_kafsh_sport:
                        case"1":
                            size_entekhabi="38"
                        case"2":
                            size_entekhabi="40"
                        case"3":
                            size_entekhabi="42"
                        case"4":
                            size_entekhabi="44"
                        case _:
                            continue
                    
                    rang_kafsh_sport=input("1.meshki  2.sefid  3.abi  4.exit:")
                    match rang_kafsh_sport:
                        case"1":
                            rang_entekhabi="meshki"
                        case"2":
                            rang_entekhabi="sefid"
                        case"3":
                            rang_entekhabi="abi"
                        case _:
                            continue
                    
                    mablagh_kafsh_sport=int(input("gheymat:"))
                    tedad_kafsh_sport=int(input("tedad:"))
                    mablagh_kafsh_sport_kol=ceil(mablagh_kafsh_sport*tedad_kafsh_sport*1.1)
                    list_kharid.append(["kafsh-sport",model_entekhabi,size_entekhabi,rang_entekhabi,tedad_kafsh_sport,mablagh_kafsh_sport_kol])
                    resid.append(mablagh_kafsh_sport_kol)
                    print(list_kharid)
                    continue

                case"2":
                    model_kafsh_majlesi=input("1.asli  2.rasmi  3.exit:")
                    match model_kafsh_majlesi:
                        case"1":
                            model_entekhabi="asli"
                        case"2":
                            model_entekhabi="rasmi"
                        case _:
                            continue
                    
                    size_kafsh_majlesi=input("1.38  2.40  3.42  4.44  5.exit:")
                    match size_kafsh_majlesi:
                        case"1":
                            size_entekhabi="38"
                        case"2":
                            size_entekhabi="40"
                        case"3":
                            size_entekhabi="42"
                        case"4":
                            size_entekhabi="44"
                        case _:
                            continue
                    
                    rang_kafsh_majlesi=input("1.meshki  2.sefid  3.abi  4.exit:")
                    match rang_kafsh_majlesi:
                        case"1":
                            rang_entekhabi="meshki"
                        case"2":
                            rang_entekhabi="sefid"
                        case"3":
                            rang_entekhabi="abi"
                        case _:
                            continue
                    
                    mablagh_kafsh_majlesi=int(input("gheymat:"))
                    tedad_kafsh_majlesi=int(input("tedad:"))
                    mablagh_kafsh_majlesi_kol=ceil(mablagh_kafsh_majlesi*tedad_kafsh_majlesi*1.1)
                    list_kharid.append(["kafsh-majlesi",model_entekhabi,size_entekhabi,rang_entekhabi,tedad_kafsh_majlesi,mablagh_kafsh_majlesi_kol])
                    resid.append(mablagh_kafsh_majlesi_kol)
                    print(list_kharid)
                    continue

                case"3":
                    model_boot=input("1.asli  2.rasmi  3.exit:")
                    match model_boot:
                        case"1":
                            model_entekhabi="asli"
                        case"2":
                            model_entekhabi="rasmi"
                        case _:
                            continue
                    
                    size_boot=input("1.38  2.40  3.42  4.44  5.exit:")
                    match size_boot:
                        case"1":
                            size_entekhabi="38"
                        case"2":
                            size_entekhabi="40"
                        case"3":
                            size_entekhabi="42"
                        case"4":
                            size_entekhabi="44"
                        case _:
                            continue
                    
                    rang_boot=input("1.meshki  2.sefid  3.abi  4.exit:")
                    match rang_boot:
                        case"1":
                            rang_entekhabi="meshki"
                        case"2":
                            rang_entekhabi="sefid"
                        case"3":
                            rang_entekhabi="abi"
                        case _:
                            continue
                    
                    mablagh_boot=int(input("gheymat:"))
                    tedad_boot=int(input("tedad:"))
                    mablagh_boot_kol=ceil(mablagh_boot*tedad_boot*1.1)
                    list_kharid.append(["boot",model_entekhabi,size_entekhabi,rang_entekhabi,tedad_boot,mablagh_boot_kol])
                    resid.append(mablagh_boot_kol)
                    print(list_kharid)
                    continue

                case _:
                    continue

        case "8":
            print("list kharid:")
            for item in list_kharid:
                print(item)
            print("jam kol (ba 10 darsad maliyat):",sum(resid))
            continue

        case "9":
            print("jam kol:",sum(resid))
            break

        case _:
            print("something went wrong.")
            continue
