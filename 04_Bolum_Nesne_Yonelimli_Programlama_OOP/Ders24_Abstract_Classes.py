# =============================================================================
# BÖLÜM 4 / DERS 24: SOYUT SINIFLAR (ABSTRACT CLASSES) VE abc MODÜLÜ
# =============================================================================
# Soyut Sınıf (Abstract Class): Kendisinden nesne üretilemeyen, sadece alt sınıflara
# bir rehber, zorunlu bir şablon olan sınıflardır.
# Alt sınıfların belirli metotları kesinlikle uygulamak (ezmek) zorunda olduğunu garantiler.

# Python'da soyut sınıf yapabilmek için yerleşik 'abc' (Abstract Base Classes) modülü kullanılır.
from abc import ABC, abstractmethod

print("--- 1. ADIM: SOYUT ŞABLON VE ZORUNLU METOTLAR ---")

# Soyut Sınıf (Miras alan sınıflar için bir kural kitabıdır)
class Arac(ABC):
    def __init__(self, marka, model):
        self.marka = marka
        self.model = model

    # Soyut Metot: Gövdesi boştur. Miras alan HER SINIF bu metodu yazmak ZORUNDADIR!
    @abstractmethod
    def calis(self):
        pass

    @abstractmethod
    def lastik_psi_kontrol(self):
        pass


# Alt Sınıf - Arac şablonuna uymak zorunda
class Scooter(Arac):
    # Eğer 'calis' veya 'lastik_psi_kontrol' metotlarından birini eksik yazarsak Python nesne ürettirmez!
    def calis(self):
        print(f"{self.marka} {self.model} scooter sessizce marş bastı.")

    def lastik_psi_kontrol(self):
        print("Scooter lastik basıncı kontrol edildi. Öneri: Ön 29, Arka 31 PSI.")


# Nesne oluşturup test edelim
# motor = Arac("Genel", "Araç") --> HATA! Soyut sınıftan doğrudan nesne üretilemez.

benim_motorum = Scooter("Honda", "Dio")
benim_motorum.calis()
benim_motorum.lastik_psi_kontrol()