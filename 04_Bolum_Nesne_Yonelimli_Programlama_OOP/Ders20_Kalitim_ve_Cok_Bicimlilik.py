# =============================================================================
# BÖLÜM 4 / DERS 20: KALITIM (INHERITANCE) VE ÇOK BİÇİMLİLİK (POLYMORPHISM)
# =============================================================================
# Kalıtım (Inheritance): Bir sınıfın, başka bir sınıfın özelliklerini ve
# metotlarını miras alarak kod tekrarını önlemesidir.
# Çok Biçimlilik (Polymorphism): Alt sınıfların, miras aldıkları bir metodu
# kendi ihtiyaçlarına göre yeniden şekillendirebilmesidir (Method Overriding).

print("--- 1. ADIM: KALITIM (INHERITANCE) VE super() KULLANIMI ---")

# Ata / Üst Sınıf (Parent Class)
class Calisan:
    def __init__(self, ad, maas):
        self.ad = ad
        self.maas = maas

    def calis(self):
        print(f"{self.ad} şu an mesaide.")

# Alt Sınıf (Child Class) - Calisan sınıfından miras alıyor
class OfisCalisani(Calisan):
    def __init__(self, ad, maas, departman):
        # super() ile üst sınıfın __init__ metodunu çağırıp ad ve maas'ı ona işletiyoruz.
        super().__init__(ad, maas)
        self.departman = departman # Kendine has ek özellik

# Alt Sınıf (Child Class) - Calisan sınıfından miras alıyor
class SahaKuryesi(Calisan):
    def __init__(self, ad, maas, motor_plaka):
        super().__init__(ad, maas)
        self.motor_plaka = motor_plaka

    # 2. ADIM: ÇOK BİÇİMLİLİK (POLYMORPHISM - METHOD OVERRIDING)
    # Üst sınıftan gelen 'calis' metodunu ezerek saha kuryesine özel hale getiriyoruz.
    def calis(self):
        print(f"Kurye {self.ad}, {self.motor_plaka} plakalı araçla teslimata çıktı!")

# Nesneleri test edelim
ofis_elemani = OfisCalisani("Zeynep", 35000, "Muhasebe")
kurye_elemani = SahaKuryesi("Ali Ozan", 45000, "34 GEDIK 123")

ofis_elemani.calis()   # Üst sınıftan gelen orijinal metot çalışır.
kurye_elemani.calis()  # Ezdiğimiz (Overriding) çok biçimli metot çalışır.