# ASCII Donusturucu ve Sezar Sifreleme/Cozme Konsolu
# BLM101 Donem Projesi - 5. Grup


def ascii_tablosu_yazdir(metin):
    # Metindeki her karakterin onluk (decimal) ve 8-bit ikilik (binary) ASCII degerini listeler
    print("\n--- ASCII Tablosu ---")
    print(f"{'Karakter':<10} | {'Onluk (ASCII)':<14} | {'Ikilik (8-Bit)':<14}")
    print("-" * 44)

    for karakter in metin:
        # ord() fonksiyonu karakterin onluk ASCII kodunu verir
        onluk = ord(karakter)
        # format(onluk, "08b") sayiyi basinda sifirlarla 8 bitlik ikilik metne cevirir
        ikilik = format(onluk, "08b")
        print(f"{karakter:<10} | {onluk:<14} | {ikilik:<14}")


def karakter_kaydir(karakter, anahtar):
    # Buyuk harfler ASCII'de 65 ('A') ile 90 ('Z') arasindadir
    if "A" <= karakter <= "Z":
        baslangic = ord("A")
        # 0-25 araligina indirgeyip anahtar kadar kaydirir, 26'ya mod alarak basa sarar
        yeni_sira = (ord(karakter) - baslangic + anahtar) % 26
        # chr() fonksiyonu sayiyi tekrar harfe cevirir
        return chr(baslangic + yeni_sira)

    # Kucuk harfler ASCII'de 97 ('a') ile 122 ('z') arasindadir
    if "a" <= karakter <= "z":
        baslangic = ord("a")
        yeni_sira = (ord(karakter) - baslangic + anahtar) % 26
        return chr(baslangic + yeni_sira)

    # Harf olmayan karakterleri (bosluk, noktalama, rakam vb.) oldugu gibi geri dondurur
    return karakter


def metin_sifrele(metin, anahtar):
    # Anahtari 26'ya gore mod alir (ornegin 29 anahtar ile 3 anahtar ayni etkiyi yapar)
    anahtar = anahtar % 26
    sonuc = ""

    # Her karakteri ileriye dogru anahtar kadar kaydirir
    for karakter in metin:
        sonuc += karakter_kaydir(karakter, anahtar)

    return sonuc


def metin_coz(sifreli_metin, anahtar):
    # Sifre cozmek icin sifrelemede yapilan kaydirmanin tersini (-anahtar) uygular
    anahtar = anahtar % 26
    sonuc = ""

    for karakter in sifreli_metin:
        sonuc += karakter_kaydir(karakter, -anahtar)

    return sonuc


def anahtar_al():
    # Kullanicidan gecerli bir tamsayi anahtar alana kadar sorar
    while True:
        girdi = input("Kaydirma anahtari girin (orn: 3): ").strip()
        try:
            return int(girdi)
        except ValueError:
            print("Lutfen gecerli bir tamsayi girin.")


def menu():
    # Kullanici cikis yapana kadar menuyu gosteren ana dongu
    while True:
        print("\n=== ASCII ve Sezar Sifreleme Konsolu ===")
        print("1- Metnin ASCII Degerlerini Goster")
        print("2- Metni Sifrele")
        print("3- Sifreli Metni Coz")
        print("0- Cikis")

        secim = input("Seciminiz: ").strip()

        if secim == "1":
            metin = input("ASCII tablosu icin metin girin: ")
            ascii_tablosu_yazdir(metin)
        elif secim == "2":
            metin = input("Sifrelenecek metni girin: ")
            anahtar = anahtar_al()
            sifreli = metin_sifrele(metin, anahtar)
            print(f"Sifreli Metin: {sifreli}")
        elif secim == "3":
            sifreli_metin = input("Cozulecek sifreli metni girin: ")
            anahtar = anahtar_al()
            cozulmus = metin_coz(sifreli_metin, anahtar)
            print(f"Cozulmus Metin: {cozulmus}")
        elif secim == "0":
            print("Programdan cikiliyor...")
            break
        else:
            print("Gecersiz secim, lutfen 0-3 arasinda bir deger girin.")


# Dosya dogrudan calistirildiginda menu() fonksiyonunu baslatir
if __name__ == "__main__":
    menu()