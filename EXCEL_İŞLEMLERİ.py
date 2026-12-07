
from openpyxl import Workbook

dosya_adı = Workbook()

sayfa = dosya_adı.active

sayfa["A1"] = "Gelen Malzeme Hammadde"
sayfa["B1"] = "Gelen Malzeme Türü"
sayfa["C1"] = "Giden Malzeme Türü"
sayfa["D1"] = "gelen Malzeme Tonaj"
sayfa["E1"] = "Giden Malzeme Tonaj"

dosya_adı.save("güncel_siparişler.xlsx")


