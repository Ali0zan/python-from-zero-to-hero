# =============================================================================
# BÖLÜM 4 / DERS 22: KAPSÜLLEME (ENCAPSULATION) VE PROPERTY DECORATORS
# =============================================================================
# Kapsülleme (Encapsulation): Sınıf içerisindeki bazı hassas verilere dışarıdan
# doğrudan erişilmesini veya hatalı değiştirilmesini engellemek için gizlenmesidir.
# Python'da bir değişkenin başına iki alt çizgi (__) konursa o veri GİZLİ (Private) olur.

print("--- 1. ADIM: PRIVATE DEĞİŞKEN VE @property KULLANIMI ---")

class MotorBankaHesabi:
    def __init__(self, kurye_adi, baslangic_bahsis):
        self.kurye_adi = kurye_adi
        self.__bakiye = baslangic_bahsis # Gizli (Private) Değişken. Dışarıdan doğrudan okunamaz/yazılamaz.

    # Getter: Gizli veriyi kontrollü bir şekilde dışarıya okutmak için kullanılır.
    @property
    def bakiye(self):
        # Burada gerekirse loglama veya yetki kontrolü yapılabilir
        return f"{self.__bakiye} TL"

    # Setter: Gizli veriyi dışarıdan güncellerken süzgeçten (validasyon) geçirmemizi sağlar.
    @bakiye.setter
    def bakiye(self, yeni_tutar):
        if yeni_tutar >= 0:
            self.__bakiye = yeni_tutar
            print(f"Bakiye başarıyla güncellendi: {self.__bakiye} TL")
        else:
            print("HATA: Bakiye eksiye düşemez! Hatalı giriş engellendi.")


hesap = MotorBankaHesabi("Ali Ozan", 500)

# print(hesap.__bakiye) --> HATA VERİR! Doğrudan erişilemez.

# @property sayesinde fonksiyonu bir değişken gibi parantezsiz okuyoruz:
print(f"Mevcut Bahşiş Bakiyesi: {hesap.bakiye}")

# @bakiye.setter sayesinde veriyi güvenle filtreleyerek güncelliyoruz:
hesap.bakiye = 750   # Başarılı güncelleme
hesap.bakiye = -100  # Filtreye takılır ve reddedilir, eski bakiye korunur.