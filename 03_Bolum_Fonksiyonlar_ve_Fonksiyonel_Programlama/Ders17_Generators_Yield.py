# =============================================================================
# BÖLÜM 3 / DERS 17: GENERATORS VE yield ANAHTAR KELİMESİ
# =============================================================================
# Normal fonksiyonlar return gördüğünde tamamen kapanır ve tüm veriyi bir anda belleğe yükler.
# Generator'lar ise "yield" kullanarak veriyi belleğe yüklemeden, İHTİYAÇ DUYDUKÇA
# anlık olarak üretip sırayla fırlatır. Milyonlarca veriyle çalışırken RAM patlamasını önler.

import sys

print("--- 1. ADIM: GENERATOR TANIMLAMA VE yield MANTIĞI ---")

def sonsuz_paket_id_uret():
    sayac = 1000
    while True:
        yield f"PK-{sayac}" # return gibi fonksiyonu bitirmez, o anki değeri fırlatıp duraklar!
        sayac += 1

# Üretici objeyi oluşturduk (Hafızada yer kaplamaz)
id_ureticisi = sonsuz_paket_id_uret()

# next() fonksiyonu ile sıradaki yield değerini çağırıyoruz
print(next(id_ureticisi)) # PK-1000
print(next(id_ureticisi)) # PK-1001
print(next(id_ureticisi)) # PK-1002


print("\n--- 2. ADIM: BELLEK (RAM) PERFORMANS KARŞILAŞTIRMASI ---")

# 1. Normal Liste Yöntemi (1 milyon sayıyı RAM'e küt diye yükler):
normal_liste = [i for i in range(1, 1_000_000)]

# 2. Generator Expression Yöntemi (Köşeli yerine normal parantez (...) kullanılır):
generator_objesi = (i for i in range(1, 1_000_000))

print(f"Normal Listenin RAM'de Kapladığı Alan: {sys.getsizeof(normal_liste)} byte")
print(f"Generator'ın RAM'de Kapladığı Alan: {sys.getsizeof(generator_objesi)} byte")
# Farka bak! Generator sadece üretim formülünü tuttuğu için RAM'de neredeyse hiç yer kaplamaz.