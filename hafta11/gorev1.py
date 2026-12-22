# GÖREV 1 | Yakıt Deposunu Doldur (10 dk)

# İstenen: yakit_doldur fonksiyonu oluştur. Yakıta 10 eklesin. Depo kapasitesi 25'i geçmesin.

# ⭐ Bonus – Doldurulacak Miktarı Seç

# # 1. YÖNTEM İF ELSE
# def yakit_doldur(yakit): # yakıt 10 doldurur
#     if (yakit + 10) > 25:
#         return 25
#     else: 
#         return yakit + 10
# print(yakit_doldur(50))

# 2. YÖNTEM min
def yakit_doldur2(yakit,miktar ): # yakıt 10 doldurur
    return min(25, yakit + miktar)

print(yakit_doldur2(10,30))
