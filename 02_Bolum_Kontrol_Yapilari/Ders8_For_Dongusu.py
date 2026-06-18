# =============================================================================
# BÖLÜM 2 / DERS 8: DÖNGÜLER - 1: FOR DÖNGÜSÜ VE range() FONKSİYONU
# =============================================================================
# For döngüsü; listeler, sözlükler, stringler veya belirli bir sayı aralığı
# gibi eleman grubu (iterable) üzerinde sırayla dönerek işlem yapmayı sağlar.

print("--- 1. ADIM: LİSTELER VE STRINGLER ÜZERİNDE FOR ---")

# Liste üzerinde dönme
motorlar = ["Honda Dio", "Casper Yuki", "Yamaha NMAX"]
for motor in motorlar:
    print(f"Depoda kayıtlı araç: {motor}")

print("-" * 30)
# String üzerinde dönme (Her harfi tek tek yakalar)
isim = "Ozan"
for harf in isim:
    print(f"Harf: {harf}")


print("\n--- 2. ADIM: range() FONKSİYONU KULLANIMI ---")
# range(başlangıç, bitiş, adım_sayısı) -> Bitiş değerini dahil etmez.

print(">> 1'den 5'e kadar sayılar:")
for sayi in range(1, 6):
    print(f"Sayı: {sayi}")

print(">> 0'dan 10'a kadar 2'şer sayma:")
for çift_sayi in range(0, 11, 2):
    print(f"Çift Sayı: {çift_sayi}")


print("\n--- 3. ADIM: SÖZLÜKLERDE (DICT) FOR DÖNGÜSÜ ---")
kurye_bilgi = {"Ad": "Ali", "Sehir": "Istanbul", "Rating": 4.9}

# .items() ile hem anahtarı (key) hem değeri (value) aynı anda çekeriz.
for anahtar, deger in kurye_bilgi.items():
    print(f"Kurye {anahtar} bilgisi: {deger}")