# GÖREV 3 | Onarım Kaç Kredi? (10 dk)

# İstenen: Bir zırh puanını onarmak a. Eksik zırh miktarına göre maliyet hesaplayan bir fonksiyon oluştur.

# ⭐ Bonus – Tam Zırh
# Zırh zaten 100 ise onarım maliyeti 0 olsun.

def onarim_maliyet(zirh):
    if zirh >= 100:
        return 0
    
    return (100 - zirh) * 2

print("Onarım bedeli:", onarim_maliyet(70))
print("Onarım bedeli:", onarim_maliyet(50))
print("Onarım bedeli:", onarim_maliyet(100))