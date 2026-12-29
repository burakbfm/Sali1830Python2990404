# GÖREV 2 | Toplam Uçuş Süresini Hesapla

# Süre: 12 dakika
# Zorluk: Kolay – Orta

# Öğrenciden istenenler
# - toplam_sure adında fonksiyon oluştur.
# - Uçuş listesini parametre alsın.
# - for döngüsüyle listedeki süreleri toplasın.
# - Toplamı return ile döndürsün.

ucuslar = [12,18,25,15,50]

def toplam_sure(liste):
    toplam = 0
    for sure in liste:
        toplam = toplam + sure
    return toplam

print(toplam_sure(ucuslar))


# TERMİNAL ÇIKTISI: Toplam uçuş süresi: 70