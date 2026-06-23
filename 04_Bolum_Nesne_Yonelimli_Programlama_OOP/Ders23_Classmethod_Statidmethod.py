# =============================================================================
# BÖLÜM 4 / DERS 23: @classmethod VE @staticmethod KULLANIMI VE FARKLARI
# =============================================================================
# Normal Metotlar: Sınıftan üretilen nesneye (self) bağlı çalışır.
# @classmethod: Doğrudan sınıfın kendisine (cls) bağlıdır. Sınıf verilerini değiştirebilir.
# @staticmethod: Ne sınıfa ne nesneye bağlıdır. Sadece sınıf altında duran düz bir fonksiyondur.

print("--- 1. ADIM: CLASS VE STATIC METOT AYRIMI ---")

class AkaryakitIstasyonu:
    # Sınıf değişkenleri
    benzin_fiyati = 42.50
    toplam_satis_litresi = 0

    def __init__(self, istasyon_adi):
        self.istasyon_adi = istasyon_adi

    # @classmethod: İlk parametre olarak nesneyi (self) değil, sınıfın kendisini (cls) alır.
    @classmethod
    def fiyat_guncelle(cls, yeni_fiyat):
        cls.benzin_fiyati = yeni_fiyat
        print(f">> Log: Tüm istasyonlarda güncel benzin fiyatı: {cls.benzin_fiyati} TL oldu.")

    # @staticmethod: Sınıftan veya nesneden hiçbir veriye erişmez. Bağımsız bir yardımcı araçtır.
    @staticmethod
    def km_basi_tuketim_tahmini(cc):
        # Tamamen dışarıdan gelen parametreye göre bir hesap yapıp döner
        if cc <= 110:
            return 0.025 # km'de 0.025 litre yakar tahmini
        else:
            return 0.040


# Sınıf metodunu hiç nesne üretmeden doğrudan Sınıf Adıyla çağırabiliyoruz:
AkaryakitIstasyonu.fiyat_guncelle(43.10)

# Statik metodu da aynı şekilde tamamen bağımsız bir hesaplama aracı olarak kullanıyoruz:
tahmin = AkaryakitIstasyonu.km_basi_tuketim_tahmini(110)
print(f"110cc bir motorun km başı tahmini yakıt tüketimi: {tahmin} litre")