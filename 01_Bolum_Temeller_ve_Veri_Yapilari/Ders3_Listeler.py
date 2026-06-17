# =============================================================================
# BÖLÜM 1 / DERS 3: LİSTE VERI TİPİ (LIST) VE EN ÇOK KULLANILAN METOTLAR
# =============================================================================
# Listeler, Python'da birden fazla veriyi tek bir çatı altında sıralı ve
# değiştirilebilir (mutable) şekilde saklayan yapılardır. [...] ile tanımlanırlar.

# -----------------------------------------------------------------------------
# 1. Liste Tanımlama ve Elemanlara Erişme (Indexing & Slicing)
# -----------------------------------------------------------------------------
programlama_dilleri = ["Python", "Dart", "JavaScript", "C++", "Java"]

print("--- 1. ADIM: İNDEKSLEME VE PARÇALAMA ---")
print(f"Listenin Tamamı: {programlama_dilleri}")
print(f"İlk Eleman [0]: {programlama_dilleri[0]}")      # Çıktı: Python
print(f"Son Eleman [-1]: {programlama_dilleri[-1]}")    # Çıktı: Java

# Slicing (Dilimleme): [başlangıç : bitiş : adım] (Bitiş dizini dahil edilmez)
print(f"İlk 3 Eleman [0:3]: {programlama_dilleri[0:3]}") # Çıktı: ['Python', 'Dart', 'JavaScript']


# -----------------------------------------------------------------------------
# 2. Liste Elemanlarını Değiştirme
# -----------------------------------------------------------------------------
donanimlar = ["Monitör", "İşlemci", "Ekran Kartı"]
donanimlar[0] = "Sıvı Soğutma"

print("\n--- 2. ADIM: ELEMAN GÜNCELLEME ---")
print(f"Güncellenmiş Liste: {donanimlar}")


# -----------------------------------------------------------------------------
# 3. Listeye Eleman Ekleme Metotları
# -----------------------------------------------------------------------------
rakamlar = [1, 2, 3]

print("\n--- 3. ADIM: ELEMAN EKLEME ---")

# append() -> Listenin EN SONUNA tek bir eleman ekler.
rakamlar.append(4)
print(f"append(4) Sonrası: {rakamlar}")

# insert() -> Belirtilen indeks numarasına elemanı yerleştirir.
rakamlar.insert(0, 99)
print(f"insert(0, 99) Sonrası: {rakamlar}") # [99, 1, 2, 3, 4]

# extend() -> Listenin sonuna başka bir listenin elemanlarını topluca ekler.
ek_sayilar = [5, 6, 7]
rakamlar.extend(ek_sayilar)
print(f"extend() Sonrası: {rakamlar}")


# -----------------------------------------------------------------------------
# 4. Listeden Eleman Silme Metotları
# -----------------------------------------------------------------------------
arabalar = ["Honda", "Yuki", "Toyota", "Fiat", "Hyundai"]

print("\n--- 4. ADIM: ELEMAN SİLME ---")

# remove() -> Belirtilen DEĞERİ listeden bulur ve siler.
arabalar.remove("Yuki")
print(f"remove('Yuki') Sonrası: {arabalar}")

# pop() -> Belirtilen İNDEKSTEKİ elemanı listeden kopartır ve sildiği elemanı döndürür.
silinen_araba = arabalar.pop(2)
print(f"pop(2) ile Silinen Eleman: {silinen_araba}")
print(f"Listenin Son Hali: {arabalar}")

# clear() -> Listenin içindeki tüm elemanları siler, geriye boş bir liste [] bırakır.
arabalar.clear()
print(f"clear() Sonrası Liste: {arabalar}")


# -----------------------------------------------------------------------------
# 5. Sıralama ve Diğer Faydalı Liste Metotları
# -----------------------------------------------------------------------------
karisik_sayilar = [45, 12, 89, 3, 27, 3]

print("\n--- 5. ADIM: SIRALAMA VE DİĞER METOTLAR ---")
print(f"Listenin Eleman Sayısı: {len(karisik_sayilar)}")
print(f"Listede Kaç Tane 3 Var?: {karisik_sayilar.count(3)}")

# sort() -> Listeyi küçükten büyüğe kalıcı olarak sıralar.
karisik_sayilar.sort()
print(f"Küçükten Büyüğe Sıralı (sort): {karisik_sayilar}")

# reverse() -> Listeyi kalıcı olarak tamamen tersine çevirir.
karisik_sayilar.reverse()
print(f"Ters Çevrilmiş Liste (reverse): {karisik_sayilar}")