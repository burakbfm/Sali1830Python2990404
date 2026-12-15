# GÖREV 2 | Onarım Robotu (15 dk)

# İstenen: zirh_onar fonksiyonu oluştur. Geminin zırhını verilen miktarda artır. Maksimum zırh 100 olsun.

# ⭐ Bonus – Onarım Miktarı Negatif Olamaz

def zirh_onar(zırh,onar):
    if onar < 0:
        return zırh
    
    return "Kalan Zırh:", zırh + onar

zırh = int(input("Zırh bilgisini girin:"))
onar = int(input("onar bilgisini girin:"))

print(zirh_onar(zırh,onar))