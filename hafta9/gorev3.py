# GÖREV 3 | Uçuş Fonksiyonu (10 dk)

# İstenen: ucus_yap fonksiyonu yaz. Yeterli yakıt varsa 5 azaltıp yeni miktarı döndürsün. Yetersizse miktarı değiştirmesin.

def ucus_yap(yakit):
    if yakit >= 5:
        return "Uçuş sonrası kalan yakıt: " + str(yakit - 5)
    else:
        return "Uçuş yapmaya yetecek yakıtınız yok eksik yakıt miktarı: " + str(5 -yakit)

print(ucus_yap(30))

print(ucus_yap(4))

