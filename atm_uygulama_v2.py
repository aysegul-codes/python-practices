print("=== AKILLI ATM SİSTEMİ ===")
 
bakiye = 5000.0
dogru_pin = "1234"
deneme_hakki = 3
giris_basarili = False
 
while deneme_hakki > 0:
    pin = input("PIN kodunuzu giriniz: ")
    
    if pin == dogru_pin:
        print("Giriş başarılı!")
        giris_basarili = True
        break
    else:
        deneme_hakki -= 1
        if deneme_hakki > 0:
            print("Hatalı PIN! Kalan deneme hakkı:", deneme_hakki)
        else:
            print("Hatalı PIN! Kalan deneme hakkı: 0")
            print("Deneme hakkınız doldu. Hesap erişimi engellendi.")
            print("=== PROGRAM SONU ===")
 

if giris_basarili:
    while True:
        print("\n=== AKILLI ATM SİSTEMİ ===")
        print("1 - Bakiye Görüntüleme")
        print("2 - Para Yatırma")
        print("3 - Para Çekme")
        print("4 - Çıkış")
        
        secim = input("Yapmak istediğiniz işlemi seçiniz: ")
        
        if secim == "1":
            print("Mevcut bakiye:", bakiye, "TL")
            
        elif secim == "2":
            tutar = float(input("Yatırılacak tutar: "))
            if tutar > 0:
                bakiye += tutar
                print("Para yatırma işlemi başarılı.")
                print("Güncel bakiye:", bakiye, "TL")
            else:
                print("Geçersiz tutar! Yatırılacak miktar sıfırdan büyük olmalıdır.")
                
        elif secim == "3":
            tutar = float(input("Çekilecek tutar: "))
            if tutar > 0:
                if tutar <= bakiye:
                    bakiye -= tutar
                    print("Para çekme işlemi başarılı.")
                    print("Güncel bakiye:", bakiye, "TL")
                else:
                    print("Yetersiz bakiye! Bu tutarı çekemezsiniz.")
            else:
                print("Geçersiz tutar! Çekilecek miktar sıfırdan büyük olmalıdır.")
                
        elif secim == "4":
            print("Çıkış yapılıyor...")
            print("Bizi tercih ettiğiniz için teşekkür ederiz.")
            print("=== PROGRAM SONU ===")
            break
            
        else:
            print("Geçersiz işlem seçimi!")