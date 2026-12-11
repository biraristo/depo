# Claude İncelemesi — el-Mes‘ûdî

Madde Claude iş hattında yazıldı: GAS'ın 17 cildi taranarak bir yazar ajan maddeyi kurdu, ondan bağımsız bir denetçi ajan her iddiayı atıf verilen sayfada doğruladı, ana ajan otomatik atıf denetimiyle son kontrolü yaptı (2026-12-11).


## Yazar raporu


Çıktılar: ~/yaz/el-mesudi.json, ~/yaz/el-mesudi.md, ~/is/el-mesudi/kapsam.tsv, bu dosya.

## Sayımlar
- Eser: 44 (Mevcut 5, İktibas 5, Şüpheli 3, Kayıp 31); nüsha 106
- Katkı 26; ilişki 33; tenkit 25; adaş uyarısı 5
- kapsam.tsv: satır sayısı için dosyaya bakınız (kullanildi / adas / yalniz-kaynak-atfi / dizin)
- Taranan ciltler: I–XVII (XII'de isabet yok)

## Sorunlu sayfalar / belirsizlikler
- XIV 429: işaret "1429]" bozuk; İdrîsî paragrafı 429 sayıldı
- VIII 168: işaret "[168 ]" boşluklu; harvest 167'ye atıyor, din modeli 169 yazıyor, doğrusu 168
- XIII 137–139 işaretleri bozuk; VI 204 liste kayık; XVII içindekiler kayması
- I 336 eser adları metin katmanında eksik, sayfa görüntüsünden alındı
- Seylan/Çin: I 332–333 ile XIV 215 çelişir; İstahr 303/915 (XIV) ile 305/917 (I) farklı
- Kahire nüshası VIII 233–4 "H. 255" görüntüden doğrulandı
- Kayıp eser statüsü, GAS'ta yalnız ad/iktibas bulunmasından çıkarıldı
- K. el-‘Acâ'ib'in aidiyeti tartışmalı (Şüpheli)
- XV 88–90 (Quatremère/Süleymân et-Tâcir) kullanılmadı; XIV 267 ‘Unvânü'l-me‘ârif sahip kaydı doğrulanmadı
- check.py'deki kalan "isim yok" satırları: Kânûn adaşı sayfaları, XV 155 adaş, devam sayfaları (VI 202–203, XIV 211–213, VII 242–243), işaret bozuklukları; hepsi gerekçeli
- linker.py, render.py, check.py ve ~/mnt/alimler/ değiştirilmedi


## Bağımsız denetim raporu


## Düzeltmeler (önce -> sonra, sayfa)
1. VIII, 168 -> VIII, 169 (İbn Kuteybe/Ebû Hanîfe haberi, Mürûc III, 442): msd_c ilişkiler (2), msd_d gas_dizin, tenkit "VIII, 168–169" yeniden yazıldı (ana ajan bildirimi; sayfa görüntüsü [170]'ten önce).
2. 29 eser "Kayıp" -> "İktibas" (VI, 198–204 ve I, 336, XVII, 123 yalnızca ad + alıntı yeri verir; GAS ayrıca "kayıp" demez). Özetlerin başına dürüst not eklendi ("GAS bu eserin kayıp olduğunu ayrıca belirtmez; yalnızca adı ve alıntı yerleriyle bilinir"). "Kayıp" yalnız şu 2 eserde kaldı: K. el-Kadâyâ ve't-tecârib (XIV, 215 "günümüzde kayıp") ve Mir'âtü'z-zamân (XIV, 25; XIII, 138 "kaybolan").
3. K. el-Kadâyâ özeti: "Mukaddimât el-Kadâyâ ve't-tecârib kaydı (VI, 202)" GAS'ta bulunamadı -> silindi; yerine VI, 202'deki alıntı yerleri yazıldı (Mürûc I, 336; II, 284, 406, 408; III, 5, 405; VI, 12).
4. K. ‘Unvânü'l-me‘ârif özeti: "bir eserin kaynakları" belirsizdi -> XIV, 267: ez-Zührî'nin kaynakları arasında (doğrulandı, belirsizlik kaldırıldı).
5. epigraf_ozet: "Me'mûn Coğrafyası'ndan ve Marinos'un eserinden bahseden en eski kaynak" -> Me'mûn eserinden en erken bahseden; Batlamyus'tan sonra Marinos'u anan TEK bilgin (XIV, 25; X, 30–31). "Sezgin'in 'ansiklopedik bilgili' nitelemesi" -> "kayıp eserlerinin adları/alıntıları ansiklopedik bilgi izlenimi verir" (XIV, 208).
6. Mürûc eser özeti: "(I, 244–255), (VIII, 175–177)" gibi Mürûc ciltlerine ait numaralar GAS cildi gibi okunuyordu -> "Mürûc I, ..." diye açıklandı.
7. Tenbîh: "Fustat Tarihi 344/956 hicrî-milâdî uyuşmazlığı" tenkidi silindi (GAS'ta yok; yazarın kendi çıkarımı). "Eser sayısı" tenkidinden "listelerle örtüşmez" cümlesi silindi (GAS'ta yok).

## Eklenen
- K. ‘Uyûnü'l-aḫbâr (XIII, 414: anonim yazarın "Mes‘ûdî'ye ait" andığı başlık; İktibas; OCR belirsiz) — yeni kayıt (eser 45).

## Doğrulananlar
- 14 adımlı rota: her adım ve tarih (305/917 İstar I, 332; 303/915 İstahr+Kambaya, Kirman-Sistan 66, Kürdistan 89, Tikrit 313/925 s.155, Hit 315/927 s.383, Taberistan 324/935 s.336, Bağdat dönüşü, Fustat en geç 344/956 s.48: XIV, 214–215; Harran ~332/943: VII, 157–158; Hazar/Filistin/Antakya/Mısır: I, 333; XI, 390 Tomaschek aktarması) GAS'la uyumlu. Seylan/Çin: I, 332–333 kesin anlatır, XIV, 215 Reinaud görüşünü "kesin kaynaklara dayanmıyor" sayar; madde bunu "tartışmalı" diye işaretler, tenkitte yazılı — doğru. Ölüm: I, 333 "346 değil 345/956", XIV, 207 "345/956 ya da 346" — tenkitte var.
- Eser listesi: I, 334–336 (Ahbâr 17 nüsha, Mürûc, Tenbîh, İsbât, İstizkâr, Zehâ'ir), VI, 204 ek liste (19 + 2 etik), I, 336 imam/Hâricî kitapları, XVII, 123 ile eşleşti; birleştirilmiş/eksik kayıt yok (Uyûn hariç). Nüsha listesi I, 334–335 ile tek tek karşılaştırıldı: tam.
- Örneklenen sayfalar (~45): XIV 22–25, 151–153, 162, 15, 185, 219–221, 259–260, 266–267, 429, 481; X 30–31, 46–48, 72, 86–93, 105, 121, 305, 330; XIII 6, 137–139, 211, 216, 218–219, 231, 242, 322, 327, 414; XV 44–51, 91, 100–101; VII 157–158, 254–255, 269, 276–277; VI 69, 78, 96, 198–204; V 33, 182–183, 208; IV 6, 121; III 24; I 332–340; XVII 123, 241–242; XI 390. Olgusal sapma bulunmadı (yukarıdakiler hariç).
- Kapsam örneklemesi: yalniz-kaynak-atfi/adas işaretli 28 sayfa (20'si X–XV) açıldı (XIII 296, X 167, XIII 414, XV 58, X 96/97, XIV 432, X 153, XIII 371, XIV 498, XV 90, XIV 325, X 566, X 14, X 142, XIV 173, XIV 135, XV 88, XIII 170, XV 71, VII 292, V 133, I 321, XVII 267, VII 412, I 534, II 408, XVI 154): yalnız XIII 414 ('Uyûn) eser olarak eklendi. sayfalar.txt'teki tüm sayfalar kapsam.tsv'de var; dizin sayfaları (IV 6/121/124, VI 76/78/198–203/305, VII 255/276–277/304/313, XIII 6/139/…/414) kapsamda.

## Açık şüpheler
- XV, 88: Quatremère'in Ahbâr eṣ-Ṣîn ve'l-Hind'in Mes‘ûdî'den bir parça olabileceği önerisi (kullanılmadı; müellif Süleymân et-Tâcir tartışması, Mes‘ûdî katkısı değil).
- XIII, 327: İdrîsî'nin kaynağının "korkunç Massudi'nin mucize kitabı" olduğunu belirten aktarma (yazarı belirtilmemiş alıntı; ilişkilere eklenmedi).
- VIII 169 sayfa tayini görüntüye değil ana ajan bildirimine dayanıyor; ‘Uyûnü'l-aḫbâr okunuşu OCR'da belirsiz.
- check.py kalan "isim yok": devam sayfaları (XIV 211–213, VII 242–243), Kânûn adaşı sayfaları, XIV 429/VIII 168–169 işaret bozuklukları — gerekçeli.

## Son sayılar
Eser 45 (İktibas 35, Mevcut 5, Şüpheli 3, Kayıp 2); katkı 26; ilişki 33; nüsha 106; tenkit 24; adaş 6.


## Son kontrol

- Denetçinin açık bıraktığı iki sayfa okundu ve eklendi: XV 88 (Quatremère'in Ahbâru's-Sîn ve'l-Hind'i Mes‘ûdî'ye bağlama önerisi, tenkit) ve XIII 327 (el-İdrîsî'nin 'Massudi'nin mucize kitabı' göndermesi, ilişki).
- VIII 169 sayfa tayini kontrol edildi: VIII'de [168] ve [169] işaretleri yok, pdf 171 boş; beyan pdf 172'de [170] işaretinden önce, yani VIII 169.

## Bilimsel katkı taraması (2026-12-11)

17 cildin tamamında âlimin adının geçtiği ve maddede atıf verilmemiş paragraflar tarandı. Katkı sayısı 26 → 30 (yeni 4), mevcut katkılara ekleme 5, atıf düzeltmesi 0.

Yeni katkılar:
- 27. Erken Dönem Kaynak Kitaplarının Kullanımı ve Güvenilirlik Notları (GAS I, 245–246, 259, 312, 314; XVI, 194, 316–317)
- 28. Kayıp Edebî Eserlerin ve Şiirlerin Mürûc'da Korunması (GAS II, 527, 565, 631; XVI, 40, 234; XVII, 166)
- 29. Edebî ve Tarihî Eleştiri: Medâ'inî–Câhiz Mukayesesi ve Yazar Değerlendirmeleri (GAS I, 330; II, 579; XVII, 13, 87)
- 30. Sonraki Coğrafya, Acâ'ib ve Kozmografya Literatürüne Kaynaklık (GAS XIII, 322; XIV, 267, 311, 498; XV, 70–71, 74–76; XVII, 249)

Notlar: kontrol.txt'teki 5 ve 31 numaralı eserler GAS I, 336'da doğrulandı (OCR yazımı farklı olsa da Isbâtü'l-vaşiyye ve K. ez-Zâhî o sayfada geçiyor), düzeltme gerekmedi. el-Kânûnü'l-Mes‘ûdî (el-Bîrûnî), Sultan Mes‘ûd, el-Kâsım b. Ma‘n el-Mes‘ûdî ve Mes‘ûdî ‘Abdurrahmân adaşları ayıklandı. Mevcut.txt metinleri kısaltılmış olduğundan eklemeler ve yeni katkılar ile mevcut katkılar arasında kısmi örtüşme olasılığı vardır.
