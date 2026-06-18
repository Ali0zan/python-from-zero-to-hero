# =============================================================================
# BÖLÜM 3 / DERS 13: ESNEK PARAMETRELER (*args VE **kwargs KULLANIMI)
# =============================================================================
# Bir fonksiyona kaç tane parametre geleceğini önceden bilmiyorsak esnek yapılar kullanırız:
# *args: Gelecek tüm ekstra değerleri bir TUPLE (demet) olarak yakalar.
# **kwargs: Gelecek tüm ekstra isimlendirilmiş değerleri bir DICTIONARY (sözlük) olarak yakalar.

print("--- 1. ADIM: *args KULLANIMI (SINIRSIZ DEĞER) ---")


def toplam_mesafe_hesapla(baslangic_km, *gidilen_mesafeler):
    # baslangic_km ilk değeri alır, kalan tüm sayılar 'gidilen_mesafeler' tuple'ına girer.
    print(f"Yakalanan Esnek Mesafeler: {gidilen_mesafeler}")
    toplam = baslangic_km + sum(gidilen_mesafeler)
    return toplam


print(f"Toplam Kilometre: {toplam_mesafe_hesapla(12000, 15, 42, 8, 23)}")

print("\n--- 2. ADIM: **kwargs KULLANIMI (SINIRSIZ KEY-VALUE) ---")


def motor_ozellikleri_kaydet(marka, model, **ek_ozellikler):
    # marka ve model zorunludur, kalan tüm anahtar-değer çiftleri 'ek_ozellikler' sözlüğüne girer.
    print(f"Motor Ana Bilgisi: {marka} {model}")
    print(f"Sistemde Yakalanan Ekstra Özellikler: {ek_ozellikler}")

    if "lastik_psi" in ek_ozellikler:
        print(f"Öneri: Lastik basıncını {ek_ozellikler['lastik_psi']} seviyesinde tutun.")


# Fonksiyonu çağırırken key=value şeklinde gönderiyoruz.
motor_ozellikleri_kaydet("Honda", "Dio", lastik_psi=32, yag_tipi="Jaso MB", cc=110)