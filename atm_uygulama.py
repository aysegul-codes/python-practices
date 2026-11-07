print(" === AKILLI ATM SİSTEMİ ===")

bakiye = 5000
 
dogru_pin = "1234"
 
pin = input("pin kodunuzu giriniz: ")
 
if pin == dogru_pin:
 
    print("giris yapildi.")
 
    print("1 - bakiye goruntuleme")
 
    print("2 - para yatirma")
 
    print("3 - para cekme")
 
    secim = input("islem seciniz: ")
 
    if secim == "1":
 
        print("mevcut bakiye:", bakiye, "TL")
 
        print("=== PROGRAM SONU ===")
 
    elif secim == "2":
 
        tutar = float(input("yatirilacak tutar: "))
 
        if tutar > 0:
 
            bakiye += tutar
 
            print("para yatirma islemi basarili.")
 
            print("guncel bakiye:", bakiye, "TL")
 
            print("=== PROGRAM SONU ===")
 
        else:
 
            print("gecersiz tutar yatirilacak miktar sifirdan büyük olmalidir.")
 
            print("=== PROGRAM SONU ===")
 
    elif secim == "3":
 
        tutar = float(input("cekilecek tutar: "))
 
        if tutar > 0:
 
            if tutar <= bakiye:
 
                bakiye -= tutar
 
                print("para cekme islemi basarili.")
 
                print("guncel bakiye:", bakiye, "TL")
 
                print("=== PROGRAM SONU ===")
 
            else:
 
                print("yetersiz bakiye mecvcut bakiye:", bakiye, "TL")
 
                print("=== PROGRAM SONU ===")
 
        else:
 
            print("gecersiz tutar cekilecek miktar sifirdan buyuk olmalidir.")
 
            print("=== PROGRAM SONU ===")
 
    else:
 
        print("gecersiz islem secimi")
 
        print("=== PROGRAM SONU ===")
 
else:
 
    print("hatali pin kodu islem gerceklestirilemedi.")
 
    print("=== PROGRAM SONU ===")
 
 