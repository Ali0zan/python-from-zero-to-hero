# =============================================================================
# BÖLÜM 6 / DERS 29: SANAL ORTAM (.venv) VE BAĞIMLILIK YÖNETİMİ
# =============================================================================
# Sanal Ortam (Virtual Environment - .venv): Her proje için bilgisayarda birbirinden
# tamamen izole edilmiş, bağımsız Python çalışma alanları oluşturmaktır.
# Neden Önemli?: A projesi requests v1.0 kullanırken, B projesi requests v2.0 isteyebilir.
# Küresel (Global) bilgisayara yüklemek versiyonları çakıştırır ve projeleri patlatır!

print("--- 1. ADIM: SANAL ORTAMI ANLAMA VE KURULUM ADIMLARI ---")
# PyCharm projeyi açarken senin için zaten otomatik bir ".venv" klasörü oluşturdu.
# Terminalinde satırın başında (.venv) yazısını görüyorsan, sanal ortam aktiftir.

# Manuel oluşturmak ve aktif etmek için terminal komutları:
# Windows: python -m venv .venv  --> Klasör oluşturur
# Windows: .venv\Scripts\activate --> Sanal ortamı terminalde aktif eder


print("\n--- 2. ADIM: requirements.txt MANTIĞI ---")
# Projende kullandığın tüm dış kütüphaneleri ve onların tam versiyon numaralarını
# bir metin dosyasında saklama standardıdır. GitHub'a kod yüklerken devasa kütüphane klasörleri
# (.venv) asla yüklenmez! Sadece bu requirements.txt dosyası yüklenir.

# Projeyi klonlayan başka bir yazılımcı terminale tek satırda şunu yazarak tüm kütüphaneleri çeker:
# >> pip install -r requirements.txt

print(">> requirements.txt Dosyasını Otomatik Üretme Komutu:")
print("Terminali açıp şu komutu yazmalısın: pip freeze > requirements.txt")

print("\n>> requirements.txt Dosyasının Muhtemel İçeriği Şöyle Görünür:")
ornek_dosya_icerigi = """
requests==2.31.0
urllib3==2.0.7
certifi==2024.2.2
"""
print(ornek_dosya_icerigi.strip())