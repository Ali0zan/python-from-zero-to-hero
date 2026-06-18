# =============================================================================
# BÖLÜM 2 / DERS 10: MODERN MATCH-CASE YAPISI (PATTERN MATCHING)
# =============================================================================
# Python 3.10 ile gelen bu yapı, diğer dillerdeki 'switch-case' yapısının
# çok daha gelişmiş ve modern halidir. Çoklu if-elif bloklarını temizler.

print("--- 1. ADIM: MODERN MATCH-CASE KULLANIMI ---")

siparis_durumu = "yolda"

match siparis_durumu:
    case "hazirlaniyor":
        print("Restoran siparişinizi hazırlıyor.")
    case "yolda" | "kuryede": # | işareti "veya" anlamına gelir.
        print("Siparişiniz kuryemiz tarafından adresinize ulaştırılmak üzere yola çıktı.")
    case "teslim_edildi":
        print("Sipariş başarıyla teslim edildi. Afiyet olsun!")
    case _: # Alt çizgi (_) hiçbir şarta uymayan "Varsayılan / Else" durumunu temsil eder.
        print("Geçersiz veya bilinmeyen sipariş durumu kodu.")


print("\n--- 2. ADIM: IF KOŞULLU MATCH-CASE (GUARD) ---")

kurye_rating = 4.8
match kurye_rating:
    case rating if rating >= 4.5:
        print(f"Harika skor ({rating})! Bu ay prim almaya hak kazandınız.")
    case rating if 3.5 <= rating < 4.5:
        print(f"Normal skor ({rating}). Performansınız stabil.")
    case _:
        print("Düşük skor. Lütfen müşteri geri bildirimlerine dikkat edin.")