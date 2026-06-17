# =============================================================================
# BÖLÜM 1 / DERS 2: SAYI VERİ TİPLERİ (INTEGER & FLOAT) VE ARİTMETİK İŞLEMLER
# =============================================================================
# Python'da sayılar temel olarak ikiye ayrılır:
# 1. Integer (int): Tam sayılar (Örn: 5, -10, 0)
# 2. Float: Ondalıklı sayılar (Örn: 3.14, -0.5, 2.0)

# -----------------------------------------------------------------------------
# 1. Sayı Tanımlama ve Tür Kontrolü (type)
# -----------------------------------------------------------------------------
tam_sayi = 42
ondalikli_sayi = 19.95

print("--- 1. ADIM: VERİ TİPLERİ ---")
print(f"Değer: {tam_sayi} -> Veri Tipi: {type(tam_sayi)}")
print(f"Değer: {ondalikli_sayi} -> Veri Tipi: {type(ondalikli_sayi)}")

# Büyük sayıları daha rahat okumak için alt çizgi (_) kullanabilirsin. Python bunu normal sayı sayar.
buyuk_sayi = 1_000_000
print(f"Okunabilir Büyük Sayı: {buyuk_sayi}") # Çıktı: 1000000


# -----------------------------------------------------------------------------
# 2. Temel Aritmetik Operatörler
# -----------------------------------------------------------------------------
a = 15
b = 4

print("\n--- 2. ADIM: ARİTMETİK OPERATÖRLER ---")
print(f"Toplama (+): {a} + {b} = {a + b}")
print(f"Çıkarma (-): {a} - {b} = {a - b}")
print(f"Çarpma  (*): {a} * {b} = {a * b}")

# DİKKAT: Bölme işlemi sonucu iki tam sayı bölünse bile HER ZAMAN 'float' döner.
print(f"Normal Bölme (/): {a} / {b} = {a / b}") # Çıktı: 3.75

# Taban Bölme (//): Bölme sonucunun sadece tam kısmını alır, ondalığı atar.
print(f"Taban Bölme  (//): {a} // {b} = {a // b}") # Çıktı: 3

# Mod Alma (%): Bölme işleminden kalan sayıyı verir. (Tek/çift sayı bulmada çok kullanılır)
print(f"Kalanı Bulma   (%): {a} % {b} = {a % b}") # Çıktı: 3

# Üs Alma (**): Bir sayının kuvvetini hesaplar.
print(f"Üs Alma      (**): {b} ** 3 = {b ** 3}") # 4'ün küpü -> Çıktı: 64


# -----------------------------------------------------------------------------
# 3. İşlem Önceliği (Sıralama)
# -----------------------------------------------------------------------------
# Python'da matematik kuralları geçerlidir: Önce Parantez, sonra Üs, sonra Çarpma/Bölme, en son Toplama/Çıkarma.
islem = (2 + 3) * 4 ** 2 / 2
# (5) * 16 / 2 -> 80 / 2 = 40.0
print(f"\nİşlem Önceliği Sonucu: {islem}")


# -----------------------------------------------------------------------------
# 4. Tür Dönüşümleri (Type Casting)
# -----------------------------------------------------------------------------
x = 10     # int
y = 4.75   # float
z = "25"   # string (metin)

print("\n--- 3. ADIM: TÜR DÖNÜŞÜMLERİ ---")
print(f"int'ten float'a: {float(x)}")  # Çıktı: 10.0
print(f"float'tan int'e (Yuvarlamaz, kırpar): {int(y)}")  # Çıktı: 4
print(f"Metinden sayıya dönüştürme: {int(z) + 5}") # Çıktı: 30


# -----------------------------------------------------------------------------
# 5. Sayılarla Kullanılan Faydalı Gömülü Fonksiyonlar
# -----------------------------------------------------------------------------
negatif_sayi = -15
pi_sayisi = 3.14159

print("\n--- 4. ADIM: FAYDALI SAYI FONKSİYONLARI ---")
# abs(): Mutlak değer alır.
print(f"Mutlak Değer: abs({negatif_sayi}) -> {abs(negatif_sayi)}")

# round(): Sayıyı en yakın tam sayıya veya belirtilen ondalık basamağa yuvarlar.
print(f"En yakın tam sayıya yuvarla: round({pi_sayisi}) -> {round(pi_sayisi)}")
print(f"Virgülden sonra 2 basamak al: round({pi_sayisi}, 2) -> {round(pi_sayisi, 2)}")


# -----------------------------------------------------------------------------
# 6. Kısa Yol Operatörleri (Değişkeni Doğrudan Güncelleme)
# -----------------------------------------------------------------------------
skor = 100
skor += 10  # Skora 10 ekle ve skoru güncelle
skor -= 5   # Skordan 5 çıkar ve skoru güncelle
print(f"\nGüncel Skor: {skor}") # Çıktı: 105