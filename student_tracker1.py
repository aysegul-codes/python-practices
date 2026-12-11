ogrenci_listesi = []
print("--- 5 Öğrenci Adı Girişi ---")
while len(ogrenci_listesi) < 5:
    isim = input(f"{len(ogrenci_listesi) + 1}. Öğrenci adı: ").strip()
    if isim in ogrenci_listesi:
        print("Uyarı: Bu öğrenci adı daha önce girildi! Lütfen farklı bir isim girin.")
    elif isim == "":
        print("Uyarı: İsim boş bırakılamaz!")
    else:
        ogrenci_listesi.append(isim)
 
ders_kodlari = ("PYT101", "MAT101", "ALG101")
ders_isimleri = ("Python", "Matematik", "Algoritma")

  
ogrenci_notlari = {}
print("\n--- Öğrenci Python Notları Girişi ---")
for ogrenci in ogrenci_listesi:
    while True:
        try:
            not_degeri = float(input(f"{ogrenci} adlı öğrencinin Python notu (0-100): "))
            if 0 <= not_degeri <= 100:
                ogrenci_notlari[ogrenci] = not_degeri
                break
            else:
                print("Hata: Not 0 ile 100 arasında olmalıdır!")
        except ValueError:
            print("Hata: Lütfen geçerli bir sayı giriniz!")
 

ders_kayitlari = set()
print("\n--- 5 Ders Adı Girişi (Ders Kayıtları) ---")
while len(ders_kayitlari) < 5:
    ders_adi = input(f"{len(ders_kayitlari) + 1}. Ders adı: ").strip()
    ders_duzenli = ders_adi.title() 
    
    if ders_duzenli == "":
        print("Uyarı: Ders adı boş bırakılamaz!")
    elif ders_duzenli in ders_kayitlari:
        print("Uyarı: Bu ders zaten kaydedildi!")
    else:
        ders_kayitlari.add(ders_duzenli)
 

while True:
    print("\n=== ÖĞRENCİ NOT TAKİP SİSTEMİ ===")
    print("1 - Öğrencileri Listele")
    print("2 - Notları Görüntüle")
    print("3 - Sınıf Ortalamasını Göster")
    print("4 - Başarılı / Başarısız Öğrenciler")
    print("5 - Dersleri Listele")
    print("6 - Çıkış")
    
    secim = input("İşlem seçiniz (1-6): ").strip()
    
    if secim == "1":
        print("\n--- Öğrenci Listesi ---")
        for i in range(len(ogrenci_listesi)):
            print(f"{i + 1}. {ogrenci_listesi[i]}")
            
    elif secim == "2":
        print("\n--- Öğrenci Notları ---")
        for isim, notu in ogrenci_notlari.items():
            print(f"{isim}: {notu}")
            
    elif secim == "3":
        toplam_not = sum(ogrenci_notlari.values())
        ortalama = toplam_not / len(ogrenci_notlari)
        en_yuksek = max(ogrenci_notlari.values())
        en_dusuk = min(ogrenci_notlari.values())
        
        print("\n=== SINIF BAŞARI ANALİZİ ===")
        print(f"Sınıf Ortalaması: {ortalama}")
        print(f"En Yüksek Not: {en_yuksek}")
        print(f"En Düşük Not: {en_dusuk}")
        
    elif secim == "4":
        print("\n=== BAŞARILI / BAŞARISIZ ÖĞRENCİLER ===")
        print("Başarılı Öğrenciler (Not >= 50):")
        basarili_var = False
        for isim, notu in ogrenci_notlari.items():
            if notu >= 50:
                print(f"  {isim} - {notu}")
                basarili_var = True
        if not basarili_var:
            print("  Hiç başarılı öğrenci yok.")
            
        print("\nBaşarısız Öğrenciler (Not < 50):")
        basarisiz_var = False
        for isim, notu in ogrenci_notlari.items():
            if notu < 50:
                print(f"  {isim} - {notu}")
                basarisiz_var = True
        if not basarisiz_var:
            print("  Hiç başarısız öğrenci yok.")
            
    elif secim == "5":
        print("\n--- Ders Bilgileri ve Benzersiz Kayıtlar ---")
        print("Sistemdeki Tanımlı Dersler :")
        for j in range(len(ders_kodlari)):
            print(f"  {ders_kodlari[j]} - {ders_isimleri[j]}")
            
        print("\nKullanıcının Girdiği Benzersiz Dersler :")
        for ders in ders_kayitlari:
            print(f"  - {ders}")
            
    elif secim == "6":
        print("Sistemden çıkılıyor. İyi günler!")
        break
        
    else:
        print("Geçersiz seçim! Lütfen 1 ile 6 arasında bir sayı giriniz.")