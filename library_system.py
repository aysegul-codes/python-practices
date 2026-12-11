
kitaplar = {
    "K101": ["Sefiller", 3, 0],
    "K102": ["Suç ve Ceza", 2, 0],
    "K103": ["Kürk Mantolu Madonna", 4, 0],
    "K104": ["Simyacı", 1, 0]
}
 

def kitaplari_listele(sozluk):
    print("\n--- KİTAP LİSTESİ ---")
    for kod in sozluk:
        bilgi = sozluk[kod]
        print("Kod:", kod, "| Adı:", bilgi[0], "| Stok:", bilgi[1])
 

def kitap_ara(sozluk, kod):
    if kod in sozluk:
        return sozluk[kod]  
    else:
        return False       
 

def kitap_ekle_guncelle(sozluk):
    print("\n--- KİTAP EKLE / STOK GÜNCELLE ---")
    kod = input("Yeni kitap kodu: ")
    
    if kod in sozluk:
        print("Bu kod zaten kayıtlı.")
        ek_stok = int(input("Eklenecek stok miktarını giriniz: "))
        sozluk[kod][1] = sozluk[kod][1] + ek_stok
        print("Kitap stoğu güncellendi.")
    else:
        ad = input("Kitap adını giriniz: ")
        stok = int(input("Başlangıç stok miktarını giriniz: "))
        sozluk[kod] = [ad, stok, 0]
        print("Yeni kitap başarıyla eklendi.")

 
def kitap_odunc(sozluk):
    print("\n--- KİTAP ÖDÜNÇ VER ---")
    kod = input("Kitap kodu: ")
    
    if kod in sozluk:
        bilgi = sozluk[kod]
        if bilgi[1] >= 1:
            bilgi[1] = bilgi[1] - 1 
            bilgi[2] = bilgi[2] + 1  
            print("Kitap:", bilgi[0])
            print("Ödünç verme başarılı. Kalan stok:", bilgi[1])
        else:
            print("Üzgünüm, bu kitabın stoğu kalmadı!")
    else:
        print("Bu kodla kayıtlı kitap bulunamadı.")
 

def kitap_iade(sozluk):
    print("\n--- KİTAP İADE ET ---")
    kod = input("Kitap kodu: ")
    
    if kod in sozluk:
        bilgi = sozluk[kod]
        if bilgi[2] >= 1:
            bilgi[1] = bilgi[1] + 1  
            bilgi[2] = bilgi[2] - 1  
            print("İade başarılı. Güncel stok:", bilgi[1])
        else:
            print("Bu kitap için ödünç kaydı bulunmuyor.")
    else:
        print("Bu kodla kayıtlı kitap bulunamadı.")
 
 

while True:
    print("\n=== KÜTÜPHANE YÖNETİMİ ===")
    print("1 - Kitapları Listele")
    print("2 - Kitap Ara")
    print("3 - Kitap Ekle / Stok Güncelle")
    print("4 - Kitap Ödünç Ver")
    print("5 - Kitap İade Et")
    print("6 - Çıkış")
    
    secim = input("İşlem seçiniz: ")
    
    if secim == "1":
        kitaplari_listele(kitaplar)
        
    elif secim == "2":
        print("\n--- KİTAP ARAMA ---")
        kod = input("Kitap kodu: ")
        sonuc = kitap_ara(kitaplar, kod)
        
        if sonuc != False:
            print("Kitap Adı:", sonuc[0], "| Stok:", sonuc[1])
        else:
            print("Aradığınız kodla eşleşen kitap bulunamadı.")
            
    elif secim == "3":
        kitap_ekle_guncelle(kitaplar)
        
    elif secim == "4":
        kitap_odunc(kitaplar)
        
    elif secim == "5":
        kitap_iade(kitaplar)
        
    elif secim == "6":
        print("Sistemden çıkılıyor...")
        break
    else:
        print("Geçersiz seçim!")