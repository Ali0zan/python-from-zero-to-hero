# =============================================================================
# BÖLÜM 3 / DERS 15: İÇ İÇE FONKSİYONLAR VE CLOSURES (KAPSAM KORUMA)
# =============================================================================
# Python'da fonksiyonlar "First-Class Citizens" (Birinci Sınıf Vatandaş) olarak kabul edilir.
# Yani bir fonksiyon başka bir fonksiyona parametre gidebilir veya içinden fonksiyon dönebilir.

print("--- 1. ADIM: İÇ İÇE FONKSİYONLAR VE KAPSAM (LEGB RATIO) ---")


def dis_fonksiyon(isim):
    mesaj = "Hoş geldin"  # Dış fonksiyonun yerel değişkeni

    def ic_fonksiyon():
        # İç fonksiyon, dış fonksiyonun değişkenlerine erişebilir (Closure başlangıcı)
        print(f"{mesaj} {isim}, sisteme giriş yapıldı.")

    ic_fonksiyon()  # Dış fonksiyon çağrılınca içindekini tetikliyor.


dis_fonksiyon("Ali Ozan")

print("\n--- 2. ADIM: CLOSURES (KAPALILIK / DURUM KORUMA) ---")


# Eğer dış fonksiyon çalışmasını bitirip hafızadan silindikten sonra bile
# iç fonksiyon dıştaki değişkenleri hatırlamaya devam ediyorsa buna Closure denir.

def siparis_takip_merkezi(kurye_adi):
    toplam_teslimat = 0  # Bu değişken closure sayesinde hafızada canlı kalacak.

    def paket_teslim_et():
        nonlocal toplam_teslimat  # Dıştaki yerel değişkene müdahale etmek için 'nonlocal' deriz.
        toplam_teslimat += 1
        print(f"{kurye_adi} 1 paket daha teslim etti. Bugün Toplam: {toplam_teslimat}")

    return paket_teslim_et  # İç fonksiyonu ÇALIŞTIRMADAN, obje olarak fırlatıyoruz!


# Kuryeler için özel hafıza alanları oluşturduk:
ali_gorev = siparis_takip_merkezi("Ali")
ozan_gorev = siparis_takip_merkezi("Ozan")

# Çağırdıkça kendi içlerindeki 'toplam_teslimat'ı bağımsızca arttırırlar:
ali_gorev()  # Toplam: 1
ali_gorev()  # Toplam: 2
ozan_gorev()  # Toplam: 1 (Ozan'ın hafızası ayrı)
ali_gorev()  # Toplam: 3 (Ali kaldığı yerden devam ediyor)