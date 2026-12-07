
from GUI import *
from SİPARİŞ_CLASSI import Sipariş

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
    #Ekranda görünen siparişe ait tüm verilerin sözlüğünü listeye çevirir.
    değerler_listesi = list(Sipariş.sipariş_listesi[Sipariş.index].__dict__.keys())
    ekrandan_okunanlar = []
    for okunan in Uygulama.değişkenler_listesi:
        ekrandan_okunanlar.append(okunan.get())

    #print(f"EKRANDAN OKUNAN VERİLERİN LİSTESİ : {ekrandan_okunanlar}")
    print("_____________________________________________________________")

    for yeni_değer , anahtar in zip(ekrandan_okunanlar , değerler_listesi):
        Sipariş.sipariş_listesi[Sipariş.index].__dict__[anahtar] = yeni_değer
    Sipariş.sipariş_listesi[Sipariş.index].sipariş_durumu = Uygulama.iş_durumu_değ.get()


    #print(değerler_listesi)

if __name__ == "__main__":
    Uygulama = Ana_ekran()
    Sipariş.sipariş_üret(7)
    açılış_işlemleri()

    #s1 = Sipariş()
    #s2 = Sipariş()
    #s3 = Sipariş()
    #s4 = Sipariş()

    #print(s1.__dict__)
    # print(s1.__dict__.get(""))
    # print(s1.__dict__)
    # Uygulama.sipariş_görüntüle()

    Uygulama.ekran_döngü()