def selamla():
    return "Merhabalar" # eğer birisi beni çağırırsa çağırıldığım yere sağ tarafımda belirtiğim bilgiyi gönderirim return ile
# fonksiyonlar def ile gösterilir def'den sonra fonksiyonun ismi yazılır ve parantez aç kapa yapılır
# fonksiyonlar kodlarımızı sakladığımız bir bloktur ve çağırılmadıkları sürece çalışmazlar.

print(selamla())


def gelismis_selamlama(isim): # isim = "Burak" # parametre olarak isim bilgisi isteyen bir fonksiyon bu fonksiyon bu bilgiyi almadan çalışmaz
    return isim +" Merhabalar Kanki" # fonksiyon aldığı parametre bilgisi ile yani isim bilgisini başka bir metinle birleştirip geri döndürdü

print(gelismis_selamlama("Burak"))