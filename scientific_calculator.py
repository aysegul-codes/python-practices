import math
 
 
def toplama(a, b):
    return a + b
 
 
def cikarma(a, b):
    return a - b
 
 
def carpma(a, b):
    return a * b
 
 
def bolme(a, b):
    return a / b
 
 
def us_alma(taban, us):
    return math.pow(taban, us)
 
 
def karekok(sayi):
    return math.sqrt(sayi)
 
 
def faktoriyel(n):
    sonuc = 1
    for i in range(1, n + 1):
        sonuc *= i
    return sonuc
 
 
def dogal_logaritma(sayi):
    return math.log(sayi)
 
 
def logaritma_10(sayi):
    return math.log10(sayi)
 
 
def sinus(aci_derece):
    radyan = math.radians(aci_derece)
    return math.sin(radyan)
 
 
def kosinus(aci_derece):
    radyan = math.radians(aci_derece)
    return math.cos(radyan)
 
 
def tanjant(aci_derece):
    radyan = math.radians(aci_derece)
    return math.tan(radyan)
 
 
def basamak_yuvarla(sayi, basamak):
    return round(sayi, basamak)
 
 
def asagi_yuvarla(sayi):
    return math.floor(sayi)
 
 
def yukari_yuvarla(sayi):
    return math.ceil(sayi)
 
 
def gecmis_goster(gecmis_listesi):
    print("\n======= İŞLEM GEÇMİŞİ =======")
    if len(gecmis_listesi) == 0:
        print("Henüz kayıtlı işlem bulunmamaktadır.")
    else:
        for i in range(len(gecmis_listesi)):
            print(f"{i + 1}. {gecmis_listesi[i]}")
    print(f"Toplam işlem sayısı: {len(gecmis_listesi)}")
 
 
def main():
    gecmis = []
 
    while True:
        print("\n======= SCIENTIFIC CALCULATOR =======")
        print("1. Toplama")
        print("2. Çıkarma")
        print("3. Çarpma")
        print("4. Bölme")
        print("5. Üs Alma")
        print("6. Karekök")
        print("7. Faktöriyel")
        print("8. Logaritma")
        print("9. Trigonometrik İşlemler")
        print("10. Yuvarlama İşlemleri")
        print("11. İşlem Geçmişi")
        print("0. Çıkış")
 
        secim = int(input("Seçiminiz: "))
 
        if secim == 0:
            print("Programdan çıkılıyor.")
            break
 
        elif secim == 1:
            a = float(input("Birinci sayıyı giriniz: "))
            b = float(input("İkinci sayıyı giriniz: "))
            sonuc = toplama(a, b)
            print("Sonuç:", sonuc)
            gecmis.append(f"{a} + {b} = {sonuc}")
 
        elif secim == 2:
            a = float(input("Birinci sayıyı giriniz: "))
            b = float(input("İkinci sayıyı giriniz: "))
            sonuc = cikarma(a, b)
            print("Sonuç:", sonuc)
            gecmis.append(f"{a} - {b} = {sonuc}")
 
        elif secim == 3:
            a = float(input("Birinci sayıyı giriniz: "))
            b = float(input("İkinci sayıyı giriniz: "))
            sonuc = carpma(a, b)
            print("Sonuç:", sonuc)
            gecmis.append(f"{a} * {b} = {sonuc}")
 
        elif secim == 4:
            a = float(input("Bölünen sayıyı giriniz: "))
            b = float(input("Bölen sayıyı giriniz: "))
            if b == 0:
                print("Hata: Sıfıra bölme yapılamaz!")
            else:
                sonuc = bolme(a, b)
                print("Sonuç:", sonuc)
                gecmis.append(f"{a} / {b} = {sonuc}")
 
        elif secim == 5:
            taban = float(input("Taban değerini giriniz: "))
            us = float(input("Üs değerini giriniz: "))
            sonuc = us_alma(taban, us)
            print("Sonuç:", sonuc)
            gecmis.append(f"{taban}^{us} = {sonuc}")
 
        elif secim == 6:
            sayi = float(input("Karekökü alınacak sayıyı giriniz: "))
            if sayi < 0:
                print("Hata: Negatif sayıların karekökü alınamaz!")
            else:
                sonuc = karekok(sayi)
                print("Sonuç:", sonuc)
                gecmis.append(f"sqrt({sayi}) = {sonuc}")
 
        elif secim == 7:
            sayi = float(input("Faktöriyeli alınacak sayıyı giriniz: "))
            if sayi < 0 or int(sayi) != sayi:
                print("Hata: Faktöriyel yalnızca negatif olmayan tam sayılar için hesaplanabilir!")
            else:
                n = int(sayi)
                sonuc = faktoriyel(n)
                print("Sonuç:", sonuc)
                gecmis.append(f"{n}! = {sonuc}")
 
        elif secim == 8:
            print("1. Doğal Logaritma (ln)")
            print("2. 10 Tabanında Logaritma (log10)")
            log_secim = int(input("Logaritma türünü seçiniz: "))
            sayi = float(input("Sayıyı giriniz: "))
 
            if sayi <= 0:
                print("Hata: Sıfır veya negatif sayıların logaritması alınamaz!")
            elif log_secim == 1:
                sonuc = dogal_logaritma(sayi)
                print("Sonuç:", sonuc)
                gecmis.append(f"ln({sayi}) = {sonuc}")
            elif log_secim == 2:
                sonuc = logaritma_10(sayi)
                print("Sonuç:", sonuc)
                gecmis.append(f"log10({sayi}) = {sonuc}")
            else:
                print("Hata: Geçersiz logaritma seçimi!")
 
        elif secim == 9:
            print("1. Sinüs (sin)")
            print("2. Kosinüs (cos)")
            print("3. Tanjant (tan)")
            tri_secim = int(input("Trigonometrik fonksiyonu seçiniz: "))
            aci = float(input("Açı değerini derece cinsinden giriniz: "))
 
            if tri_secim == 1:
                sonuc = sinus(aci)
                print("Sonuç:", sonuc)
                gecmis.append(f"sin({aci}°) = {sonuc}")
            elif tri_secim == 2:
                sonuc = kosinus(aci)
                print("Sonuç:", sonuc)
                gecmis.append(f"cos({aci}°) = {sonuc}")
            elif tri_secim == 3:
                if abs(aci % 180 - 90) < 1e-9:
                    print("Hata: Bu açı için tanjant tanımsızdır!")
                else:
                    sonuc = tanjant(aci)
                    print("Sonuç:", sonuc)
                    gecmis.append(f"tan({aci}°) = {sonuc}")
            else:
                print("Hata: Geçersiz trigonometrik işlem seçimi!")
 
        elif secim == 10:
            print("1. Belirtilen basamak sayısına yuvarlama")
            print("2. Aşağı yuvarlama (floor)")
            print("3. Yukarı yuvarlama (ceil)")
            yuv_secim = int(input("Yuvarlama türünü seçiniz: "))
            sayi = float(input("Sayıyı giriniz: "))
 
            if yuv_secim == 1:
                basamak = int(input("Ondalık basamak sayısını giriniz: "))
                sonuc = basamak_yuvarla(sayi, basamak)
                print("Sonuç:", sonuc)
                gecmis.append(f"round({sayi}, {basamak}) = {sonuc}")
            elif yuv_secim == 2:
                sonuc = asagi_yuvarla(sayi)
                print("Sonuç:", sonuc)
                gecmis.append(f"floor({sayi}) = {sonuc}")
            elif yuv_secim == 3:
                sonuc = yukari_yuvarla(sayi)
                print("Sonuç:", sonuc)
                gecmis.append(f"ceil({sayi}) = {sonuc}")
            else:
                print("Hata: Geçersiz yuvarlama seçimi!")
 
        elif secim == 11:
            gecmis_goster(gecmis)
 
        else:
            print("Hata: Geçersiz menü seçimi! Lütfen tekrar deneyiniz.")
 
 
main()
 