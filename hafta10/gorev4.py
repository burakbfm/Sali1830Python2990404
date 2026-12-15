# GÖREV 2 | Mini Proje: Uzay Bakım Terminali (15 dk)

# İstenen: Geminin mevcut zırhını ve onarım maliyetini göster. Yeterli kredi varsa oyuncu gemisini tamir edebilsin.

# Önceki görevdeki fonksiyon kullanılacak.

def onarim_maliyet(zirh):
    if zirh >= 100:
        return 0
    
    return (100 - zirh) * 2

zirh = 70
kredi = 30

print("=== BAKIM TERMİNALİ ===")
print("Zırh:", zirh)
print("Kredi:", kredi)

maliyet = onarim_maliyet(zirh)
print("Onarım Bedeli:", maliyet)

secim = input("Onarım Yapılsın Mı? (e/h): ")

if secim == "e":
    if kredi >= maliyet:
        kredi -= maliyet
        zirh = 100
        print("Onarım Tamamlandı")
    else:
        print("Yetersiz Kredi!")
else:
    print("Onarım iptal Edildi")

print("Son Zırh:", zirh)
print("Kalan Kredi:", kredi)