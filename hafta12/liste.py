ogrenci1 = "Ege"
ogrenci2 = "Akif"
ogrenci3 = "Yiğit"
ogrenci4 = "Eyüp"
ogrenci5 = "Alya"
ogrenci6 = "Ahmet Tuna"

# Köşeli parantez demek liste demek. Virgül ile ayırarak birden fazla veriyi saklayabiliyorum.
# "Metinsel" String yani metinsel ifadeler
# 5 integer yani sayısal ifadeler

ogrenciler = ["Ege", "Akif", "Yiğit", "Eyüp", "Alya", "Ahmet Tuna"]

print(ogrenciler)

ogrenciSayisi = len(ogrenciler)
print(ogrenciSayisi) # length = len = uzunluk. | len(x) x listesinin kaç elamanı varsa bana sayısal olarak verir.

print(ogrenciler[3]) # liste[x] x deki konumda kim varsa onu verir. Örnek: ogrenciler[3] 3 numaralı kişiyi vericek yani Eyüp

ogrenciler.append("Burak") # x.append("y") x listeine "y" elemanını ekler. Eklenen eleman listenin sonuna eklenir.

print(ogrenciler)


# YENİ KOMUTLAR:
# - x[]: Liste oluşturur.
# - x.append(): Listeye yeni eleman ekler
# - x.len(): Eleman sayısını verir
# - liste[0]: 0. yani ilk elemanı verir