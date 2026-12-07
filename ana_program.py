
from GUI import *
from Sipariş_classı import Sipariş


def açılış_işlemleri():
    Sipariş.index = 0
    Uygulama.sipariş_görüntüle(Sipariş.sipariş_listesi[Sipariş.index])
    Uygulama.sil_tuşu.config(command = kayıt_sil)
    Uygulama.ekle_tuşu.config(command = kayıt_ekle)
    Uygulama.güncelle_tuşu.config(command = kayıt_güncelle)


def kayıt_sil():
    cevap = Uygulama.silme_onayı()
    if cevap:
        Sipariş.sipariş_sil()
        Uygulama.ileri()

def kayıt_ekle():
    pass

def kayıt_güncelle():
    # print(Sipariş.sipariş_listesi[Sipariş.index].__dict__.items())
    # ekranda görünen siparişe ait tüm verilerin sözlüğünü listeye çevirir
    değerler_listesi = list(Sipariş.sipariş_listesi[Sipariş.index].__dict__.keys())
    ekrandan_okunanlar = []
    for okunan in Uygulama.değişkenler_listesi:
        ekrandan_okunanlar.append(okunan.get())

    # print(f"EKRANDAN OKUNAN VERİLERİN LİSTESİ: {ekrandan_okunanlar}")
    # print("____________________________________")
    for  yeni_değer , anahtar in zip(ekrandan_okunanlar , değerler_listesi):
        Sipariş.sipariş_listesi[Sipariş.index].__dict__[anahtar] = yeni_değer
    Sipariş.sipariş_listesi[Sipariş.index].sipariş_durumu = Uygulama.iş_durumu_değ.get()

if __name__ == "__main__":

    Uygulama = Ana_ekran()

    Sipariş.sipariş_üret(7)
    açılış_işlemleri()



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