# GÖREV 1 | Gemi Hasar Aldı (10 dk)

# İstenen: hasar_al fonksiyonu oluştur. Zırh ve hasar miktarını alsın, kalan zırhı döndürsün.

# ⭐ Bonus – Zırh Negatif Olmasın

def hasar_al(zırh,hasar):
    if hasar > zırh:
        return "Kalan Zırh:",0
    
    return "Kalan Zırh:", zırh - hasar

zırh = int(input("Zırh bilgisini girin:"))
hasar = int(input("hasar bilgisini girin:"))

print(hasar_al(zırh,hasar))