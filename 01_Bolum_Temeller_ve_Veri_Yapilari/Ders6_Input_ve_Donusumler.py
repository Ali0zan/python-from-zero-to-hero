# =============================================================================
# BÖLÜM 1 / DERS 6: KULLANICIDAN VERİ ALMA (input) VE GELİŞMİŞ TİP DÖNÜŞÜMLERİ
# =============================================================================
# input() fonksiyonu kullanıcıdan terminal aracılığıyla veri almak için kullanılır.
# ÖNEMLİ KRİTİK BİLGİ: input() ile gelen veri HER ZAMAN 'string' (metin) tipindedir!

print("--- 1. ADIM: TEMEL INPUT KULLANIMI ---")
kullanici_adi = input("Lütfen adınızı giriniz: ")
print(f"Hoş geldin, {kullanici_adi}!")

print("\n--- 2. ADIM: SAYISAL INPUT VE TİP DÖNÜŞÜMÜ ---")
# Matematiksel işlem yapabilmek için mutlaka int() veya float() kullanılmalıdır.
dogum_yili = int(input("Doğum yılınızı giriniz (Örn: 2004): "))
mevcut_yil = 2026
yas = mevcut_yil - dogum_yili
print(f"Hesaplanan Yaşınız: {yas}")

print("\n--- 3. ADIM: KOLEKSİYON DÖNÜŞÜMLERİ ---")
orijinal_liste = ["Python", "Dart", "Python", "C++", "Dart"]

# Listeyi Set'e (Kümeye) çevirerek tekrar eden elemanları tek satırda temizliyoruz.
temiz_kume = set(orijinal_liste)
print(f"Set'e Dönüşüm (Benzersiz): {temiz_kume}")

# Set yapısını tekrar Liste tipine geri döndürüyoruz (böylece indekslenebilir oluyor).
yeniden_liste = list(temiz_kume)
print(f"Tekrar Liste Hali: {yeniden_liste}")