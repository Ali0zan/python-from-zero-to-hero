# =============================================================================
# BÖLÜM 2 / DERS 7: KARŞILAŞTIRMA VE MANTIKSAL OPERATÖRLER (IF - ELIF - ELSE)
# =============================================================================
# Koşullu durumlar, programımızın belirli şartlara göre farklı yollardan
# gitmesini sağlar. Python'da girintileme (indentation - 4 boşluk) hayati önem taşır.

# 1. Karşılaştırma Operatörleri: == (Eşit mi), != (Eşit değil mi), >, <, >=, <=
# 2. Mantıksal Operatörler: and (ve), or (veya), not (değil)

print("--- 1. ADIM: IF - ELIF - ELSE YAPISI ---")

# Basit bir ehliyet ve motor kontrol simülasyonu
yas = 22
ehliyet_var_mi = True
motor_tipi = "Vitesli"

if yas >= 18 and ehliyet_var_mi == True:
    print("Tebrikler, motor sürmek için yasal yaş ve belge şartınız uyuyor.")

    # İç içe (Nested) If yapısı
    if motor_tipi == "Vitesli":
        print("Manuel vitesli motor kullanabilirsiniz.")
    else:
        print("Otomatik vitesli (scooter) motor kullanabilirsiniz.")

elif yas >= 16 and ehliyet_var_mi == True:
    print("A1 sınıfı ehliyet ile sadece düşük cc motorlar kullanabilirsiniz.")
else:
    print("Maalesef motor sürmek için yasal şartları karşılamıyorsunuz.")

print("\n--- 2. ADIM: 'not' OPERATÖRÜ VE 'in' KONTROLÜ ---")

# not: Koşulun mantıksal sonucunu tersine çevirir.
aktif_kurye_mi = False
if not aktif_kurye_mi:
    print("Kurye şu an mola modunda, yeni sipariş atanamaz.")

# in: Bir elemanın koleksiyon içinde olup olmadığını kontrol eder.
yasakli_bolgeler = ["Kadıköy Meydan", "Beşiktaş Sahil"]
mevcut_konum = "Kadıköy Meydan"

if mevcut_konum in yasakli_bolgeler:
    print(f"UYARI: {mevcut_konum} motor girişine kapalıdır! Ceza yiyebilirsiniz.")