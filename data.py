


# dictionary moshtarak: hame file ha az hamin data estefade mikonand
data={}

daste_ha={"1":"rasmi","2":"sport","3":"majlesi","4":"banovan","5":"kodak","6":"zemestani","7":"kafsh"}
models={"1":"asli","2":"rasmi"}
colors={"1":"meshki","2":"sefid","3":"abi"}

size_lebas={"1":"S","2":"M","3":"XL","4":"XXL"}
size_kodak={"1":"2","2":"4","3":"6","4":"8"}
size_kafsh={"1":"38","2":"40","3":"42","4":"44"}

# kala haye avalie (gheymat ha nemoone hastand)
kala_avalie=[
    (101,"kot-shalvar","rasmi",3000),
    (102,"palto","rasmi",2500),
    (103,"kervat","rasmi",200),
    (201,"tishert","sport",300),
    (202,"shalvar-varzeshi","sport",400),
    (203,"set-varzeshi","sport",900),
    (301,"pirahan-majlesi","majlesi",1500),
    (302,"kot-majlesi","majlesi",2000),
    (401,"manto","banovan",1200),
    (402,"rusari","banovan",250),
    (403,"sarafan","banovan",800),
    (501,"lebas-kodak","kodak",500),
    (502,"set-kodak","kodak",700),
    (601,"kapshan","zemestani",2200),
    (602,"poliver","zemestani",900),
    (603,"kolah-dastkesh","zemestani",300),
    (701,"kafsh-sport","kafsh",1800),
    (702,"kafsh-majlesi","kafsh",1600),
    (703,"boot","kafsh",2100),
]

for p_id,esm,daste,gheymat in kala_avalie:
    data[p_id]={"name":esm,"daste":daste,"price":gheymat}