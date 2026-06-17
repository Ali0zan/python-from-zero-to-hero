# =============================================================================
# BÖLÜM 1 / DERS 5: SÖZLÜK VERİ TİPİ (DICTIONARY) VE EN ÇOK KULLANILAN METOTLAR
# =============================================================================
# Sözlükler (dict), verileri "Anahtar - Değer" (Key - Value) çiftleri şeklinde saklar.
# Sırasız ve değiştirilebilirdir. Süslü parantez {...} kullanılarak tanımlanırlar.

kurye_profili = {
    "isim": "Ali Ozan",
    "yas": 22,
    "motorlar": ["Honda Dio", "Casper Yuki"],
    "aktif_durum": True
}

print("--- 1. ADIM: SÖZLÜK TANIMLAMA VE ERİŞİM ---")
# get() metodu ile erişim (Eğer anahtar yoksa None döner, HATA vermez, GÜVENLİDİR)
print(f"Kurye İsmi: {kurye_profili['isim']}")
print(f"Motor Listesi: {kurye_profili.get('motorlar')}")

print("\n--- 2. ADIM: EKLEME, GÜNCELLEME VE SİLME ---")
kurye_profili["yas"] = 23 # Güncelleme
kurye_profili["sehir"] = "İstanbul" # Yeni Ekleme

# update() metodu ile toplu güncelleme
kurye_profili.update({"aktif_durum": False, "rating": 4.9})

# pop() -> Belirtilen anahtarı ve değerini sözlükten siler
kurye_profili.pop("sehir")

print("\n--- 3. ADIM: SÖZLÜK DÖNGÜLERİ VE METOTLARI ---")
print(f"Sözlüğün Anahtarları: {list(kurye_profili.keys())}")
print(f"Sözlüğün Değerleri: {list(kurye_profili.values())}")

print("\n>> Döngü ile Anahtar ve Değerleri Ekrana Yazdırma:")
for anahtar, deger in kurye_profili.items():
    print(f"Anahtar: {anahtar:12} | Değer: {deger}")