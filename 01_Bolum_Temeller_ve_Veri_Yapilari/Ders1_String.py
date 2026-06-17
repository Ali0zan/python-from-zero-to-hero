# =============================================================================
# BÖLÜM 1 / DERS 1: METİNSEL VERİ TİPİ (STRING) VE EN ÇOK KULLANILAN METOTLAR
# =============================================================================
# Python'da metinsel ifadeler 'String' (str) olarak adlandırılır.
# Tek tırnak ('...'), çift tırnak ("...") veya üç tırnak ("""...""") ile tanımlanabilirler.

# -----------------------------------------------------------------------------
# 1. String Tanımlama ve Kaçış Karakterleri (Escape Characters)
# -----------------------------------------------------------------------------
metin1 = 'Python öğreniyorum'
metin2 = "İstanbul'un hava durumu" # İçeride tek tırnak varsa dışarıda çift tırnak avantajlıdır.

# \n -> Alt satıra geçme, \t -> Bir tab boşluk bırakma karakteridir.
alt_satir = "Merhaba,\nBugün Python derslerinin 1. günündeyiz."
print("--- 1. ADIM: TANIMLAMA VE KAÇIŞ KARAKTERLERİ ---")
print(alt_satir)


# -----------------------------------------------------------------------------
# 2. String Birleştirme (Concatenation) ve Formatlama (f-string)
# -----------------------------------------------------------------------------
isim = "Ali"
soyisim = "Ozan"

# Eski Yöntem: + işareti ile birleştirme
tam_isim_eski = isim + " " + soyisim

# Yeni ve En Profesyonel Yöntem: f-string (Formatlama)
# Süslü parantez içine doğrudan değişkenleri veya Python kodlarını yazabiliriz.
tam_isim_yeni = f"Geliştirici Adı: {isim} {soyisim.upper()}"

print("\n--- 2. ADIM: STRING FORMATLAMA ---")
print(tam_isim_yeni)


# -----------------------------------------------------------------------------
# 3. String İndeksleme (Indexing) ve Parçalama (Slicing)
# -----------------------------------------------------------------------------
# Python'da sayma sayıları 0'dan başlar. [-1] ise her zaman son karakteri verir.
# Formül: metin[başlangıç : bitiş : adım_sayısı] (Bitiş indeksi dahil edilmez)

kurs_adi = "Sıfırdan İleri Seviye Python"

print("\n--- 3. ADIM: İNDEKSLEME VE PARÇALAMA ---")
print(f"İlk Karakter [0]: {kurs_adi[0]}")      # Çıktı: S
print(f"Son Karakter [-1]: {kurs_adi[-1]}")    # Çıktı: n
print(f"İlk 8 Karakter [0:8]: {kurs_adi[0:8]}") # Çıktı: Sıfırdan
print(f"Metni Tersine Çevirme [::-1]: {kurs_adi[::-1]}") # Mülakatlarda sıkça sorulur.


# -----------------------------------------------------------------------------
# 4. En Çok Kullanılan String Metotları (Fonksiyonları)
# -----------------------------------------------------------------------------
orijinal_metin = "  pyThon dErsleRi bAşlaDı!  "

print("\n--- 4. ADIM: EN POPÜLER STRING METOTLARI ---")

# upper() & lower() -> Harflerin tamamını büyütür veya küçültür
print(f"Büyük Harf (upper): {orijinal_metin.upper()}")
print(f"Küçük Harf (lower): {orijinal_metin.lower()}")

# strip() -> Sağdaki ve soldaki gereksiz boşlukları temizler
temiz_metin = orijinal_metin.strip()
print(f"Boşlukları Temizle (strip): '{temiz_metin}'")

# capitalize() & title() -> İlk harfi veya her kelimenin ilk harfini büyütür
print(f"Sadece İlk Harf (capitalize): {temiz_metin.capitalize()}")
print(f"Kelimelerin İlk Harfi (title): {temiz_metin.title()}")

# replace() -> Metin içindeki bir ifadeyi yenisiyle değiştirir
yeni_metin = temiz_metin.replace("bAşlaDı!", "Harika Gidiyor.")
print(f"Metin Değiştirme (replace): {yeni_metin}")

# split() -> Metni belirtilen karaktere göre böler ve bir LİSTE (list) döndürür
kelimeler = temiz_metin.split(" ")
print(f"Kelimelere Ayır (split): {kelimeler}") # Çıktı: ['pyThon', 'dErsleRi', 'bAşlaDı!']


# -----------------------------------------------------------------------------
# 5. String Sorgulama Metotları (True / False Döndürenler)
# -----------------------------------------------------------------------------
eposta = "ali.ozan@gmail.com"
sayisal_string = "12345"

print("\n--- 5. ADIM: STRING SORGULAMA ---")
# endswith() & startswith() -> Belirtilen karakterle bitiyor mu / başlıyor mu?
print(f"E-posta .com ile mi bitiyor?: {eposta.endswith('.com')}") # Çıktı: True

# isdigit() -> String ifadenin içi tamamen sayılardan mı oluşuyor?
print(f"İçerik tamamen sayı mı?: {sayisal_string.isdigit()}") # Çıktı: True

# len() -> String ifadenin toplam karakter uzunluğunu (boyutunu) verir
print(f"E-postanın Toplam Karakter Sayısı: {len(eposta)}")