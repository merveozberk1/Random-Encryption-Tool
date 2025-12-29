import random
import string
import json
import os

# Sabit dosya adı
ANAHTAR_DOSYASI = "anahtar.json"

def anahtar_olustur_ve_kaydet():
    # Karakter havuzunu oluştur
    chars = " " + string.punctuation + string.digits + string.ascii_letters + "ğüşıöçĞÜŞİÖÇ"
    chars_list = list(chars)
    key_list = chars_list.copy()
    random.shuffle(key_list)
    
    # JSON formatında kaydetmek için sözlük yapısı
    veri = {
        "chars": "".join(chars_list),
        "key": "".join(key_list)
    }
    
    with open(ANAHTAR_DOSYASI, "w", encoding="utf-8") as f:
        json.dump(veri, f)
    
    print(f"\n[+] Yeni anahtar oluşturuldu ve '{ANAHTAR_DOSYASI}' olarak kaydedildi.")
    return chars_list, key_list

def anahtar_yukle():
    if not os.path.exists(ANAHTAR_DOSYASI):
        print(f"\n[!] '{ANAHTAR_DOSYASI}' bulunamadı! Önce yeni anahtar oluşturmalısınız.")
        return None, None
    
    with open(ANAHTAR_DOSYASI, "r", encoding="utf-8") as f:
        veri = json.load(f)
    
    return list(veri["chars"]), list(veri["key"])

def sifrele(mesaj, chars, key):
    sifreli_mesaj = ""
    for harf in mesaj:
        try:
            index = chars.index(harf)
            sifreli_mesaj += key[index]
        except ValueError:
            sifreli_mesaj += harf
    return sifreli_mesaj

def sifre_coz(sifreli_mesaj, chars, key):
    cozulmus_mesaj = ""
    for harf in sifreli_mesaj:
        try:
            index = key.index(harf)
            cozulmus_mesaj += chars[index]
        except ValueError:
            cozulmus_mesaj += harf
    return cozulmus_mesaj

def menu():
    print("\n--- GELİŞMİŞ RASTGELE ŞİFRELEME ---")
    print("1. Yeni Anahtar Oluştur (Eski anahtar silinir!)")
    print("2. Metin Şifrele (Mevcut anahtarı kullanır)")
    print("3. Şifre Çöz (Mevcut anahtarı kullanır)")
    print("4. Çıkış")
    
    secim = input("Seçiminiz: ")
    
    if secim == '1':
        anahtar_olustur_ve_kaydet()
    
    elif secim == '2':
        chars, key = anahtar_yukle()
        if chars:
            metin = input("Şifrelenecek metin: ")
            print(f"Şifreli Çıktı: {sifrele(metin, chars, key)}")
            
    elif secim == '3':
        chars, key = anahtar_yukle()
        if chars:
            metin = input("Çözülecek şifreli metin: ")
            print(f"Orijinal Metin: {sifre_coz(metin, chars, key)}")
            
    elif secim == '4':
        exit()
    
    menu()

if __name__ == "__main__":
    menu()
