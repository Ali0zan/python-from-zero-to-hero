# =============================================================================
# BÖLÜM 3 / DERS 14: LAMBDA FONKSİYONLARI, MAP, FILTER VE REDUCE
# =============================================================================
# Lambda: Tek satırlık, isimsiz (anonymous) hızlı fonksiyonlar yazmamızı sağlar.
# map(): Bir fonksiyonu, bir koleksiyonun tüm elemanlarına topluca uygular.
# filter(): Bir koleksiyondaki elemanları, bir koşula göre süzerek ayıklar.

print("--- 1. ADIM: LAMBDA (TEK SATIRLIK FONKSİYON) ---")

# Normal Fonksiyon:
def kare_al_normal(x): return x ** 2

# Lambda Hali:
kare_al_lambda = lambda x: x ** 2
print(f"Lambda ile 5'in Karesi: {kare_al_lambda(5)}")

# İki bilinmeyenli lambda
topla = lambda a, b: a + b
print(f"Lambda Toplam: {topla(10, 20)}")


print("\n--- 2. ADIM: map() FONKSİYONU ---")
# Elimizdeki sipariş fiyatlarına topluca %20 kurye hakediş payı ekleyelim.

siparisler = [120, 250, 80, 400]
# map(fonksiyon, uygulanacak_liste) -> Sonucu görmek için list() içine sarmalıyız.
net_kazanclar = list(map(lambda fiyat: fiyat * 0.20, siparisler))
print(f"Kurye Net Hakediş Listesi: {net_kazanclar}")


print("\n--- 3. ADIM: filter() FONKSİYONU ---")
# Bir listeden sadece 4.5 üzerindeki müşteri puanlarını (rating) süzmek istiyoruz.

puanlar = [4.2, 4.9, 3.8, 4.7, 5.0, 3.5]
# filter(koşul_fonksiyonu, uygulanacak_liste)
yuksek_puanlar = list(filter(lambda puan: puan >= 4.5, puanlar))
print(f"4.5 Üzeri Harika Puanlar: {yuksek_puanlar}")


print("\n--- 4. ADIM: reduce() FONKSİYONU ---")
# Koleksiyon elemanlarını kümülatif (birbiri üstüne ekleyerek) tek bir değere indirger.
# Python 3 ile birlikte gömülü olmaktan çıkarılıp 'functools' kütüphanesine taşınmıştır.
from functools import reduce

sayilar = [1, 2, 3, 4, 5] # 1*2*3*4*5 = 120 (Faktöriyel simülasyonu)
faktoriyel_sonuc = reduce(lambda x, y: x * y, sayilar)
print(f"reduce() ile Çarpım Sonucu: {faktoriyel_sonuc}")