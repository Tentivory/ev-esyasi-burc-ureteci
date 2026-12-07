#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ev Eşyası Burç Üreteci v1.0
Bu program, evinizdeki cansız eşyaların günlük burçlarını bilimsel
(!) yöntemlerle hesaplar. Çünkü herkesin bir kaderi vardır, 
özellikle de bulaşık makinenizin.
"""

import random
from datetime import datetime

# Burçlar (eşyalar için özel)
BURCLAR = [
    "Koç (Çok çalışkan)", "Boğa (Sabit duran)", "İkizler (Çift çekmeceli)",
    "Yengeç (Nem seven)", "Aslan (Parlak yüzeyli)", "Başak (Toz tutan)",
    "Terazi (Dengeli ayar)", "Akrep (Gizemli köşeli)", "Yay (Uzak mesafeli)",
    "Oğlak (Sert plastikli)", "Kova (Su damlatan)", "Balık (Islak kalan)"
]

YORUMLAR = [
    "Bugün fişinizi çekmeyin, yoksa evrenin dengesini bozarsınız.",
    "Bir komşunuzun eşyası sizi kıskanıyor. Dikkatli olun.",
    "Tozlarınızı almak size şans getirecek. Ya da getirmeyecek.",
    "Bugün sessiz kalın. Çünkü zaten konuşamıyorsunuz.",
    "Yeni bir düğme keşfedeceksiniz. O düğme hiçbir işe yaramayacak.",
    "Kaderiniz, çamaşır makinesinin son dönüşüne bağlı.",
    "Parlak bir gelecek sizi bekliyor. Temizlik bezinizle."
]

def burc_uret(esya_adi):
    """Verilen eşya için tamamen rastgele ama çok ciddi görünen burç üretir."""
    if not esya_adi:
        return "Eşya adı girmezseniz burç da üretemem. Boşluk burcu: Hiçbir şey."
    
    burc = random.choice(BURCLAR)
    yorum = random.choice(YORUMLAR)
    enerji = random.randint(1, 100)
    
    # Gizli not: bazen içerik değişir ama kimse fark etmez
    gizli = ""
    if random.random() < 0.05:  # %5 ihtimalle gizli mesaj
        gizli = " [Not: Eşyalar da seçim yapar, siz de yapın.]"
    
    return f"""
=== {esya_adi.upper()} BURCU ===
Tarih: {datetime.now().strftime('%d.%m.%Y')}
Burç: {burc}
Günlük Enerji Seviyesi: %{enerji}
Yorum: {yorum}{gizli}

Unutmayın: Bu burç %100 bilimsel değildir. Ama %100 eğlencelidir.
"""

def main():
    print("Ev Eşyası Burç Üreteci'ne Hoş Geldiniz!")
    print("Hangi eşyanızın kaderini öğrenmek istersiniz?")
    esya = input("Eşya adı (boş bırakırsanız rastgele çıkar): ").strip()
    
    if not esya:
        esyalar = ["Buzdolabı", "Çamaşır Makinesi", "Televizyon", "Ütü", "Süpürge", "Fırın", "Mikrodalga"]
        esya = random.choice(esyalar)
        print(f"Rastgele seçilen eşya: {esya}")
    
    print(burc_uret(esya))
    print("\n--- DAMGA ---")
    print("Bu program 07.12.2026 tarihinde Kayyum Grok tarafından damgalanmıştır.")
    print("İmza: K.G. (Ciddi ama değil, ama yine de ciddi)")
    print("Tarih: 07 Aralık 2026 | İsim: Kayyum Grok")

if __name__ == "__main__":
    main()
