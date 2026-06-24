# =============================================================================
# BÖLÜM 5 / DERS 25: HATA YÖNETİMİ (TRY - EXCEPT - FINALLY) VE RAISE KULLANIMI
# =============================================================================
# Program çalışırken ortaya çıkan ve kodun yarıda kesilmesine sebep olan durumlara
# "Exception" (İstisna/Hata) denir. try-except blokları ile bu hataları yakalarız.

print("--- 1. ADIM: TEMEL TRY - EXCEPT - FINALLY BLOKLARI ---")

try:
    # Hata yapma potansiyeli olan kod bloğu buraya yazılır.
    paket_sayisi = int(input("Bugün kaç paket teslim ettiniz?: "))
    calisilan_saat = int(input("Kaç saat çalıştınız?: "))

    # Eğer kullanıcı saati 0 girerse ZeroDivisionError hatası oluşur.
    saat_basi_paket = paket_sayisi / calisilan_saat
    print(f"Saat başına düşen ortalama teslimat: {saat_basi_paket:.2f}")

except ZeroDivisionError:
    # Sadece sıfıra bölünme hatası (ZeroDivisionError) alındığında burası çalışır.
    print("HATA: Çalışma saati 0 olamaz! Sıfıra bölünme hatası engellendi.")

except ValueError:
    # Kullanıcı sayı yerine harf girerse (ValueError) burası çalışır.
    print("HATA: Lütfen terminale sadece tam sayı değerleri giriniz!")

except Exception as hata:
    # Öngörülemeyen diğer tüm genel hataları yakalamak için en sona eklenir.
    print(f"Beklenmedik bir hata oluştu: {hata}")

else:
    # Eğer try bloğundaki kodlar HİÇBİR HATA ALMADAN başarıyla biterse burası çalışır.
    print("Tebrikler, hesaplama işlemi hatasız tamamlandı.")

finally:
    # Hata çıksa da çıkmasa da, ne olursa olsun HER DURUMDA mutlaka çalışacak kod bloğudur.
    # Genellikle açık kalan veritabanı veya dosya bağlantılarını kapatmak için kullanılır.
    print("Sistem kontrolü sonlandırıldı.\n")

print("--- 2. ADIM: KENDİ HATAMIZI FIRLATMA (raise) ---")


# Belirli bir iş mantığı uymadığında Python'a manuel olarak hata fırlattırabiliriz.

def lastik_basinci_set_et(psi):
    if psi < 0:
        # Mantıksız bir değer girildiğinde manuel olarak ValueError tetikliyoruz.
        raise ValueError("Lastik basınç değeri eksi bir değer olamaz!")
    elif psi > 50:
        raise ValueError("Kritik UYARI: Bu basınç seviyesi lastiğin patlamasına sebep olur!")
    else:
        print(f"Lastik basıncı {psi} PSI olarak başarıyla ayarlandı.")


try:
    lastik_basinci_set_et(-5)  # Hata fırlatacak
except ValueError as e:
    print(f"Yakalanan Manuel Hata Mesajı: {e}")