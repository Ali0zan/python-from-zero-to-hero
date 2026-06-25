# =============================================================================
# BÖLÜM 6 / DERS 28: MODÜLLER, PAKETLER VE pip İLE KÜTÜPHANE YÖNETİMİ
# =============================================================================
# Modül: Başka Python dosyalarında tekrar kullanmak istediğimiz kodların,
# fonksiyonların veya sınıfların bulunduğu düz bir .py dosyasıdır.
# Paket: İçerisinde birden fazla modül (dosya) barındıran klasörlerdir.
# pip: Python'ın resmi paket yönetim sistemidir; dışarıdan kütüphane indirmemizi sağlar.

# 1. Yerleşik (Gömülü) Modülleri İçe Aktarma Yöntemleri
print("--- 1. ADIM: IMPORT (İÇE AKTARMA) VARYASYONLARI ---")

# Yöntem A: Modülü tamamen içeri alma
import math
print(f"math.sqrt ile Karekök Hesabı (16): {math.sqrt(16)}")

# Yöntem B: Modüle takma isim (alias) vererek içeri alma
import datetime as dt
print(f"Mevcut Yıl (Takma isimle): {dt.datetime.now().year}")

# Yöntem C: Modülün içinden SADECE belirli bir fonksiyonu/sınıfı çekme (Önerilen)
from random import randint
print(f"Sadece randint fonksiyonunu çağırarak rastgele sayı: {randint(1, 10)}")


print("\n--- 2. ADIM: Dışarıdan Paket Yükleme (pip) ---")
# Terminale yazılan "pip install requests" komutu, internetteki PyPI (Python Package Index)
# havuzundan 'requests' adlı popüler web API kütüphanesini bilgisayarımıza indirir.

try:
    import requests
    print("Log: 'requests' kütüphanesi sistemde yüklü! Web istekleri atılabilir.")
    # Örnek ufak bir test isteği (Github API'sine bağlanıyoruz):
    yanit = requests.get("https://api.github.com")
    print(f"GitHub API Durum Kodu: {yanit.status_code}") # 200 dönerse başarılı demektir.
except ImportError:
    print("HATA: 'requests' kütüphanesi bulunamadı! Lütfen terminale şu komutu yazın:")
    print(">> pip install requests")