
from GUI import *
from SİPARİŞ_CLASSI import Sipariş

if __name__ == "__main__":
    Uygulama = Ana_ekran()

    #s1 = Sipariş()
    #s2 = Sipariş()
    #s3 = Sipariş()
    #s4 = Sipariş()

    #print(s1.__dict__)
    # print(s1.__dict__.get(""))
    # print(s1.__dict__)
    # Uygulama.sipariş_görüntüle()
    Sipariş.sipariş_üret(7)

    Uygulama.ekran_döngü()