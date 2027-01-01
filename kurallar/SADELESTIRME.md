# Sadeleştirme kuralları

Sadeleştirilmiş metin, aktarılmış metnin ([`AKTARIM.md`](AKTARIM.md)) **anlamını eksiksiz koruyarak** günümüz Türkçesiyle yeniden yazılmasıdır. Okur, aslındaki her fikri, sırasını ve ağırlığını bu metinde bulmalıdır. Değişen, söyleyiş biçimidir.

Sadeleştirme, aktarım bittikten sonra aynı bölüm için yapılır. Her zaman aktarımdan yola çıkılır, taramadan doğrudan sadeleştirilmez. İki metin paragraf paragraf karşılaştırılabilir kalır.

Bu dosya yaşayan bir standarttır. Her bölümden sonra yeni karşılaşılan durumlar karara bağlanır ve en alttaki **Karar günlüğü**ne eklenir (bkz. "Kendi kendini iyileştirme").

## 1. Değişmeyenler

1. **Anlam:**
   - Hiçbir fikir atılmaz, özetlenmez, yumuşatılmaz.
   - Yazarın görüşüne ekleme ya da yorum yapılmaz.
   - Bugün tuhaf gelen bilgiler (eski kozmoloji, tıp, astronomi) olduğu gibi aktarılır. Düzeltilmez, "yanlıştır" denmez.
2. **Sıra ve yapı:**
   - Bölüm, başlık ve paragraf sırası korunur.
   - Paragraflar aktarımla birebir eşleşir: aynı sayıda paragraf, aynı `[s. N]` imleri, aynı dipnot numaraları.
   - Şiirlerin altına eklenen italik anlam paragrafları bu sayıma girmez.
3. **Âyet ve hadîs:**
   - Arapça aslı aktarımdaki gibi, tam harekeli kalır.
   - Meali günümüz Türkçesiyle, ibarenin hemen ardından metin içinde “…” olarak verilir. Dinleyici meali duyar.
   - Dipnotta yalnız kaynak kalır (sûre:âyet, hadîs kaynağı). Kaynak yoksa "Kaynak gösterilmemiş." yazılır.
   - Bir dipnotta Arap harfi ile “…” birlikte bulunmaz. `metin/hazirla.py` dipnottaki meali de okur, meal iki kez okunmuş olur.
   - Yaygın bir meale dayanılmaz, aktarımdaki meal sadeleştirilir.
4. **Tasavvuf terimleri:**
   - Karşılığı tek kelimeyle verilemeyen terimler korunur: nefs, kalp, ruh, sır, zikir, fikir, marifet, fena, beka, seyrüsülûk, mürşit, mürit, tevekkül, teslim, rıza, tecelli, vahdet. Yazımda TDK esas alınır (2.3).
   - İlk geçtiği yerde ayraç içinde kısaca açıklanır. Ör. "fenâ (kulun kendi varlığını Hak'ta yok bilmesi)".
   - Açıklama kitabın sözlüğüne (`sozluk.tsv`) de yazılır. Sonraki geçişlerde tekrarlanmaz.
5. **Şiir:**
   - Manzumeler önce aktarımdaki hâliyle verilir, ölçü ve kafiye bozulmaz.
   - Altına italikle, düz yazı olarak sadeleştirilmiş anlamı yazılır.
6. **Özel adlar:** Kişi ve eser adları bilinen hâliyle yazılır. Ör. Muhyiddin İbnü'l-Arabî, İmâm-ı Rabbânî, *Fusûsu'l-Hikem*. İlk geçtiği yerde yaşadığı dönem verilir.

## 2. Değişenler

1. **Cümle yapısı:**
   - Uzun, iç içe Osmanlıca cümleler anlam birimlerine göre bölünür.
   - Yüklem sona alınır.
   - Bir cümlede tek ana fikir olması hedeflenir, ama düşünce zinciri kopartılmaz.
2. **Kelime seçimi:**
   - Günlük kullanımda karşılığı olan Arapça-Farsça kelime ve tamlamalar Türkçeleştirilir: "mezkûr" → "anılan", "ahvâl-i nâs" → "insanların hâlleri", "ber-vech-i âtî" → "aşağıdaki gibi".
   - Karşılık seçerken anlam kayması olmamalıdır. Tek kelime yetmiyorsa iki-üç kelimelik açıklama tercih edilir.
   - Bugün de yaşayan kelimeler ("sabır", "şükür", "hikmet", "ilim") olduğu gibi kalır. Gereksiz Öztürkçecilik yapılmaz.
3. **İmlâ:**
   - TDK'nın güncel yazım kurallarına uyulur.
   - Düzeltme işareti TDK'nin kullandığı yerlerde kullanılır:
     - anlam ayıran yerlerde (âlem/alem, hâl/hal),
     - k, g, l'den sonraki inceltmede (kâmil, mekân, lâzım),
     - nispet î'sinde (ebedî, ilahî, zatî).
   - Özel adlar ve sure adları TDV İslâm Ansiklopedisi'ndeki (DİA) biçimiyle, ayın ve hemze işaretleri kaldırılarak yazılır: Araf, Enam, Muhyiddin İbnü'l-Arabî.
   - Ayın ve hemze işaretleri (‘ ’) kaldırılır. Kesme işareti olarak düz `'` değil `’` kullanılır.
4. **Eski ekler:** "etdim, içün, olub" gibi eski ek ve yazımlar günümüz biçimine çevrilir: "ettim, için, olup".
5. **Hitap ve kalıp sözler:** "Ey azîz!", "Ma‘lûm ola ki" gibi kalıplar günümüz karşılığıyla korunur ("Ey aziz dost!", "Bilinsin ki"). Üslubun sıcaklığı silinmez.
6. **Tarih ve ölçüler:** Hicrî tarihin yanına ayraç içinde Milâdî karşılığı eklenir. Eski ölçüler (zirâ, fersah, dirhem) korunur, ilk geçtiği yerde yaklaşık karşılığı verilir.

## 3. Sadeleştirenin ekleri

- Açıklama gerektiren her ek, yazarın sözünden ayrılır: kısa açıklamalar `(…)` içinde, uzun olanlar `[Sadeleştiren notu]` dipnotunda.
- Metinde `[?]` bırakılmaz. Aktarımdaki tahmini okuma esas alınır, sadeleştirme cümlenin akışına göre yapılır (bkz. AKTARIM.md, Temel ilke).

## 4. Seslendirme

İki metin de seslendirilebilir. Hangisinin seslendirileceği kitap bazında `kitap.json`'da belirtilir (`"seslendirme": "aktarim" | "sadelestirilmis"`). Sadeleştirilmiş metinde okunuş katmanının işi azalır, ama özel adlar ve terimler için `metin/okunus.tsv` yine geçerlidir.

## 5. Kendi kendini iyileştirme

Her bölüm şu döngüyle işlenir:

1. **Aktar:** Taramadan aktarım yapılır ve bölüm raporuna tahmini okumalar listesi yazılır.
2. **Sadeleştir:** Aktarımdan sadeleştirilmiş metin üretilir. Yeni terimler `sozluk.tsv`'ye eklenir.
3. **Gözden geçir:** İki metin paragraf paragraf karşılaştırılır:
   - Atlanan ya da eklenen fikir var mı?
   - Anlam kayması var mı?
   - Aynı terime farklı karşılık verilmiş mi? (`sozluk.tsv` ile kontrol)
   - Cümleler gereğinden uzun mu, yüklem sonda mı?
4. **Karara bağla:** Gözden geçirmede çıkan genel bir sorun (ör. "‘hâl’ kelimesi bazen durum, bazen tasavvufî hâl anlamında") **Karar günlüğü**ne yazılır. Önceki bölümler bu karara göre düzeltilir.
5. **Seslendir:** Seçili metin seslendirilir. `degerlendir.py` raporundaki okunuş hataları `okunus.tsv`'ye geri beslenir.

## Karar günlüğü

| Tarih | Kitap / bölüm | Karar |
|---|---|---|
| 2026-11-26 | — | Standart ilk sürüm. |
| 2026-11-26 | Mârifetnâme 01 | Her manzum bloğun (Türkçe, Farsça, Arapça) altına tek bir italik anlam paragrafı yazılır. Sayfa imiyle bölünen manzumede her parçanın anlamı kendi sayfasında verilir. Anlam paragrafları paragraf eşleşmesine sayılmaz. |
| 2026-11-26 | Mârifetnâme 01 | Meal, metin içinde «…» ibaresinin ardından verilir. Dipnotta yalnız kaynak kalır, numara korunur. |
| 2026-11-26 | Mârifetnâme 01 | Yazarın Türkçe hadîs tercümeleri “…” içinde doğrudan söz olur: "buyurmuşdur ki …" → "buyurmuştur: “…”". |
| 2026-11-26 | Mârifetnâme 01 | Kalıp sözlerin karşılıkları:<br>• "Ey ‘azîz" → "Ey aziz dost!"<br>• "Ma‘lûm olsun ki" → "Bilinsin ki"<br>• (Beyt), (Kıt‘a), (Mesnevî), (Nazm) → (Beyit), (Kıta), (Mesnevi), (Nazım)<br>• Başlık altı tanıtımlar → "Bu bâb/fasıl/tür … bildirir." |
| 2026-11-26 | Mârifetnâme 01 | Aktarımda [?] olan kelime aynen bırakılır. Raporda önerilen okuma varsa o yazılır ve ardına [?] konur. |
| 2026-11-26 | Mârifetnâme 01 | Sahabe ve sonraki kişilere ilk geçtiği yerde ölüm tarihi verilir: (ö. hicrî/milâdî). Peygamberlere ve meleklere tarih verilmez. |
| 2026-11-26 | Mârifetnâme 01 | Baskıdaki ✱ ayraçları korunur. |
| 2026-11-26 | Mârifetnâme 01 | Bir terime her yerde aynı karşılık verilir, sözlük (`sozluk.tsv`) bağlayıcıdır. Örnekler:<br>• "millet" fırka anlamında "fırka" olur.<br>• "hevâ" "nefsin arzusu" olur.<br>• "rükün" namazın içindeki farzlar, "şart" namazın dışındaki farzlar için kullanılır. |
| 2026-11-26 | Mârifetnâme 01 | Metinde fıkha aykırı görünen ya da baskı hatası olabilecek yerler değiştirilmez. Raporda not edilir. |
| 2026-11-26 | Mârifetnâme 02 | Dipnottaki Arapça ibarenin karşılığı “…” ile değil ayraçla verilir: «…» (ölmeden önce ölünüz). Okunuşu kesin olmayan Latin harfli okuma italik ve tırnaksız yazılır. |
| 2026-11-26 | Mârifetnâme 02 | Meali dipnotta verilmiş manzume için meal italik anlam paragrafına taşınır. Dipnotta yalnız nispet, kaynak ve baskı notu kalır. Tek mısralık bloğa da anlam paragrafı yazılır. Etiket (Mısra‘) → (Mısra). |
| 2026-11-26 | Mârifetnâme 02 | Sayfa imini aşan doğrudan söz tırnağa alınmaz, dolaylı anlatılır. Tırnak iki blok arasında açık kalmaz. |
| 2026-11-26 | Mârifetnâme 02 | fena, beka, huzur gibi kelimeler gündelik anlamda geçtiğinde çevrilir. Terim açıklaması yalnız tasavvufî anlamda geçtiği ilk yerde verilir. "hevâ" "hava" anlamındaysa terim sayılmaz. |
| 2026-11-26 | Mârifetnâme 02 | Eski para ve ölçüler (dirhem, dinar) korunur, ilk geçtiği yerde ayraç içinde açıklanır. |
| 2026-11-26 | Mârifetnâme 02 | Kişi ve yer adlarında metindeki biçim DİA'dan farklıysa DİA biçimi kullanılır: Gazâlî → Gazzâlî, Erzurûm → Erzurum. |
| 2026-11-26 | Mârifetnâme 02 | Aktaranın notundaki maddi hata sadeleştirmede düzeltilir, raporda belirtilir. Aktarım dosyası da aynı turda düzeltilir. |
| 2026-11-27 | Mârifetnâme 03 | Baskıda ayraç içindeki Arapça ibare sadeleştirmede ayraçsız yazılır: `«…»[^n] “meal”`. Aktarımda baskıdaki ayraç korunur. |
| 2026-11-27 | Mârifetnâme 03 | Sayfa imi bir Arapça ibarenin içine düşerse ibare aktarımdaki yerden bölünür. Meal ibarenin bittiği sayfada verilir. |
| 2026-11-27 | Mârifetnâme 03 | Esmâ-i hüsnâ (Vehhâb, Samed, Kahhâr …) korunur, ilk geçtiği yerde ayraç içinde anlamı verilir. TDK sözlüğünde olan TDK yazımıyla (Rahman, Cebbar), olmayan DİA biçimiyle (Deyyân) yazılır. |
| 2026-11-27 | Mârifetnâme 03 | Aktaranın mealinde [?] ile boş bırakılmış kelime, anlam paragrafında Latin harfli okunuşuyla ve [?] ile yazılır: serâyâ [?]. |
| 2026-11-27 | Mârifetnâme 03 | Arap harfi bulunan dipnotta anılan Türkçe kelime tırnakla değil italikle yazılır (*mümin*). |
| 2026-11-27 | Mârifetnâme 03 | "Hevâ" nefse değil başka bir şeye bağlıysa terim sayılmaz: "aşkın hevâsı" → "aşkın arzusu". |
| 2026-11-27 | Mârifetnâme 04 | Bağlamın açıkça gösterdiği dizgi hatası (ör. "zâhir" yerine "tâhir", "olmışdır" yerine "olmamışdır", nev‘ yerine yanlışlıkla "Fasl" başlığı) sadeleştirmede düzeltilmiş anlamıyla yazılır ve `[Sadeleştiren notu]` dipnotunda belirtilir. Aktarımda baskıdaki biçim kalır. Fıkhî ya da içerikle ilgili şüpheli yerler bu kurala girmez, değiştirilmez. |
| 2026-11-27 | — | Kullanıcı kararı: `[?]` metinde kalmaz. Okunamayan yer bağlama en uygun okumayla doldurulur, raporun "Tahmini okumalar" listesine yazılır. Önceki "[?] aynen bırakılır" kararlarının yerine geçer. Seste `[?]` soru tonlamasına yol açıyordu. |
| 2026-11-27 | Mârifetnâme 04 | Dizgi hatası için aktarımda zaten bir dipnot varsa sadeleştirmede yeni numara açılmaz, o dipnot `[Sadeleştiren notu]` olarak yeniden yazılır. |
| 2026-11-27 | Mârifetnâme 04 | Sözlükte açıklanmış terim, tür başlığının altındaki tanıtım cümlesinde yeniden açıklanmaz. Ad listeleri (ör. izafî ruhun adları) Türkçe karşılıklarıyla verilir. |
| 2026-11-27 | Mârifetnâme 04 | Dirhem ağırlık olarak geçtiğinde ilk yerde gram karşılığı verilir (1 dirhem ≈ 3,2 g). |
| 2026-11-27 | Mârifetnâme 05 | Dipnotu olmayan kısa Arapça sözün meali ibarenin hemen ardına “…” içinde yazılır. |
| 2026-11-27 | Mârifetnâme 05 | "✱ Rubâ‘iyyât ✱" → "✱ Rubailer ✱", "(Rubâ‘î)" → "(Rubai)". |
| 2026-11-27 | Mârifetnâme 05 | Baskıda öznesi düşmüş cümlede özne ayraç içinde tamamlanır. "Sâlik" ve "muhakkik" terim olarak korunur, "mübtedi" "yola yeni başlayan" diye çevrilir. |
| 2026-11-27 | Mârifetnâme 06 | Tan vakti anlamındaki "seher" korunur. Uyanıklık anlamındaki "sehar" (سهر) "uykusuzluk" ya da "gece uyanık kalmak" diye yazılır. |
| 2026-11-27 | Mârifetnâme 06 | Manzumede öznesi belirsiz redifte özne anlam paragrafında ayraç içinde tamamlanır: "(âşık)". |
| 2026-11-27 | Mârifetnâme 06 | Cinaslı sözde iki anlam da duyulacak biçimde verilir, gerekirse asıl kelime ayraçta kalır: "yok (lâ) … ancak Allah (illallah)". |
| 2026-11-27 | Mârifetnâme 07 | Dizgi hatasının olduğu cümlede dipnot yoksa yeni numara açılmaz. Not, aynı ya da bir önceki cümlenin dipnotunun sonuna `[Sadeleştiren notu]` olarak eklenir ve yeri belirtilir. |
| 2026-11-27 | Mârifetnâme 07 | Aynı terim başka bir ilimde başka anlamdaysa sözlüğe ayrı satır açılır: fıkıhta "ilm-i hâl", tasavvufta "hâl ilmi". |
| 2026-11-27 | Mârifetnâme 07 | Sayfa imini aşan söz tırnaksız, iki noktadan sonra düz verilebilir. Hadis dizilerinde "Yine buyurmuştur ki …" kalıbı kullanılır. Cinas kuralı ses benzerliğine dayanan ikililere de uygulanır (cirm/cürm). |
| 2026-11-27 | Mârifetnâme 08 | Metinde kişi adlarında "b." kısaltması yerine "bin" yazılır (seslendirmede nokta cümleyi böler). Dipnotlarda "b." kalabilir. |
| 2026-11-27 | Mârifetnâme 08 | Sözlükte tasavvufî karşılığı olan kelime gündelik anlamda geçerse çevrilir: "vahdet ve kesret" → "yalnızlık ve kalabalık". |
| 2026-11-27 | Mârifetnâme 08 | Yalnız vezin, redif ya da bağlamın tek okumaya zorladığı yer dizgi hatası sayılıp düzeltilir. "… kastedilmiş olabilir" türü okumalar içerik şüphesidir, değiştirilmez. |
| 2026-11-27 | Mârifetnâme 09 | Zikir cümlesi olarak geçen kısa Arapça (lâ ilâhe illallah, Allah, Hû) metinde Latin harfle yazılır, ilk geçişte anlamı ayraç içinde verilir. |
| 2026-11-27 | Mârifetnâme 09 | "Zikir, zâkir ve Mezkûr" → "zikir, zikreden ve Zikredilen"; Allah kastedildiğinde büyük harf. |
| 2026-11-27 | Mârifetnâme 09 | Aktarımdaki zayıf okuma dinleyiciye anlamsız geliyorsa ve bağlam bir okumayı açıkça istiyorsa sadeleştirmede o okuma yazılır, dipnotta belirtilir (ör. "evvel ve elyeddir" → "ilk ve ebedîdir"). Kullanıcı kararı: metin akışa göre doldurulur. |
| 2026-11-28 | Mârifetnâme (genel) | Şiirlerin aslı (Osmanlıca, Farsça, Arapça vezinli mısralar) seslendirmede okunmaya devam eder, ardından Türkçe anlamı okunur. Kulak testinde aslıyla okunan şiirler nesirden düşük puan aldı (2,82 / 3,66) ve yanlış uzatmaların hepsi şiirdeydi; kullanıcı kararı: kusur kalsın, asıl okunsun. |
| 2026-11-29 | Mârifetnâme 10 | Aktarımda nesir içinde satır içi bırakılmış tek Arapça beytin (baskıda «(بيت)» ile, mısraları ✱ ile ayrılmış) meali italik paragraf açılmadan ibarenin hemen ardından “…” içinde verilir. Blok alıntıya alınmış manzumelerde italik anlam paragrafı kuralı geçerlidir. |
| 2026-11-29 | Mârifetnâme 10 | Uzun terim listeleri (âfetler, faziletler) Türkçe karşılıklarıyla verilir; tek kelimeyle karşılanamayan tasavvuf terimi Türkçe açıklamanın ardından ayraçta kalır: "başkasını kendine tercih etmek (îsâr)". Aktarımda baskıda yan yana dizilen liste öğeleri virgülle ayrılır ve dipnotta belirtilir. |
| 2026-11-29 | Mârifetnâme 10 | «تخليه / تحليه» çifti aktarımda ikisi de "tahliye" yazılır; sadeleştirmede "arındırma (tahliye) ve süsleme (tahliye)", sonra "arındırmak ve süslemek" olur. |
| 2026-12-02 | Mârifetnâme 13 | Baskıda nesir içinde ✱ ile dizilmiş Türkçe ve Farsça manzumeler (beyit, kıta, rubai, kısa mesnevi) Arapça beyitler gibi satır içinde aslıyla kalır; anlamı italik paragraf açılmadan ardından “…” içinde verilir. Türkçe-Arapça karışık (mülemma) beyitte tek “…” iki mısraı birlikte karşılar. |
| 2026-12-02 | Mârifetnâme 14 | Nakaratlı çok sütunlu manzume (Tefvîznâme) bent bent blok alıntıda verilir, nakarat her bentte yazılır. Altına bütün bentler için tek bir italik anlam paragrafı yazılır; nakaratın anlamı yalnız başta ve sonda söylenir. |
| 2026-12-07 | Mârifetnâme 20 | Satır başına üç mısra taşıyan üç sütunlu manzume satır satır sağdan sola, yukarıdan aşağıya okunur ve kâfiyeye göre beyitlere ayrılarak iki sütunlu manzumeler gibi blok alıntıda verilir; okuma sırası dipnotta belirtilir. Sayfa imi beyit sınırına düşerse manzume iki bloğa ayrılır, her parçanın anlamı kendi sayfasında verilir. |
| 2026-12-07 | Mârifetnâme 21 | Dört sütunlu manzumede her satır bir beyittir: sağdaki iki sütun birinci, soldaki iki sütun ikinci mısradır; satırlar sağdan sola okunur, kâfiye sırayı doğrular, beyit iki sütunlu manzumeler gibi blok alıntıda verilir. Nesir içinde ✱ ile başlayıp sonraki sayfada sütunlarla süren musammat nazmın satır içi beyti de bloğa alınır, iç ✱ işaretleri düşer; parçalar sayfa imiyle ayrı bloklardır ve düzen dipnotta belirtilir. |
| 2026-12-08 | Mârifetnâme 23 | Birleştirme bölümlerinde (birden çok fasıl tek dosyada) her fasıl kendi `###` başlığıyla (aktarımda Fasl-ı …, sadeleştirmede … Fasıl), nev‘leri `####` ile verilir; her faslın giriş paragrafı ve ilk dipnotu ayrı kalır. Bir faslın sonundaki nazmın dipnotu, faslın orada bittiğini ve nazmın hangi nev‘e ait olduğunu söyler. Nazmın üstünde «(بيت)» ile ayrı dizilmiş tek beyit ayrı blok alıntı olur ve kendi anlam paragrafını alır; nazmın ilk sütununa dizilmiş «(نظم)» etiketi ayrı satıra alınır. |
| 2026-12-09 | Mârifetnâme 24 | Baskıdaki âyet lafzı Mushaf’tan farklıysa (ör. «وَلَيْسَ عَلَيْكُمْ فِي الدّ۪ينِ مِنْ حَرَجٍ», Hac 22:78’de «وَمَا جَعَلَ …») ibâre baskıdaki gibi kalır; aktarımda dipnot Mushaf lafzını ve sûre:âyeti verir, sadeleştirmede meal baskıdaki lafza göre yazılır ve dipnot “Mushaf’ta … biraz farklı lafızla geçer” der. Baskıda ✱ ile ayrılmamış Arapça ibare «…» içine alınır, ✱ eklenmez. |
| 2026-12-09 | Mârifetnâme 25a | Baskıdaki şekil ya da plan (ör. s. 512’deki ev planı) sayfa imiyle kendi yerinde, okunabilen yazıları bölge bölge ayrı düz paragraflar hâlinde verilir; aktarımda girişi `[Şekil: …]` ile aktaranın eki olarak işaretlenir, sadeleştirmede düz cümle olur. Liste imi (`- `) kullanılmaz: `hazirla.py` onu okunuşa sızdırır. Okunamayan küçük yazılar alınmaz, dipnotta belirtilir. Nesir içinde Arap harfiyle ✱’sız dizilmiş saygı ve dua kalıpları (celle şânuhû, radıyallâhu ‘anh …) Latin harfle yazılır. |
| 2026-12-09 | Mârifetnâme 25b | Şeyhin “Monlâ …” hitabıyla başlayan Arapça hikmet dizisinde (s. 523–525) hitap Latin harfle «…» dışında kalır, her hikmet ayrı «…» olur, ✱ yerleri baskıdaki gibidir. Aktarımda meâller her sayfanın ilk (ya da sayfaya taşan) hikmetinin dipnotunda sırasıyla toplanır; sadeleştirmede her hikmetin meâli ardından “…” içinde verilir, dipnotta yalnız kaynak ve sayfa notu kalır. Dört sütunlu, nakaratlı Arapça manzumede (Ricâlallâh) her bent iki satır ve nakarat satırı olarak tek «…» içinde blok alıntıya alınır; anlam paragrafında nakaratın anlamı bir kez söylenir. |
| 2026-12-10 | Mârifetnâme 26 | Ana kısım değişince (Hâtime) dosya `#` başlıkla açılır (aktarımda `# Hâtimetü’l-Kitâb`, sadeleştirmede `# Hâtime: Kitabın Sonu`); Hâtime’de bâb olmadığı için fasıllar yine `###`, nev‘ler `####` kalır. Art arda dizilmiş âyet ve kudsî hadîslerde her «…» kendi dipnotunu alır; ✱ ile bölünmüş tek âyette dipnot son parçaya konur, sadeleştirmede her parçanın meâli kendi ardından verilir. Yazarın Türkçe naklettiği uzun hadîs dizilerinde (“Ve buyurmışdır ki …”) her hadîse dipnot açılmaz; kaynağı bilinenler sayfa ya da paragraf parçasının sonundaki tek dipnotta sırayla toplanır. |
| 2026-12-10 | Mârifetnâme 27 | Âdâb listelerinde (“biri … itmekdir ve biri …”) baskı olumsuz mastarı «…ممكدر» diye dizer, ikinci mîm sıkışıp «…مكدر» gibi görünebilir. Sayımın, kaynağın ve cümlenin açıkça yasak bildirdiği yerde aktarımda olumsuz okunur (“itmemekdir”), ilk dipnotta genel olarak belirtilir ve raporun tahmini okumalar tablosuna toplu yazılır. Nakaratı satır ortasına dizilmiş iki sütunlu bentli nazım (terkîb-i bend benzeri) Mârifetnâme 14 kararıyla tek blokta, bentler `>` boş satırıyla ayrılarak verilir. |
| 2026-12-11 | Mârifetnâme 28 | Mârifetnâme 27’deki olumsuz mastar kararı olumsuz istek kipine de uygulanır: nasihat dizilerinde baskı «…ميه‌سن» yerine mîmsiz «…يه‌سن» dizebilir; cümle, sayım ya da bilinen kaynak (ör. Ebû Hanîfe’nin vasiyyeti) açıkça yasak bildiriyorsa aktarımda olumsuz okunur (“söylemeyesin”), ilk dipnotta genel olarak belirtilir. Uzun âfet ve sebep sayımları (“biri … eylemekdir”) sadeleştirmede her madde “Biri, …” ile başlayan kısa cümle olur; grup başlıkları (“Kulağın afetleri on ikidir:”) iki noktayla açılır, liste imi kullanılmaz. |
| 2026-12-11 | Mârifetnâme 29 | Baskıda ✱ ile çok sayıda kısa cümleye bölünmüş uzun Arapça münâcât, her cümle ayrı «…» yapılmadan anlam birimlerine göre birkaç «…» grubuna ayrılır; grup içindeki ✱ işaretleri Arapça şiirdeki gibi «…» içinde baskıdaki yerinde kalır, gruplar arası ✱ dışarıda kalır. Aktarımda her grubun meâli kendi dipnotunda, sadeleştirmede grubun ardından “…” içinde verilir. Kitabın sonunda tâbi‘ hâtimesinden sonra basılmış müellif metni (ör. s. 564’teki mektup) kitaba alınır; tâbi‘ın kendi hâtimesi, kolofonu, fihrist ve hata-sevap cetveli alınmaz, raporda özetlenir. |
| 2026-12-11 | Mârifetnâme 30 | Kitabın başı (Dîbâce ve Mukaddime) Hâtime gibi `#` ile açılır: aktarımda baskıda başlığı olmayan Dîbâce için aktaranın `# Dîbâce` başlığı, sonra `# Mukaddimetü’l-Kitâb`; sadeleştirmede `# Önsöz` ve `# Mukaddime`. Bâb olmadığı için fasıllar `###`, nev‘ler `####`. Baskıda ✱ ile ayrılmış uzun âyet zincirinde (s. 3–5) her âyet ayrı «…» ve kendi dipnotunu alır; aralarında ✱ olmadan bitişik dizilmiş âyetler tek «…» olur, dipnot hepsinin yerini gösterir; âyet içine düşen ✱ yerinde kalır, dipnot son parçaya konur. Sadeleştirmede hicrî tarihin Milâdî karşılığı iki yıla düşüyorsa tam yazılır: “(1756–1757)”; “1756-57” biçimi `hazirla.py`’de yanlış okunur. |
| 2026-12-22 | Mârifetnâme 32 | Baskıda nev‘ sayısına girmeyen, «﴿تنبيه﴾» gibi başlıklı ek uyarı bulunduğu nev‘in altına bir düzey aşağı alınır: aktarımda `##### Tenbîh`, sadeleştirmede `##### Uyarı`. Okunacak yazısı seslendirilmeyecek tam sayfa levhada (ör. s. 22–23 kozmoloji levhaları) aktarımda sayfa imiyle tek satırlık `[Şekil: …]` paragrafı, sadeleştirmede “Bu sayfada … gösteren bir levha vardır.” cümlesi yazılır; levhanın ne gösterdiği ve içindeki başlıca yazılar dipnotta ve raporda anlatılır (karar 25a’daki bölge bölge aktarım, yazıları metnin parçası olan planlar içindir). |
| 2026-12-22 | Mârifetnâme 33 | Esas taramada eksik olan sayfalar (ör. 1330 TBMM taramasında s. 28–29) başka bir Osmanlı harfli nüshadan tamamlanır. Eksik sayfaların imi (`[s. 28]`) konmaz; aktarılan kısmın başına ve sonuna “… TBMM taramasında s. N–M yoktur; bu kısım … nüshasından (… sayfa X–Y) aktarılmıştır.” kalıbıyla `[Aktaran notu]` dipnotu konur, sadeleştirmede de aynı not kalır. Esas baskının sonraki sayfa imi, o sayfanın ilk kelimesinin denk geldiği yere konur (manzûme içindeyse iki blok arasına). Öbür nüshanın imlâsı ve ✱ kullanımı olduğu gibi aktarılır, eksik ✱ eklenmez; örtüşen kenarlardaki farklar raporda listelenir. |
| 2026-12-23 | Mârifetnâme 34 | Metnin yanına kutu içinde dizilmiş sayı tabloları ve işlem örnekleri aktarımda ilgili cümlenin ardına ayrı bir `[Tablo: …]` paragrafı olarak konur, bütün rakamları dipnotta verilir; sadeleştirmede aynı yerde “Burada … gösteren bir örnek/cetvel vardır.” cümlesi yazılır. Okunacak metinde bütün sayılar ve kesirler yazıyla verilir (“iki tam beşte bir”), rakam yalnız dipnotta kalır. İşlemlerin hepsi yeniden hesaplanır: sonucun açıkça gösterdiği dizgi hatası (ör. “beş ve südüs” yerine “beş südüs”) sadeleştirmede düzeltilip dipnotta belirtilir, düşmüş örnekler tamamlanmaz. Metin içindeki rakamla kesir şekilleri aktarımda köşeli ayraçta kalır, sadeleştirmede sözle anlatılır. |
| 2026-12-23 | Mârifetnâme 35 | Tam sayfa levhada şekillerin altında açıklayıcı cümleler varsa (ör. s. 44) aktarımda `[Şekil: …]` paragrafının ardından her biri ayrı paragraf olarak aktarılır; şekil içindeki tek tek adlar yalnız dipnotta anlatılır. Sadeleştirmede bu cümlelerdeki “bu şekilde”, “böyle” sözleri çizilen biçimle karşılanır (“altıgen görünür”). Geometri terimlerinde bugünkü karşılık esas alınır, Osmanlıcası ilk geçişte ayraçta verilir; terim şekle göre karşılanır (*kutr* dairede “çap”, dörtgende “köşegen”; *veter* dairede “kiriş”, üçgende “karşı kenar”). Ölçü kuralları yeniden hesaplanır; içerikçe tartışmalı kural değiştirilmez, raporda not edilir. |
| 2026-12-23 | Mârifetnâme 36 | Astronomi terimlerinde bugünkü karşılık esas alınır (mu‘addilü’n-nehâr “gök ekvatoru”, mıntıkatü’l-burûc “tutulum dairesi”, nısfü’n-nehâr “meridyen”, semt-i re’s “başucu noktası”); başlıcalarının Osmanlıcası ilk geçişte ayraçta verilir, yer merkezli anlatım düzeltilmez. Baskıda iki sayfaya bölünen tamlama ya da kelime sonraki sayfaya bütün olarak alınır ve dipnotta belirtilir. Yazarın başka bir âlimden yaptığı uzun iktibasın bittiği yer sadeleştirmede kısa bir cümleyle söylenir (“Gazzâlî’nin sözü burada biter”). |
| 2026-12-23 | Mârifetnâme 37 | Üç sütunlu uzun öğretici manzume (s. 54–58, 193 beyit) sayfa sayfa tek blokta verilir; beyit iki sayfaya bölünmüşse ikinci mısra önceki sayfaya alınır, dipnotta belirtilir. Anlam paragrafı her bilgi için (ör. her Ay menzilinin saati, yönü, yıldızları, yeri) kısa ve tam cümlelerle yazılır. Burç adları bugünkü karşılıklarıyla (Koç, Boğa …), Osmanlıcası ilk geçişte ayraçta verilir; menzil adları korunur. Ad listelerindeki sıra rakamları iki metinde de kaldırılır, dipnotta söylenir. Baskıya sonradan eklenmiş, “tezyîl” başlıklı metin `##### Tezyîl` / `##### Ek` başlığıyla aktarılır, yazara ait olmadığı dipnotta belirtilir. Metnin kendi toplamının açıkça gösterdiği sayı hatası (366 yerine 360) sadeleştirmede düzeltilir, aktarımda kalır. |
| 2026-12-27 | Mârifetnâme 38 | Gezegen fasıllarında (ve benzer biçimde kurulan 39 ve sonrasında) tekrar eden kalıp cümleler her fasılda aynı karşılıkla yazılır; bir fasıldaki dizgi hatası öbür fasıldaki eş cümleye göre düzeltilir ve dipnotta belirtilir. Metinde Zuhal, Müşteri, Merih adları korunur, bugünkü ad fasıl tanıtımında bir kez “yani Satürn’ü” diye söylenir. Evc “yeröte”, hadîd “yerberi” olur; aynı kelimeler tedvir için kullanılınca “en üst yer” ve “en alçak nokta” denir. Harfle (ebcedle) yazılmış yıl aktarımda okunuşuyla (gasyez) kalır, sadeleştirmede sayı yazıyla söylenir. “Bin kere bin”li uzaklıklar milyonla yazılır. |
| 2026-12-28 | Mârifetnâme 39 | Metnin kendi sayılarından kesin olarak hesaplanan hata (ör. iki uzaklığın farkı 189.128 iken 189.628) sadeleştirmede düzeltilir ve dipnotta belirtilir; yalnız yaklaşık bir değer beklenebiliyorsa (ör. Zühre’nin “sekiz buçuk ay” ileri gidişi) sayı değiştirilmez, dipnotta söylenir. Eski iklim, ırk ve huy genellemeleri eksiltilmeden aktarılır, bugün bilimsel değeri olmadığı dipnotta kısaca belirtilir. |
| 2026-12-29 | Mârifetnâme 40 | Manzumede harfle (ebcedle) kurulmuş takvim kuralı ya da ezber anahtarı şiirde baskının düzeltilmiş hâliyle kalır; anlam paragrafında harf değil sayı ya da gösterdiği ad (gün, gezegen) söylenir. Bozuk harf dizisi hesapla kurulabiliyorsa hesaba göre okunur, baskıdaki biçim ve dizi aktarım dipnotunda verilir. Fal, hacamat ve ilaç vakitleri gibi inanç ve eski tıp bilgileri eksiltilmeden aktarılır, sağlık bakımından değeri olmadığı dipnotta söylenir. Sadeleştirmede sonunda dipnot imi bulunan mısraya, seslendirmede duraklama olsun diye imden önce nokta konur. |
| 2026-12-29 | Mârifetnâme 41 | Sıra sayısı yanlış dizilmiş nev‘ ya da fasıl başlığı (ör. “Nev‘-i Sânî” yerine ikinci kez “Nev‘-i Sâlis”) aktarımda baskıdaki gibi kalır, sadeleştirmede sıraya göre düzeltilir; not, başlığa değil altındaki tanıtım cümlesine konur. Bugün uygulanırsa tehlikeli olabilecek eski yöntem (ör. mağaranın havasını mum aleviyle yoklamak) metinde eksiltilmeden kalır, güvenli olmadığı dipnotta söylenir. |
| 2027-01-01 | Mârifetnâme 42 | Namaz vakti, yıl ve ay başı cetvelleri aktarımda bütün haneleriyle dipnota yazılır, hesapla sınanır; tutmayan hane düzeltilmez, beklenen değer dipnotta verilir. Sadeleştirmede cetvelin ne işe yaradığı ve nasıl okunduğu birkaç cümleyle, bir örnekle anlatılır; örnek sadeleştirene aitse dipnotta söylenir. Baskıda yalnız “Beyt-i evvel” gibi bir etiketle duran anahtar beyit, sadeleştirmede ne bildirdiğini söyleyen bir cümleyle açılır; harflerinin sayı değeri anlam paragrafında birkaç örnekle, tam dizisi dipnotta verilir. Eski ay adları (Âzâr, Eyyâr, Kânûn-ı Sânî) düz yazıda bugünkü adlarıyla söylenir, şiirde korunur. |
