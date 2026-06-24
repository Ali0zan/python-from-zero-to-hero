# =============================================================================
# BÖLÜM 5 / DERS 26: MODERN DOSYA İŞLEMLERİ (with open MANTIĞI)
# =============================================================================
# Python'da dosya açarken en güvenli ve modern yöntem "with open()" yapısıdır.
# Bu yapı, işlem bittiğinde close() metodunu çağırmaya gerek kalmadan dosyayı otomatik kapatır.
# Modlar: 'w' (write - sıfırdan yazar), 'a' (append - sonuna ekler), 'r' (read - okur)

print("--- 1. ADIM: DOSYAYA VERİ YAZMA VE EKLEME ('w' ve 'a' Modları) ---")

# 'w' modu: Dosya yoksa oluşturur, varsa içini tamamen silip sıfırdan yazar.
with open("kurye_raporu.txt", "w", encoding="utf-8") as dosya:
    dosya.write("=== GÜNLÜK MOTOR VE KURYE RAPORU ===\n")
    dosya.write("Kurye Adı: Ali Ozan\n")

# 'a' modu: Dosyanın orijinal içeriğine hiç dokunmaz, yeni verileri EN SONA ekler.
with open("kurye_raporu.txt", "a", encoding="utf-8") as dosya:
    dosya.write("Aktif Araç: Honda Dio\n")
    dosya.write("Rapor Durumu: Başarılı\n")
print("kurye_raporu.txt dosyası başarıyla oluşturuldu ve veriler yazıldı.")

print("\n--- 2. ADIM: DOSYADAN VERİ OKUMA ('r' Modu) ---")

# 'r' modu: Mevcut bir dosyayı okumak için açar. Dosya yoksa hata verir.
try:
    with open("kurye_raporu.txt", "r", encoding="utf-8") as dosya:
        # Yöntem A: read() -> Tüm dosyayı tek bir string halinde okur.
        icerik = dosya.read()
        print(">> Dosya İçeriği (read Yöntemi):")
        print(icerik)

    print("-" * 35)

    with open("kurye_raporu.txt", "r", encoding="utf-8") as dosya:
        # Yöntem B: readlines() -> Dosyanın her bir satırını listenin bir elemanı yapar.
        satirlar = dosya.readlines()
        print(">> Dosya İçeriği (readlines Yöntemi - Liste Hali):")
        print(satirlar)

        print("\n>> Döngü ile Satır Satır Dönerek Okuma:")
        for satir in satirlar:
            # strip() kullanarak satır sonlarındaki görünmez \n boşluklarını temizliyoruz.
            print(f"Satır Verisi: {satir.strip()}")

except FileNotFoundError:
    print("HATA: Okunmak istenen dosya dizinde bulunamadı!")