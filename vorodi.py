



from data import daste_ha


def get_int(matn):
    while True:
        adad=input(matn)
        if adad.isdecimal() and int(adad)>0:
            return int(adad)
        print("faghat adad bozorgtar az 0 vared konid.")


def entekhab(dic,onvan):
    # az dictionary menu misazad; 0 yani exit
    while True:
        print(onvan, "  ".join(f"{k}.{v}" for k,v in dic.items()), " 0.exit")
        kelid=input(": ")
        if kelid=="0":
            return None
        if kelid in dic:
            return dic[kelid]
        print("entekhab eshtebah ast.")


def get_daste():
    return entekhab(daste_ha,"daste:")