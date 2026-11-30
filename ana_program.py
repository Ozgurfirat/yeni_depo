
from GUI import *
from Sipariş_classı import Sipariş

if __name__ == "__main__":


    Uygulama = Ana_ekran()
    Sipariş.sipariş_üret(7)

    # s1 = Sipariş("Bakır" , "Boru" , "Kaynak" , "2.0" ,
    #              "2.0" , "30.11.2026" , "10.12.2026" , "Eyüp Can",
    #              "45613215646" , "Davut Can" , "5415646")
    # s2 = Sipariş()
    # # s3 = Sipariş()
    # # s4 = Sipariş()
    # print(s1.__dict__)
    # print(s1.__dict__.get("mlz_hammadde"))
    # print(s1.__dict__)
    # Uygulama.sipariş_görüntüle(s1)



    Uygulama.ekran_döngü()