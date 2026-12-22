# GÖREV 2 | Zırh Onarım Robotu (15 dk)

# İstenen: Geminin zırhına verilen miktarda onarım uygula. Zırh en fazla 100 olsun.

# ⭐ Bonus – Hasarlı Gemi Uyarısı
# Zırh onarım sonrasında 30'un altında kalırsa uyarı göster.

# zirh_onar diye fonksiyon oluşturcaksınız.
# zirgh ve miktar adında 2 parametre alıcak

def zirh_onar(zirh, miktar):
    return min(100, zirh + miktar)

zirh = zirh_onar(10,50)

print("Zırın: ", zirh)

if zirh < 30:
    print("UYARI: Gemi Hasarlı!")