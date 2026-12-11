# Claude İncelemesi — İbnü'z-Zerkâlî

Madde Claude iş hattında (sistem v2, 2026-12-11) hazırlandı: GAS'ın 17 cildi betikle taranıp âlimin geçtiği her sayfa tek dosyada toplandı; eser/nüsha listesi ana maddeden ayrıca çıkarıldı; Sonnet yazar maddeyi kurdu ve her bloğa karar verdi; hesaplanabilen alanlar ve otomatik denetimler betikle üretildi; Opus bağımsız denetçi her iddiayı atıf verilen sayfa metniyle yan yana doğruladı ve kullanılmayan blokları gözden geçirdi.

## Yazar raporu
# Rapor: ibnuz-zerkali (İbnü'z-Zerkâlî)
- Ana bölüm GAS XIII, 309–311 (Toledo Tabloları); ayrı biyografik madde yok. Okunan blok: B001–B051 tam, ek sayfalar V 187–188, VI 21–22, 62, X 162–163, 166, 225, XIII 365–368, 378.
- Sayılar: katkı 18, eser 8, ilişki 19, tenkit 9, adaş 1, gas_dizin 35; derle UYARI 0.
- Eserler: eserler_ham.json yoktu; bloklardan çıkarıldı. Toledo Tabloları (Arapça kayıp, Latince tercüme), koordinat cetveli, el-Kânûn, Ammonios Kânûn ıslahı (Münih 853, tek nüsha), şafîha, almanak, 400 gözlemli kitap (şüpheli), diğer tercümeler.
- V 187–188'deki İslâh eseri Ammonios maddesinde geçer; ıslah ez-Zerkâlî'ye, tabloların aslı Ammonios'a bağlıdır (GAS açıkça ayırmaz).
- Tutarsızlıklar GAS'ta: ölüm 480/1087, 493/1099, 5. yy sonu; Güneş apojesi 279 yılda 1° (VI 27) ve 299 yıl (VI 43), Toomer düzeltmesi 12,9″.
- Adaş: ʿAbdurraḥmân b. Aḥmed ez-Zerkâlî (VIII 64) ayıklandı.
- check.py kalan 'isim yok': VI 61 (B015 bloğu 61–63; ad 62'de geçer) ve XI/VI'daki blok-aralığı kaynaklı satırlar; gerçek sorun değil.
- Yeni şehir: yok (Kurtuba, Tuleytula, Basra sözlükte). Kurtuba doğum yeri GAS'ta 'muhtemelen'.
- Dizin sayfası olup açılan: X 166 n. (çapraz atıf, ad geçmez), X 225 n.; okunamayan sayfa yok.


## Bağımsız denetim raporu
# Denetim: ibnuz-zerkali (Opus)
Tüm düzeltmeler icerik_z.py'de. dogrula_01–05 ve atlanan tam okundu; VI 26, VI 40, XI 114 g.py ile açıldı.
## Düzeltmeler (önce → sonra)
- Katkı 3 metin: "Toledo 4 1/10 saat (61°30′) ile Arin'den 90° uzakta" (yanlış) → Toledo Arin'den 4 1/10 saat (61°30′); Arin batıdan 90°; dolayısıyla Toledo sıfır meridyeninden 28°30′ (X 163). Dayanak X 163 n.2 → X 164 n.2 (Latince alıntı).
- Katkı 5: metin kaynağı VI 27 → VI 26–27; dayanak/öncüldeki usturlap (Reinaud, Sezgin–Neubauer, Bîrûnî projeksiyonu) bulaşması silindi, VI 26 ve VI 44 n.2 ile değiştirildi. İhtiyat "hangi değer açıklanmaz" → VI 27 n.: 299 yıl eski değer, Toomer düzeltmesi 279 yıl/12,09″ (VI 44 n.1 '12.9″'); Hartner DSB değeri baskı hatası.
- Tenkit "Güneş apojesi" ve kopuş[1] aynı doğrultuda düzeltildi.
- Katkı 7: "Erasmus Reinhold, Kepler" → VI 54'teki liste (Regiomontanus, Kopernik, Erasmus Reinhold; Kepler bu listede yok); sahte "VI 1955" atfına yol açan ifade düzeltildi (VI 45 n.1).
- Katkı 8 öncül: Ammonios'un "matematiğin dört bölümü" (ilgisiz) → yalnız ıslah bilgisi (V 187).
- Katkı 9: öncül/sonraki etkideki Marsilya–Libros del Saber–Rudolfin–Zacuto bulaşması silindi; yerine V 187 Ammonios tanıtımı, V 189 n. Kennedy; ihtiyata almanak ilişkisi notu.
- Katkı 10: "özellikle Toledo Tabloları'ndan yararlandı" (V 53'te yok) → "Batı Arap kaynaklarından yararlandı".
- Katkı 2: ihtiyat XIII 311 → XIII 310 (65 koordinat/Meʾmûn örtüşmesi 310'da); sonraki etkiye atıf eklendi (X 211–212; XI 122). Tenkit "Koordinatların özgünlüğü" ve kopuş[5] atfı da 310'a.
- Kopuş[2] modern: 51°30′ Toledolu astronomların ölçüsü, gerçeğe 3° hatayla yakın (X 162).
- Biyografi¶2: Marsilya 1139–1148 bilgisi VI 41 → VI 40–41. İlmî şahsiyet¶3: XI 23–24 → XI 23.
## Eser envanteri
8 eser bloklarla karşılaştırıldı; GAS'ta adı geçen başka ez-Zerkâlî eseri bulunmadı (X 167 n.1 Almanach perpetuum 1307 Tortosa yıllığıdır, ez-Zerkâlî'ye ait değil). Eser 6 (almanak) özetine eser 4 (Ammonios ıslahı, Kennedy: almanak; Latince "Canones … Almanach") ile olası özdeşlik notu eklendi. Eser 3 özetindeki "Kepler Kânûn'u kaynak gösterir" ifadesi XI 122'ye uygun hale getirildi.
## Atlanan bloklar
B008–B051 okundu; ez-Zerkâlî'ye ait kullanılmamış bilgi yok (adaş, dizin, kaynakça ve ilgisiz sayfalar).
## Açık şüpheler
- İlişki said-b-ahmed-el-endelusi kategori "aile-ogrenci": GAS'ta ortak çalışma/çağdaş; uygun enum bulunamadığı için değiştirilmedi.
- check.py 'isim yok' VI 61 ve 'işaret yok' X 218: blok aralığı kaynaklı (yazar raporu), gerçek atıf sorunu değil.
- Ölüm tarihi (480/1087, 493/1099, 5./11. yy sonu) GAS'ta tutarsız; tenkitte duruyor.
## Son sayılar
eser 8 | nüsha 1 | katkı 18 | ilişki 19 | tenkit 9 | adaş 1 | gas_dizin 35


## Son otomatik kontrol
# Otomatik kontrol: ibnuz-zerkali

## Uyarılar (0)



