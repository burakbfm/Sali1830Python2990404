# GÖREV 3 | Kalkış İznini Kontrol Et (10 dk)
# İstenen: Yakıt en az 5, zırh en az 30 olmalı. Fonksiyon sonucu döndürsün.

# ⭐ Bonus – Hatanın Sebebini Göster
# Yakıt veya zırh yetersiz olduğunda uygun mesajı döndür.

def kalkis_kontrol(yakit,zirh):
    if yakit < 5 and zirh < 30:
        return "HEM YAKIT HEM ZIRH KÖTÜ DURUMDA"
    elif yakit < 5:
        return "Yetersiz Yakıt"
    elif zirh < 30:
        return "Zırh Onarılmalı"
    else:
        return "Kalkış İzni Verildi!"


print("Uçak 1 " + kalkis_kontrol(10,20))
print("Uçak 2 " + kalkis_kontrol(3,45))
print("Uçak 3 " + kalkis_kontrol(10,50))
print("Uçak 4 " + kalkis_kontrol(1,2))