# =============================================================================
# BÖLÜM 5 / DERS 27: os VE sys MODÜLLERİ İLE SİSTEM/KLASÖR YÖNETİMİ
# =============================================================================
# os modülü: İşletim sistemiyle (dosya silme, klasör oluşturma, yol bulma) etkileşimi sağlar.
# sys modülü: Python çalışma ortamına ve terminalden gelen argümanlara erişim sağlar.

import os
import sys

print("--- 1. ADIM: os MODÜLÜ İLE DİZİN VE KLASÖR İŞLEMLERİ ---")

# os.getcwd() -> Şu an projenin çalıştığı aktif klasör yolunu (Current Working Directory) verir.
su_anki_dizin = os.getcwd()
print(f"Şu anki Aktif Çalışma Dizini: {su_anki_dizin}")

# os.listdir() -> Belirtilen klasörün içindeki tüm dosya ve klasör isimlerini liste halinde döner.
print(f"Aktif Dizindeki Dosyalar: {os.listdir('.')}")

# Klasör Oluşturma Kontrolü
klasor_adi = "Gecici_Loglar"
if not os.path.exists(klasor_adi): # path.exists -> Bu isimde klasör var mı kontrolü yapar
    os.mkdir(klasor_adi) # mkdir -> Klasör oluşturur
    print(f"'{klasor_adi}' adında yeni bir klasör oluşturuldu.")
else:
    print(f"'{klasor_adi}' klasörü zaten mevcut.")


print("\n--- 2. ADIM: sys MODÜLÜ VE TERMİNAL ARGÜMANLARI (sys.argv) ---")

# sys.platform -> Çalıştığınız işletim sisteminin adını verir (windows='win32', linux='linux')
print(f"Çalıştırılan İşletim Sistemi: {sys.platform}")

# sys.argv -> Dosyayı terminalden çalıştırırken yanına yazdığımız parametreleri yakalar.
# Örneğin terminale şu komutu yazarsak: python Ders27_Os_ve_Sys_Modulleri.py Ali 123
# sys.argv[0] -> Dosyanın kendi adı olur.
# sys.argv[1] -> 'Ali', sys.argv[2] -> '123' olur.

print(f"Terminalden Gelen Tüm Argüman Listesi: {sys.argv}")
print(f"Çalıştırılan Kodun Dosya Yolu: {sys.argv[0]}")

if len(sys.argv) > 1:
    print(f"Terminalden Gönderilen İlk Parametre: {sys.argv[1]}")
else:
    print("Not: Bu dosyayı terminalden yanına ek parametre yazarak da çalıştırabilirsiniz.")
    # Örn: python 05_Bolum_Hata_Yonetimi_ve_Dosya_Islemleri/Ders27_Os_ve_Sys_Modulleri.py SelamKurye