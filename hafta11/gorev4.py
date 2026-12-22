# GÖREV 4 | Uzay Görevi Kontrol Paneli (15 dk)

# İstenen: Oyuncudan yakıt, zırh ve kredi değerlerini al. Fonksiyonla göreve hazır olup olmadığını kontrol et.

# Kurallar:
# Yakıt en az 5.
# Zırh en az 30.
# Kredi en az 10.

def gorev_kontrol(yakit,zirh,kredi):
    if yakit >= 5 and zirh >= 30 and kredi >= 10:
        return "Kalkışa Hazırsın."
    else:
        return "Kalkış için gerekli ekipmanlara sahip değilsin."


yakit = int(input("Yakıt Bilgisi: "))
zirh = int(input("Zırh Bilgisi: "))
kredi = int(input("Kredi Bilgisi: "))


print(gorev_kontrol(yakit,zirh,kredi))