# ASCII Dönüştürücü ve Sezar Şifreleme/Çözme Konsolu

## Öğrenci Bilgileri
* **Ad Soyad:** Nisanur Akboğa
* **Öğrenci Numarası:** 25360859019
* **Ders:** BLM101 - Bilgisayar Mühendisliğine Giriş

## Proje Konusu
5. Grup: Karakter Temsili ve Metin Gizleme (ASCII Tablosu & Sezar Şifreleme)

## Kurulum ve Çalıştırma
* Bilgisayarda **Python 3** kurulu olmalıdır.
* Terminal veya VS Code üzerinden `kodlar` klasöründeki Python dosyasını çalıştırın:
  ```bash
  python kodlar/ascii_sezar.py

 ## Proje ve Algoritma Açıklaması
Program, konsol menüsü üzerinden 3 temel işlem sunar:
1. **Metnin ASCII Değerlerini Göster:** Girilen metindeki her karakterin `ord()` fonksiyonu ile onluk ASCII değerini bulur ve `format(..., "08b")` ile 8 bitlik ikilik (binary) karşılığını tablo halinde ekrana yazdırır.
2. **Metni Şifrele:** Girilen metni ve tam sayı kaydırma anahtarını alır. Büyük ve küçük harfleri ASCII aralıkları (`A-Z` ve `a-z`) içinde modüler aritmetik (`% 26`) kullanarak kaydırır; boşluk, rakam ve noktalama işaretlerini bozmadan korur.
3. **Şifreli Metni Çöz:** Şifreli metin ve anahtar verildiğinde kaydırmayı ters yönde (`-anahtar`) uygulayarak orijinal metni geri döndürür. 