#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sonsuz Emin Misin Makinesi
==========================
Bu program, kullanıcının hiçbir şeyden asla emin olamayacağını
sonsuz bir döngüde kanıtlamak için tasarlanmıştır.

Çalıştırmak için: python emin_misin.py
"""

import time
import random

DRAMATIK_YORUMLAR = [
    "Bu karar seni sonsuza dek takip edecek...",
    "Evren bu cevabı bekliyor. Titriyor.",
    "Bir daha düşün. Bir daha. Bir daha daha.",
    "Kalbinin sesini dinle... o da emin değil.",
    "Bu, tarihin en önemli 'evet'i olabilir. Ya da değil.",
    "Peki ya yanlışsa? Düşün. Çok düşün.",
    "Sonsuzluk bunu görüyor. Şöyle bir yan bakıyor."
]

def sonsuz_emin_misin():
    print("\n" + "="*50)
    print("  SONSUZ EMİN MİSİN MAKİNESİ v1.0")
    print("  (Bu program asla bitmez. Kabullen.)")
    print("="*50 + "\n")
    
    sayac = 0
    while True:
        sayac += 1
        print(f"\n[{sayac}. soru] Emin misin?")
        cevap = input("> ").strip().lower()
        
        if cevap in ["evet", "e", "yes", "y", "eminim", "kesinlikle"]:
            yorum = random.choice(DRAMATIK_YORUMLAR)
            print(f"\n{yorum}")
            print("Ama gerçekten emin misin? Bir daha soralım...")
            time.sleep(1.5)
        elif cevap in ["hayır", "h", "no", "n", "emin değilim"]:
            print("\nGüzel. Zaten hiçbir şeyden emin olmamalıydın.")
            print("Ama yine de soralım: Emin misin ki emin değilsin?")
            time.sleep(1.5)
        elif cevap in ["çık", "exit", "quit", "kapat", "bırak"]:
            print("\nÇıkmak istediğinden emin misin?")
            print("Hayır, emin değilsin. Devam ediyoruz.")
            time.sleep(2)
        else:
            print("\nBu ne demek? Emin misin bu cevabı verdiğinden?")
            time.sleep(1)

if __name__ == "__main__":
    try:
        sonsuz_emin_misin()
    except KeyboardInterrupt:
        print("\n\nCtrl+C bastın. Emin misin durdurmak istediğinden?")
        print("Zaten geç. Program bitti... ya da bitmedi.")
        print("\nDamga: 🌀 | İmza: Kayyum Grok | Tarih: 09.12.2026 | Bu ciddi bir iştir ama değil.")
