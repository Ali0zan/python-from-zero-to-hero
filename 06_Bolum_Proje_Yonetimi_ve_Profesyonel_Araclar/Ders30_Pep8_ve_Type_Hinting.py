# =============================================================================
# BÖLÜM 6 / DERS 30: PEP 8 KOD STANDARTLARI VE TYPE HINTING (STATİK TİP BELİRTME)
# =============================================================================
# PEP 8: Python topluluğu tarafından kabul edilmiş, kodun nasıl yazılması,
# nerede kaç boşluk bırakılması gerektiğini belirleyen resmi stil rehberidir.
# Type Hinting: Dinamik bir dil olan Python'da, hangi değişkenin veya fonksiyon
# parametresinin hangi veri tipini kabul edeceğini açıkça belirtme mimarisidir.

print("--- 1. ADIM: TYPE HINTING (TİP BELİRTME) KULLANIMI ---")

# Değişken tanımlarken iki nokta (:) koyarak tipini belirtiyoruz.
yas: int = 22
isim: str = "Ali Ozan"
aktif_kurye_mi: bool = True
motorlar: list = ["Honda Dio", "Casper Yuki"]

# Fonksiyonlarda Type Hinting:
# Parametrelerin tiplerini ve okun ucundaki (->) dönen değerin (return) tipini belirtiyoruz.
def paket_kazanci_hesapla(paket_sayisi: int, paket_ucreti: float) -> float:
    return float(paket_sayisi * paket_ucreti)

toplam_para: float = paket_kazanci_hesapla(20, 45.5)
print(f"Type Hinting ile Hesaplanan Kazanç: {toplam_para} TL")


print("\n--- 2. ADIM: KRİTİK PEP 8 KURALLARI ÖZETİ ---")

# Kural 1: Girintilemeler her zaman 4 boşluk (TAB) olmalıdır.
# Kural 2: Fonksiyonlar ve Sınıflar tanımlanırken kelimeler arasına alt çizgi (_) konmalıdır (snake_case).
# Kural 3: Sınıf (Class) isimleri her zaman büyük harfle başlamalı ve CamelCase olmalıdır (Örn: SahaKuryesi).
# Kural 4: Sabit (Constant) değiştirilmeyen değerlerin tamamı BÜYÜK HARFLE yazılır (Örn: PI_SAYISI = 3.14).
# Kural 5: Kod satırlarının uzunluğu maksimum 79 karakter olmalıdır, taşarsa alt satıra geçilmelidir.
# Kural 6: Üst düzey fonksiyonlar ve sınıf tanımlamaları arasında mutlaka 2 Boş Satır bırakılmalıdır.

def örnek_pep8_fonksiyonu():
    # Fonksiyon içindeki kodlar arasında ise ihtiyaca göre 1 boş satır bırakılabilir.
    pass