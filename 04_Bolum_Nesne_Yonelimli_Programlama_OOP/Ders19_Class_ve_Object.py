# =============================================================================
# BÖLÜM 4 / DERS 19: SINIF (CLASS), NESNE (OBJECT) VE __init__ KAVRAMI
# =============================================================================
# Sınıf (Class): Bir nesnenin özelliklerini ve davranışlarını tanımlayan taslaktır.
# Nesne (Object): Bu taslaktan üretilmiş canlı, somut örnektir.
# __init__(): Yapıcı (Constructor) metottur. Nesne üretildiği an otomatik çalışır.

print("--- 1. ADIM: TEMEL SINIF TANIMLAMA VE NESNE ÜRETME ---")

class Kurye:
    # Sınıf Özelliği (Class Attribute) - Üretilen tüm kuryeler için ortaktır.
    sirket_adi = "Hero Kurye Lojistik"

    # Yapıcı Metot - Her nesneye özel verileri atar.
    # 'self' anahtar kelimesi, o an üretilen nesnenin kendisini temsil eder.
    def __init__(self, ad, motor_modeli, rating):
        self.ad = ad                       # Nesne Özelliği (Instance Attribute)
        self.motor_modeli = motor_modeli   # Nesne Özelliği
        self.rating = rating               # Nesne Özelliği

    # Sınıf İçi Metot (Nesne Davranışı)
    def bilgi_yazdir(self):
        print(f"Kurye: {self.ad} | Araç: {self.motor_modeli} | Puan: {self.rating}")
        print(f"Bağlı Olduğu Şirket: {self.sirket_adi}\n")

# Sınıftan nesneler (somut örnekler) üretiyoruz
kurye1 = Kurye("Ali Ozan", "Honda Dio", 4.9)
kurye2 = Kurye("Ahmet Yılmaz", "Casper Yuki", 4.5)

# Nesnelerin özelliklerine ve metotlarına erişiyoruz
kurye1.bilgi_yazdir()
kurye2.bilgi_yazdir()