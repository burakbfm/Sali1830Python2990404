# GÖREV 1 | Yeni Uçuş Kaydı Ekle

# Süre: 10 dakika
# Zorluk: Kolay

# Öğrenciden istenenler:
# - Uçuş sürelerini tutan liste oluştur.
# - Başlangıçta 12 ve 18 dakikalık iki uçuş olsun.
# - Kullanıcıdan yeni uçuş süresi al.
# - Bu süreyi listeye ekle.
# - Son listeyi ve toplam uçuş sayısını göster.

ucuslar = [12, 18]

yeni_ucus = int(input("Yeni Uçuş Süresini Giriniz: "))

ucuslar.append(yeni_ucus)

print("Uçuş Süreleri:" , ucuslar)
print("Toplam Uçuş Sayısı:" , len(ucuslar))