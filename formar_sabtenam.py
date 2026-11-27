
   
   

from os import system 

while True :
    name = input("esmet ro begoo:").capitalize()
    if name == "" or name.isspace()==True :
        system("cls")
        print("moshkel dari? esmeto bezan babaaa")
        
        continue
    else:
        if name.isalpha()==True and name.isdigit()!=True:
            print("name ok", "\U0001F612")
            


           
    phone = input("shomare midi khoshgele :").strip()
    phone = phone.replace("" ," ")
    if phone.startswith("+98"):
        system("cls")
        print("moshkel dari? esmeto bezan babaaa")
        
        continue
    else:
        if  len (phone)!=11  and phone.isdigit()!=True and phone.isalnum()==True:
            print("phone ok")
            
    postal =  input("kod posti begoo :").strip().replace("-","").replace(" ","")
    if postal.isdigit()!=True :
        system("cls")
        print("bezannnnn postalo")
        
        continue
    else:
        if len (postal)!=10 and postal.startswith("0"):
            print("postal ok")
            
    age = input("senet :").strip()
    if  1<=age<=120 :
        system("cls")
        print("oskoli haji? de bezan dige")
        
        continue
    else :
         if age.isdigit()!=True :
             print("age ok")
        
        
        
            
                
    