
from datetime import date, timedelta

from faker import Faker
import random

class Sipariş:
    index = 0
    sipariş_listesi = []
    kuruluş_adı = "Can Metal Endüstri Ltd. Şti."

    def __init__(self , mlz_hammadde = "?",
                 gelen_mlz_türü = "?" , giden_mlz_türü = "?",
                 gelen_mlz_tonaj = 0 , giden_mlz_tonaj = 0 ,
                 iş_alış_tarihi = "?" , iş_teslim_tarihi = "?",
                 yerel_sorumlu_kişi = "?", yerel_sorumlu_iletişim ="?",
                 karşı_sorumlu_kişi="?", karşı_sorumlu_iletişim="?" ,
                 ):

        self.mlz_hammadde = mlz_hammadde
        self.gelen_mlz_türü = gelen_mlz_türü
        self.giden_mlz_türü = giden_mlz_türü
        self.gelen_mlz_tonaj = gelen_mlz_tonaj
        self.giden_mlz_tonaj = giden_mlz_tonaj
        self.iş_alış_tarihi = iş_alış_tarihi
        self.iş_teslim_tarihi = iş_teslim_tarihi
        self.teslimata_kalan_gün = " ? "
        self.yerel_sorumlu_kişi = yerel_sorumlu_kişi
        self.yerel_sorumlu_iletişim = yerel_sorumlu_iletişim
        self.karşı_sorumlu_kişi =karşı_sorumlu_kişi
        self.karşı_sorumlu_iletişim = karşı_sorumlu_iletişim
        self.sipariş_durumu = False
        Sipariş.sipariş_listesi.append(self) # her oluşlan siparişi listeye ekle

    @classmethod
    def sipariş_üret(cls , sipariş_adeti):
        hammade_listesi = ["Bakır", "Demir", "Çelik", "Aluminyum","Galvaniz", "Krom", "Siyah Demir"]
        mlz_türü_listesi = ["Sac", "Boru", "Profil", "Oksijen Kesim", "Lazer Kesim"]
        fake = Faker("tr_TR")
        for i in range(sipariş_adeti):
            t = random.randint(1, 6)
            gün = random.randint(5,10)
            s1 = Sipariş(random.choice(hammade_listesi) ,
                         random.choice(mlz_türü_listesi) ,
                         random.choice(mlz_türü_listesi) ,
                         t ,
                         t ,
                         date.today() ,
                         date.today() + timedelta(days = gün) ,
                         fake.name() ,   # -yerel sorumlu adı
                         fake.phone_number() , # yerel sorumlı no
                         fake.name(),  # karşı sorumlu adı
                         fake.phone_number(), # karşı sorumlu no
                         )


        for i in Sipariş.sipariş_listesi:
            print(i.__dict__)

    @classmethod
    def sipariş_sil(cls):
        Sipariş.sipariş_listesi.pop(Sipariş.index)











