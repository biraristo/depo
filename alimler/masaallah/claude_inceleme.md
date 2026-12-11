# Claude İncelemesi — Mâşâ'allâh

Madde Claude iş hattında (sistem v2, 2026-12-11) hazırlandı: GAS'ın 17 cildi betikle taranıp âlimin geçtiği her sayfa tek dosyada toplandı; eser/nüsha listesi ana maddeden ayrıca çıkarıldı; Sonnet yazar maddeyi kurdu ve her bloğa karar verdi; hesaplanabilen alanlar ve otomatik denetimler betikle üretildi; Opus bağımsız denetçi her iddiayı atıf verilen sayfa metniyle yan yana doğruladı ve kullanılmayan blokları gözden geçirdi.

## Yazar raporu
# Rapor: masaallah (Mâşâ'allâh b. Eşerî)
- Sayılar: eser 47 kayıt (Kayıp 15, İktibas 12, Tercüme 11, Şüpheli 4, Mevcut 3, Reddedilen 2); nüsha 19 (Haiku 17 + Vatikan 317/5 anonim + Escurial 919/3 anonim, ikisi de "ilişki belirsiz" notlu); katkı 22; ilişki 25; tenkit 8; adaş 3; gas_dizin 41. derle: UYARI 0.
- Ana madde: VI 127-129 ve VII 102-108; VI 127'nin ilk satırları Yaʿḳûb b. Ṭârik'e, VII 101-102 başı Nevbaḫt/el-Fezârî/Yaʿḳûb'a ait, veri alınmadı.
- VII liste: 7'den sonra 9 gelir; 8 numara metinde ve sayfa görüntüsünde (pdf 113) yok (tenkitlerde kayıtlı). Haiku'nun fazla çıkardığı "1 (Latince)" vb. ayrı kayıt olarak korundu.
- Latince Mesâ'il dipnotu (VII 108 dn.2) ve Septem claves (Şengin) ayrı kayıt; İbranice ve Latince tutulma tercümeleri ayrı kayıt.
- Adaş: İbn Mâşâ'allâh (X 143-144; XIII 239-240; Mısır enlem tablosu, yüklenmedi), Reşâ b. Nazîf b. Mâşâ'allâh (XVII), Mesleme el-Mecrîṭî karışıklığı (usturlap, nispet notu).
- check.py "isim yok": VI 16 (ad dipnotta, OCR'da okunamıyor; dizin sayfayı gösteriyor), VII 8 (Pingree'nin es-Sizî bağlamı; Mâşâ adı yok, bağlam öncülü olarak anıldı), X 209 (dizin "209 n." Poulle dipnotuna gider; metin B037'de X 210 bloğunda). "işaret yok" satırları: VI 128 ve 129 sayfa işaretleri OCR metninde bulunmuyor; Mâşâ'allâh bölümü pdf 127-129'da, yalnız çapraz göndermeyle sabitlenenler (De scientia motus orbis VI 129) tek sayfa yazıldı, diğerleri VI 127-129 aralığı.
- Okunamayan/kusurlu: VII 108'de "175i" (muhtemelen 175b) nüsha varağı; VI 129 sonu Câbir bölümüne kesilmiş.
- Kapsam: IV 178 ve VI 42 sayfalarında Mâşâ adı yok (alakasız); diğer dizin sayfaları açıldı.
- Yeni şehir: yok (sehirler: Bağdat, Basra; doğum/ölüm yeri GAS'ta yok, rota boş).
- Dizin hedefleri tahmini: ilişki hedef id'lerinden yalnız mevcut klasörler (ebu-maser-el-belhi, el-biruni, yakub-b-tarik, sehl-b-bisr, el-kindi, es-saymeri, ebus-sakr-el-kabisi) kesin; diğerleri üretilmiş slug.


## Bağımsız denetim raporu
# Denetim: masaallah
Tüm düzeltmeler `icerik_z.py` içinde.

## Düzeltmeler (önce → sonra)
- Katkı 13 ve 19: el-Bîrûnî, Seyr sehmeyi's-saʿâde "85, 91" → "91a". 85 numaralı gönderme VI 127'de Yaʿḳûb b. Ṭârik'e ait; Mâşâ'allâh'ın kaynağı VII 58'de 91a.
- Katkı 13: VII 51'deki 24 Hermes yazısı listesine eksik dördüncü grup eklendi ("biri astrolojik hesaplamalar"). Gundel atfı VII 14'teki sayfalarla değiştirildi.
- Katkı 15 ve Stegemann tenkiti: Stegemann'ın sözü yanlış aktarılmıştı. "Mâşâ'allâh öğrencilerine bilgisini inanılmaz göstermeye çalıştı" diye yazılmıştı; aslında Stegemann bu ihtimali reddederek kitapları apokrif sayar (VII 35 dn.). Sezgin'in sorusu VII 33'te değil VII 34'te. VII 32'deki bilgi eklendi: Mâşâ'allâh Dorotheos'u Platon ile Demokrit arasına yerleştirir ve 11 kitabını sayar (4+3+3+1).
- Katkı 17 (Laleli 2122): bölüm adları yanlış çevrilmişti. "talep edilen ve edilmeyen" → et-tâlib ve'l-maṭlûb; "Vâlîs'e yazılan" → "Vâlîs'e göre"; "günlük kayıtlar" → "gezegenlerin günlük konumları". sonraki_etki düzeltildi: VII 41'deki İbn Ebi'r-Ricâl, İbn Hibintâ ve el-Kummî alıntıları Vâlîs'in kendisine ait, Mâşâ'allâh'ın kitabına değil.
- Katkı 18 ihtiyat: "Faṣl fi'l-habâyâ'nın Mâşâ'allâh'a aidiyeti 'belki'" ifadesi GAS'ta yok → "daha incelenmesi gereken metin".
- Katkı 20 sonraki_etki: Poulle'de "ortak fon" enlem yöntemleri için söylenir, boylam çözümü için değil. Düzeltildi. "Etkisinin ana kanıtı" ifadesi GAS'ta yok, çıkarıldı.
- Katkı 3 ve ilmi_şahsiyet ¶4: Zîcü'ş-şâh paragrafı usturlap maddesinden (VI 128) önce geliyor. Atıf VI 129 → VI 127-128 (pdftotext pdf 128 ile kontrol edildi).
- Katkı 6: GAS'ta olmayan yorum cümleleri çıkarıldı, yerine VI 127'deki Pingree bilgisi kondu. Katkı 2, 19 ve 21'deki dayanaksız sonraki_etki cümleleri değiştirildi. Katkı 11: "Footnote" → "dipnot".
- İlişki ebu-ali-el-hayyat: "Kaynak olarak kullanan" → "Öğrencisi". VII 120'de "Mâṣâ'allâh'ın öğrencisiydi" deniyor.
- İlişki sehl-b-bisr: VII 125 eklendi ("ağırlıklı olarak Mâşâ'allâh ve Dorotheos'u esas alır").
- İlişki umer-b-el-ferruhan ve Özgünlük tenkiti: "Pehlevice yazanların halefi" nitelemesi yalnız el-Bîrûnî'nindir; Ebû Maʿşer'in sözü ayrıldı.
- İlişki el-ʿİmrânî: GAS VII 164 → VII 164-166 (metin VII 164 bloğunun devamında; işaret OCR'da yok).

## Eklenenler
- Eserler: K. el-Emṭâr ve'r-riyâḥ (Kayıp; Vatikan Barb. Or. 46 Arapça açıklama fragmanı), Epistola in pluviis et ventis (Tercüme), Mesâʾil (meteoroloji-astroloji; Mevcut; Leningrad B 70 ve B 150/12). Kaynak VII 324 no. 1-2. Bunlar ana madde listesinde vardı, eserlere yazılmamıştı.
- Katkı 14: VII 14'teki Mâşâ'allâh indeksi eklendi (Hermes 24, Platon 5, Dorotheos 11, Aristoteles 10, Antiochos 7, Valens 10, Erasistratos 11) ve Sezgin'in çekinceleri.
- Biyografi: VII 32'de "birçok Abbasî halifesinin astroloğu" olarak anılıyor; Ebû ʿAlî el-Hayyâṭ onun öğrencisi (VII 120).
- Eser K. el-Mevâlid: Tahran Dânişgâh 950 Farsça eserle olası ilişkisi (VII 104).
- Eser K. el-Kırânât: VII 164'teki derlemede vr. 214 vd. özetler ve en-Nâşirî derlemesi (VII 25).

## Eşleştirme (VI 127-129, VII 102-108, VII 324)
VI no. 1-2 ve Hâşimî bâbı; VII no. 1-21 (8 numara metinde yok), Latince/İbranice tercümeler, Mefâtîh, İbnü'n-Nedîm listesi, Nümûzâr, Septem claves, Mesâʾil dipnotu: hepsi kayıtlı. Eksik olan yalnız VII 324 no. 1-2'ydi; eklendi.

## Açık şüpheler
- VI 128-129 sayfa sınırı: pdftotext'te işaret yok. Usturlap VI 128 (VI 227 göndermesi), De scientia ve Hâşimî VI 129 (VII 324 göndermesi). VI 117'deki "Mâşâ'allâh s. 129" kozmoloji göndermesi metindeki yerle tam örtüşmüyor.
- VII 108 "175i" varak numarası okunamıyor (175b olabilir). K. ed-Düvel İbn Ṭâvûs 162 / 162b, OCR belirsiz.
- Biyografi ¶3'teki VI 16 isim listesi dipnotta; OCR'da okunamıyor, doğrulanamadı.

## Son sayılar
Eser 50 (Kayıp 16, Tercüme 12, İktibas 12, Mevcut 4, Şüpheli 4, Reddedilen 2); nüsha 22; katkı 22; ilişki 25; tenkit 8; adaş 3.


## Son otomatik kontrol
# Otomatik kontrol: masaallah

## Uyarılar (0)



