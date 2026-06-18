# =============================================================================
# BÖLÜM 3 / DERS 18: İTERATÖRLER (__iter__ VE __next__ YAPISI)
# =============================================================================
# Bir nesnenin üzerinde döngü kurulabiliyorsa (for ile dönülebiliyorsa) o nesne
# "Iterable" bir yapıdır. Arka planda döngüyü yürüten mekanizma ise "Iterator" dır.

print("--- 1. ADIM: ARKA PLANDA FOR DÖNGÜSÜ NASIL ÇALIŞIR? ---")

isimler = ["Ali", "Ozan", "Gedik"]

# Biz 'for isim in isimler:' dediğimizde Python arka planda şunu yapar:
iterator_objesi = iter(isimler) # Nesneyi iteratöre çevirir (__iter__)

while True:
    try:
        eleman = next(iterator_objesi) # Sıradaki elemanı çeker (__next__)
        print(f"Manuel Döngü Elemanı: {eleman}")
    except StopIteration:
        # Liste bitince Python otomatik olarak 'StopIteration' hatası fırlatır,
        # döngü de bu hatayı yakalayıp döngüyü sessizce bitirir.
        print("Döngü bitti, eleman kalmadı.")
        break


print("\n--- 2. ADIM: KENDİ İTERATÖRÜMÜZÜ (CUSTOM ITERATOR) YAZALIM ---")
# Bir sınıfı (Class) iteratör yapmak için __iter__ ve __next__ metotlarını ezmeliyiz.

class SiparisSayaci:
    def __init__(self, limit):
        self.limit = limit
        self.mevcut = 1

    def __iter__(self):
        return self # Kendini iteratör olarak döndürür

    def __next__(self):
        if self.mevcut <= self.limit:
            sonuc = self.mevcut
            self.mevcut += 1
            return f"Sipariş No: #{sonuc}"
        else:
            raise StopIteration # Limit bitince hatayı biz fırlatıp döngüyü durduruyoruz.

# Kendi yazdığımız iteratör nesnesini for döngüsünde kullanabiliyoruz:
bugunku_siparisler = SiparisSayaci(3)
for siparis in bugunku_siparisler:
    print(siparis)