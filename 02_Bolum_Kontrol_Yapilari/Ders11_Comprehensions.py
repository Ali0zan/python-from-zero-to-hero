# =============================================================================
# BÖLÜM 2 / DERS 11: COMPREHENSIONS (TEK SATIRDA KOLEKSİYON ÜRETME)
# =============================================================================
# Comprehensions yapısı; for döngülerini ve if koşullarını tek bir satıra sığdırarak
# listeler, sözlükler veya kümeler üretmemizi sağlayan çok popüler ve performanslı bir yöntemdir.

print("--- 1. ADIM: LIST COMPREHENSION ---")

# Eski Yöntem (Uzun Yol):
eski_liste = []
for x in range(1, 6):
    eski_liste.append(x * 2)

# Yeni Yöntem (Modern Tek Satır):
# Formül: [yapılacak_işlem for eleman in grup]
yeni_liste = [x * 2 for x in range(1, 6)]
print(f"Tek Satırda Üretilen Liste: {yeni_liste}") # [2, 4, 6, 8, 10]


print("\n--- 2. ADIM: IF KOŞULLU LIST COMPREHENSION ---")
# Sadece çift sayıların karesini listeye eklemek istiyoruz.

# Formül: [yapılacak_işlem for eleman in grup if kosul]
sayilar = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
cift_kareler = [s ** 2 for s in sayilar if s % 2 == 0]
print(f"Çift Sayıların Kareleri: {cift_kareler}") # [4, 16, 36, 64, 100]


print("\n--- 3. ADIM: DICTIONARY COMPREHENSION ---")
# Bir listedeki elemanları anahtar, elemanların uzunluklarını değer yapmak istiyoruz.

motor_markalari = ["Honda", "Yuki", "Yamaha"]
# Formül: {anahtar: deger for eleman in grup}
motor_sozlugu = {marka: len(marka) for marka in motor_markalari}
print(f"Üretilen Sözlük: {motor_sozlugu}") # {'Honda': 5, 'Yuki': 4, 'Yamaha': 6}