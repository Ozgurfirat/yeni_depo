from faker import Faker
import random
from datetime import date , timedelta

class Sipariş:
    index = 0
    sipariş_listesi = []
    kuruluş_adı = "Can Metal Endüstri Ltd. Şti."

    def __init__(self , mlz_hammadde : str = "?" , gelen_mlz_türü : str = "?" , giden_mlz_türü : str = "?" , gelen_mlz_tonaj : int = 0 , giden_mlz_tonaj : int = 0 , iş_alış_tarihi : str = "?" , iş_teslim_tarihi : str = "?" , yerel_sorumlu_kişi : str = "?" , yerel_sorumlu_iletişim : str = "?" , karşı_sorumlu_kişi : str = "?" , karşı_sorumlu_iletişim : str = "?" ):
        self.mlz_hammadde = mlz_hammadde
        self.gelen_mlz_türü = gelen_mlz_türü
        self.giden_mlz_türü = giden_mlz_türü
        self.gelen_mlz_tonaj = gelen_mlz_tonaj
        self.giden_mlz_tonaj = giden_mlz_tonaj
        self.iş_alış_tarihi = iş_alış_tarihi
        self.iş_teslim_tarihi = iş_teslim_tarihi
        self.teslim_kalan_gün = "?"
        self.yerel_sorumlu_kişi = yerel_sorumlu_kişi
        self.yerel_sorumlu_iletişim = yerel_sorumlu_iletişim
        self.karşı_sorumlu_kişi = karşı_sorumlu_kişi
        self.karşı_sorumlu_iletişim = karşı_sorumlu_iletişim
        self.sipariş_durumu = False
        Sipariş.sipariş_listesi.append(self) # Her oluşan siparişi listeye ekle
    @classmethod
    def sipariş_üret(cls , sipariş_adeti):
        hammadde_listesi = [
            "Bakır", "Demir", "Çelik", "Aluminyum",
            "Galvaniz", "Krom", "Siyah Demir"
        ]

        mlz_türü_listesi = [
            "Sac", "Boru", "Profil", "Oksijen Kesim", "Lazer Kesim"
        ]
        fake = Faker("tr_TR")

        for i in range(sipariş_adeti):
            t = random.randint(1 , 6)
            gün = random.randint(5 , 10)
            s1 = Sipariş(random.choice(hammadde_listesi) ,
                         random.choice(mlz_türü_listesi) ,
                         random.choice(mlz_türü_listesi) ,
                         t ,
                         t ,
                         date.today() ,
                         date.today() + timedelta(days = gün) ,
                         fake.name() ,
                         fake.phone_number() ,
                         fake.name() ,
                         fake.phone_number())

        ad = fake.name()
        print(ad)

    @classmethod
    def sipariş_sil(self):
        Sipariş.sipariş_listesi.pop(Sipariş.index)