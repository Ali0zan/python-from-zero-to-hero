# =============================================================================
# BÖLÜM 1 / DERS 4: DEMET (TUPLE) VE KÜME (SET) VERİ TİPLERİ
# =============================================================================
# 1. Demet (Tuple): Elemanları DEĞİŞTİRİLEMEZ (immutable), sıralı veri yapısıdır. (...)
# 2. Küme (Set): Elemanları BENZERSİZDİR (tekrar etmez), sırasız veri yapısıdır. {...}

# =============================================================================
# --- KISIM A: DEMET (TUPLE) VERİ TİPİ ---
# =============================================================================
motor_bilgileri = ("Honda", "Dio", 110, "Jaso MB")

print("--- 1. ADIM: TUPLE TANIMLAMA VE ERİŞİM ---")
print(f"Demetin Tamamı: {motor_bilgileri}")
print(f"İlk Eleman [0]: {motor_bilgileri[0]}")

# ÖNEMLİ KRİTİK BİLGİ: Tek elemanlı bir tuple tanımlarken sonuna mutlaka VİRGÜL konmalıdır!
tek_elemanli_tuple = ("Python",)

# Tuple değiştirilemez olduğundan, değiştirmek için önce listeye çevrilir, sonra geri dönüştürülür.
motor_listesi = list(motor_bilgileri)
motor_listesi[2] = 125
motor_bilgileri = tuple(motor_listesi)
print(f"Hile ile Güncellenmiş Tuple: {motor_bilgileri}")


# =============================================================================
# --- KISIM B: KÜME (SET) VERİ TİPİ ---
# =============================================================================
programlar = {"VS Code", "PyCharm", "VS Code", "Android Studio"}
print("\n--- 2. ADIM: SET TANIMLAMA VE BENZERSİZLİK ---")
print(f"Küme Elemanları (Tekrar edenler silindi): {programlar}")

# Kullanım Alanı: Bir listenin içindeki tekrar eden verileri temizlemek
karisik_liste = [1, 2, 2, 3, 4, 4, 4, 5]
temiz_set = set(karisik_liste)
print(f"Listeden Set'e Dönüşümle Temizlenen Veri: {temiz_set}") # {1, 2, 3, 4, 5}

# Eleman Ekleme ve Silme
donanimlar = {"İşlemci", "Ekran Kartı"}
donanimlar.add("Sıvı Soğutma") # Ekleme
donanimlar.discard("Monitör") # Güvenli Silme (Yoksa bile hata vermez)

# Matematiksel Küme İşlemleri
kume_a = {1, 2, 3, 4, 5}
kume_b = {4, 5, 6, 7, 8}
print("\n--- 3. ADIM: MATEMATİKSEL KÜME İŞLEMLERİ ---")
print(f"Kesişim (Ortak Elemanlar): {kume_a.intersection(kume_b)}") # {4, 5}
print(f"Birleşim (Tüm Elemanlar): {kume_a.union(kume_b)}") # {1-8}
print(f"A kümesinin B'den farkı (A - B): {kume_a.difference(kume_b)}") # {1, 2, 3}