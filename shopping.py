

print("===  AKILLI ALIŞVERİŞ FATURASI ===")

isim =input("Müşteri ADI :")

print(isim)

u_ad1 =(str(input("1.Ürün Adı :")))
u_fiyat1 =(float(input("1.Ürün fiyatı :")))
u_adedi1 =(float(input("1.Ürün Adedi :")))

u_ad2 =(str(input("2.Ürün Adı :")))
u_fiyat2 =(float(input("2.Ürün fiyatı :")))
u_adedi2 =(float(input("2.Ürün Adedi :")))


u_ad3 =(str(input("3.Ürün Adı :")))
u_fiyat3 =(float(input("3.Ürün fiyatı :")))
u_adedi3 =(float(input("3.Ürün Adedi :")))


print(" === Fatura === ")


sonuc1 = u_fiyat1 * u_adedi1
sonuc2 = u_fiyat2 * u_adedi2
sonuc3 = u_fiyat3 * u_adedi3

print(f"{u_ad1}: {sonuc1} TL")
print(f"{u_ad2}: {sonuc2} TL")
print(f"{u_ad3}: {sonuc3} TL")



ara_toplam = sonuc1 + sonuc2 + sonuc3
kdv = ara_toplam * 0.20
genel_toplam = ara_toplam + kdv

print(f"Ara Toplam : {ara_toplam} TL" )
print(f"KDV(%20 :   {kdv} TL")
print(f"Genel Toplam :  {genel_toplam} TL \n")




print (f"Ara toplam 1000 Tl üzerinde mi ?: { ara_toplam >=1000} ")
print  (f"Toplam ürün adedi en az 5 mi?: {genel_toplam >=5} ")
print  (f"Her iki koşul da sağlanıyor mu?: { (genel_toplam >= 1000 )  and (genel_toplam >= 5)}\n")



print(" === Program Sonu ===")