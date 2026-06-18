# =============================================================================
# BÖLÜM 3 / DERS 16: PYTHON DECORATORS (SÜSLEYİCİLERİ) MANTIĞI
# =============================================================================
# Decorator'lar, mevcut bir fonksiyonun orijinal koduna hiç dokunmadan, ona
# ekstra özellikler, loglama, güvenlik duvarları veya performans testleri ekleyen yapılardır.

import time

print("--- 1. ADIM: DECORATOR TANIMLAMA VE KULLANIMI ---")


# Süsleyici Fonksiyonumuz (Loglama ve Süre Ölçme işi yapacak)
def performans_sayaci(orijinal_fonksiyon):
    def wrapper(*args, **kwargs):  # Esnek parametre verdik ki her fonksiyona uysun
        baslangic = time.time()
        print(f">> Log: '{orijinal_fonksiyon.__name__}' fonksiyonu çalışmaya başladı...")

        # Orijinal fonksiyonu burada çalıştırıp sonucunu alıyoruz
        sonuc = orijinal_fonksiyon(*args, **kwargs)

        bitis = time.time()
        print(f">> Log: İşlem tamamlandı. Geçen süre: {bitis - baslangic:.4f} saniye.\n")
        return sonuc

    return wrapper  # Hazırladığımız süslü paketi döndürüyoruz


# Bir fonksiyonu süslemek için başına @ işareti koyup decorator adını yazarız.
@performans_sayaci
def buyuk_veriyi_isle():
    # 1'den 10 milyona kadar olan sayıları listeye ekleyen ağır bir işlem
    liste = [x for x in range(1, 10_000_000)]
    return len(liste)


@performans_sayaci
def kurye_bilgi_yazdir(isim, motor):
    time.sleep(0.5)  # Yapay olarak yarım saniye bekletelim
    print(f"Kurye: {isim} - Araç: {motor}")


# Fonksiyonları normal çağırıyoruz ama decorator sayesinde ekstra loglar ekrana akıyor:
buyuk_veriyi_isle()
kurye_bilgi_yazdir("Ali Ozan", "Honda Dio")