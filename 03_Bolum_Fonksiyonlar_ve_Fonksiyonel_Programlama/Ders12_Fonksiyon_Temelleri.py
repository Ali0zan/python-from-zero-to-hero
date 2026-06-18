# =============================================================================
# BÖLÜM 3 / DERS 12: FONKSİYON TANIMLAMA, PARAMETRELER VE RETURN MANTIĞI
# =============================================================================
# Fonksiyonlar, belirli bir işi yapmak için izole edilmiş, tekrar tekrar
# kullanılabilen kod bloklarıdır. "def" anahtar kelimesi ile tanımlanırlar.

print("--- 1. ADIM: PARAMETRELİ VE VARSAYILAN DEĞERLİ FONKSİYONLAR ---")

# sehir="İstanbul" -> Eğer kullanıcı şehir girmezse varsayılan olarak İstanbul alınır.
def kurye_selamla(isim, sehir="İstanbul"):
    print(f"Merhaba {isim}, {sehir} bölgesinde güvenli sürüşler dileriz!")

# Fonksiyonu çağırma
kurye_selamla("Ali Ozan") # Şehir varsayılan geldi.
kurye_selamla("Ahmet", "Ankara") # Şehir ezildi.


print("\n--- 2. ADIM: RETURN MANTIĞI VE DEĞER DÖNDÜRME ---")
# print() sadece ekrana yazı basar. return ise fonksiyonun ürettiği sonucu
# programın içinde başka yerlerde de kullanabilmemiz için dışarıya fırlatır.

def paket_basi_kazanc_hesapla(paket_sayisi, paket_ucreti):
    toplam_kazanc = paket_sayisi * paket_ucreti
    return toplam_kazanc # Sonucu dışarı gönderdik

# Dışarı fırlatılan sonucu bir değişkene eşitleyip kullanabiliyoruz.
gunluk_hakedis = paket_basi_kazanc_hesapla(25, 45)
print(f"Bugünkü Toplam Kazancınız: {gunluk_hakedis} TL")


print("\n--- 3. ADIM: DOCSTRING (FONKSİYON DOKÜMANTASYONU) ---")

def yakit_tuketimi(km, litre):
    """
    Bu fonksiyon motorun 100 km'de kaç litre yakıt tükettiğini hesaplar.
    Parametreler: km (int), litre (float)
    Dönen Değer: Ortalama tüketim (float)
    """
    return (litre / km) * 100

# Bir fonksiyonun ne işe yaradığını görmek için .__doc__ kullanılabilir.
print(yakit_tuketimi.__doc__)