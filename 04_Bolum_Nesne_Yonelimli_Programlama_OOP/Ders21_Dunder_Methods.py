# =============================================================================
# BÖLÜM 4 / DERS 21: DUNDER (MAGIC) METOTLAR
# =============================================================================
# Dunder (Double Underscore) veya Magic metotlar, başlarında ve sonlarında çift alt
# çizgi bulunan, Python'ın yerleşik davranışlarını sınıflarımızda özelleştiren özel metotlardır.
# Örn: print(nesne) dediğimizde ne basılacağını, len(nesne) deyince ne döneceğini belirlerler.

print("--- 1. ADIM: ÖZEL METOTLARIN (__str__, __len__, __add__) EZİLMESİ ---")

class SiparisSepeti:
    def __init__(self, kurye_adi):
        self.kurye_adi = kurye_adi
        self.paketler = []

    def paket_ekle(self, dukkan_adi, fiyat):
        self.paketler.append({"dukkan": dukkan_adi, "fiyat": fiyat})

    # __str__: Nesne print() ile basılmak istendiğinde okunabilir bir metin döndürür.
    def __str__(self):
        return f"{self.kurye_adi} adlı kuryenin sepetinde {len(self.paketler)} adet paket var."

    # __len__: nesne len() fonksiyonuna sokulduğunda dönecek cevabı belirler.
    def __len__(self):
        return len(self.paketler)

    # __add__: İki nesne '+' işareti ile toplanmak istendiğinde ne yapılacağını tanımlar.
    def __add__(self, diger_sepet):
        return sum(p["fiyat"] for p in self.paketler) + sum(p["fiyat"] for p in diger_sepet.paketler)


# Nesneleri oluşturalım ve dolduralım
sepet1 = SiparisSepeti("Ali Ozan")
sepet1.paket_ekle("Gedik Burger", 250)
sepet1.paket_ekle("Usta Döner", 180)

sepet2 = SiparisSepeti("Mehmet")
sepet2.paket_ekle("Kahve Dünyası", 90)

# Dunder metotların canlanması:
print(sepet1)         # Arka planda sepet1.__str__() tetiklenir.
print(f"Sepetteki Paket Sayısı: {len(sepet1)}") # Arka planda sepet1.__len__() tetiklenir.

# İki sepet nesnesini matematiksel olarak topluyoruz!
toplam_ciro = sepet1 + sepet2 # Arka planda sepet1.__add__(sepet2) tetiklenir.
print(f"İki Sepetin Toplam Fiyat Değeri: {toplam_ciro} TL")