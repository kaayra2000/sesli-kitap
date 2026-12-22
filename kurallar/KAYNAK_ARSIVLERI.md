# Taranmış nüsha bulmak için arşivler

Yeni bir kitaba başlamadan önce Osmanlı harfli baskının taramasını aramak için bakılacak yerler. Bir eserin künyesini (basım yeri, yılı, matbaası) bulmak için önce Özege kataloğuna bakılır, sonra aşağıdaki arşivlerde nüsha aranır.

Telif kuralı değişmez: yazarın ve varsa çevirmenin ölüm yılı yetkili bir kaynaktan doğrulanmadan kitap seçilmez. Modern Latin harfli baskılar kaynak alınmaz.

## Daha önce kullanılan

| Arşiv | Adres | Not |
|---|---|---|
| TBMM Kütüphanesi Açık Erişim | https://acikerisim.tbmm.gov.tr | Mârifetnâme'nin 1330 baskısı buradan alındı. Giriş istemez, PDF indirilir. |

## Bakılacak yerler

| Arşiv | Adres | Not |
|---|---|---|
| Milli Kütüphane dijital arşivi | https://www.mkutup.gov.tr | Osmanlıca matbu eserlerde en güçlü ihtimal. Giriş istiyor, aramayı kullanıcı yapmalı. |
| İSAM Kütüphanesi | https://ktp.isam.org.tr | Osmanlıca matbu koleksiyonu geniş. Dijital kopya isteği gönderilebilir. |
| İBB Atatürk Kitaplığı | https://ataturkkitapligi.ibb.gov.tr | Nadir eser dijital kopya isteği var. el-Munkız için kayıt çıkmamıştı. |
| İstanbul Üniversitesi Nadir Eserler Kütüphanesi (NEK) | https://nek.istanbul.edu.tr | Doğrulanmadı. Hocanın adını hatırlayamadığı "N ile başlayan" arşiv bu olabilir. |
| HathiTrust | https://www.hathitrust.org | Düz `curl` 403 alıyor, ama Playwright tarayıcısında girişsiz açılıyor. "pd" haklı kayıtlarda tüm kitap PDF'i indirilebiliyor. Arka arkaya çok PDF istenince geçici engel veriyor; PDF'leri tek tek ve aralıklı indir. Gazâlî tercümelerinin çoğu burada bulundu (2026-11-30). |
| Google Books | https://books.google.com | Otomatik aramada istek sınırına takılıyor. Kullanıcının kendi tarayıcısından bakılmalı. |
| İTÜ Nadir Eserler dijital koleksiyonu | https://dijitalkoleksiyonlar.kutuphane.itu.edu.tr | Daha çok Osmanlı dönemi bilim ve teknik kitapları. |
| IRCICA Kütüphanesi | https://library.ircica.org | Osmanlıca taramalar, OCR'lı. Doğrulanmadı. |
| Muteferriqa | (arama motorunda "Muteferriqa Osmanlıca") | Osmanlıca basma kitaplarda tam metin arama. Özege koleksiyonundan 30.000'den fazla eser. Doğrulanmadı. |
| archive.org | https://archive.org | Osmanlıca baskı nadiren var. el-Munkız için kayıt çıkmamıştı. |

## Künye için

| Kaynak | Yer | Not |
|---|---|---|
| Özege, *Eski Harflerle Basılmış Türkçe Eserler Kataloğu* | `bedri_gencer` reposunda PDF ve aktarımı | Metin içermez, yalnız künye verir. Bir eserin hangi baskılarının olduğunu bulmak için kullanılır. |

## Bekleyen aramalar

- Mârifetnâme s. 28–29: TBMM taramasında yok. Başka bir 1330 nüshası ya da başka bir baskı lazım (bkz. `kitaplar/marifetname/plan.md`).
  - 2026-11-30 araması: İnternette serbest erişimli tam tarama bulunamadı.
    - İstanbul 1310 baskısı (Matbaa-i Âmire, 16 + 564 s.) da 564 sayfa. Sayfa düzeni muhtemelen 1330 ile aynı; s. 28–29 için en iyi aday. Yalnız sahaf ilanında görüldü.
    - NYPL Spencer Turk. MS 12 (1245/1829 yazması): yalnız 3 minyatür görüntüsü var.
    - Princeton Islamic MSS NS 961q (1792–1809 yazması): görüntü yok.
    - İTÜ Nadir Eserler kaydı (nadireserko/220113): site zaman aşımına uğradı, kullanıcı kendi tarayıcısından bakmalı.
    - Kalan yollar: Milli Kütüphane ve Yazma Eserler Kurumu (yazmalar.gov.tr; ikisi de üyelik istiyor), HathiTrust ve Google Books (kullanıcının tarayıcısından).
  - 2026-12-22: Çözüldü. HathiTrust'ta Columbia Üniversitesi'nin Osmanlı harfli baskısı tam erişimli: https://babel.hathitrust.org/cgi/pt?id=nnc1.0023397969 (660 s.; katalogdaki "[Istanbul? 1737]" tarihi güvenilir değil, künye belirlenemedi). 1330'un s. 28–29'u bu nüshanın Fenn-i Evvel s. 7–10'una (seq 65–68) denk gelir; 33. bölüm buradan tamamlandı. Görüntüler Playwright sekmesinde sayfa içi `fetch('/cgi/imgsrv/image?id=…&seq=N&size=200')` ile alınır; doğrudan istek 403 alır. Aynı katalogda Michigan'ın 1220/1806 yazması da tam erişimli: mdp.39015079129824.
- el-Munkız mine'd-Dalâl tercümesi (Said ve Zihnî, Matbaa-i Âmire 1287/1870): HathiTrust'ta bulundu, "pd": https://babel.hathitrust.org/cgi/pt?id=uc1.a0001767219 (116 tarama). Said Efendi'nin kimliği ve ölüm yılı belirsiz; Mehmed Zihnî 1913'te öldü (TDV).
- Gazâlî'nin diğer Osmanlıca basma tercümelerinin HathiTrust taramaları ("pd"):
  - Minhâcü'l-Âbidîn, 1280, anonim: https://babel.hathitrust.org/cgi/pt?id=hvd.32044091673509
  - Kîmyâ-yı Saâdet, 1304, "Rıza Efendi marifetiyle": https://babel.hathitrust.org/cgi/pt?id=njp.32101063974206
  - Riyâzü'l-mûkınîn, Eyüp Sabri Paşa (öl. 1890), 1298: https://babel.hathitrust.org/cgi/pt?id=hvd.32044091673475
  - Künyeler için bkz. Günaydın, Dîvân 16/30 (2011): https://www.divandergisi.com/pdf/334.pdf
