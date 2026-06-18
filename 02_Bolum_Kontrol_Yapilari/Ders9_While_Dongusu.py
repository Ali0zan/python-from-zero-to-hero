# =============================================================================
# BÖLÜM 2 / DERS 9: DÖNGÜLER - 2: WHILE DÖNGÜSÜ, BREAK VE CONTINUE İFADELERİ
# =============================================================================
# While döngüsü, verilen bir koşul "True" (doğru) olduğu sürece çalışmaya devam eder.
# Koşulun bir yerde False olması sağlanmazsa sonsuz döngüye girer!

print("--- 1. ADIM: TEMEL WHILE DÖNGÜSÜ ---")
sayac = 1
while sayac <= 3:
    print(f"Döngü tur sayısı: {sayac}")
    sayac += 1  # Sayaç güncellenmezse sonsuz döngü olur!

print("\n--- 2. ADIM: BREAK İFADESİ (DÖNGÜYÜ ANINDA KIRAR) ---")
# Belirli bir şarta ulaşıldığında döngüyü tamamen sonlandırmak için kullanılır.

sarj = 100
while sarj > 0:
    print(f"Telefon şarjı: %{sarj} - Sipariş takibi yapılıyor...")
    sarj -= 20

    if sarj == 40:
        print("Kritik UYARI: Şarj %40'a düştü! Güvenlik için uygulama kapatılıyor.")
        break  # Döngüden anında çıkış yapar.

print("\n--- 3. ADIM: CONTINUE İFADESİ (O TURU PAS GEÇER) ---")
# Döngüyü kırmaz, sadece o anki turda altında kalan kodları çalıştırmayıp
# döngünün bir sonraki turunun en başına atlar.

print(">> 1'den 5'e kadar (3 hariç) sayılar:")
sayi = 0
while sayi < 5:
    sayi += 1
    if sayi == 3:
        continue  # 3 olduğunda aşağıdaki print'i çalıştırmaz, doğrudan üste döner.
    print(f"Mevcut Sayı: {sayi}")