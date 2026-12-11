# Claude İncelemesi — Sa‘leb

Madde Claude iş hattında yazıldı: GAS'ın 17 cildi taranarak bir yazar ajan maddeyi kurdu, ondan bağımsız bir denetçi ajan her iddiayı atıf verilen sayfada doğruladı, ana ajan otomatik atıf denetimiyle son kontrolü yaptı (2026-12-11).


## Yazar raporu

Çıktılar: ~/yaz/saleb.json, ~/yaz/saleb.md, ~/is/saleb/kapsam.tsv; modüller slb_a..slb_d.py, build_slb.py.
Sayımlar: 44 eser (9 Mevcut, 25 Kayıp, 8 İktibas, 2 Şüpheli); 8 katkı; 21 ilişki; 58 nüsha; 9 tenkit. check.py: 273 sayfa atfı, 0 sorun.
Taranan ciltler: I, II, VII, VIII, IX, XVI, XVII (isabetli); III-VI, X-XII, XIV: isabet yok; XIII, XV: yalnız adaş/ilgisiz.
Sorunlu sayfalar: VIII orijinal s. 273 (Sa‘leb ilavesi) metinde yok, Türkçe PDF s. 266 boş; IX 151 işareti yok; XVI dizinindeki 17 n., 19, 126, 303 n., 319'da OCR'da ad yok.
Belirsizlikler / sınırlar:
- Faşîh için 35 şerh/devam ve 7 nazım kaydı ayrı eser kaydı olarak değil, yalnız Faşîh kaydında özetle anıldı; bunların bir kısmı başka âlimlerin eseridir.
- Kanonik hedef olmayan ilişki id'leri (ibnul-arabi, el-esrem, ibn-miksem, el-hamid, harun-b-el-haik, ibn-keysan, ali-b-hamza-el-basri, ibnul-mutez) önerilmiş slug'lardır; ilk_100 listesinde yoktur ya da doğrulanmadı.
- II ve XVI'daki birçok divân sayfası kapsam.tsv'de "yalniz-kaynak-atfi" olarak işaretlendi; bu sayfalar ayrıntılı gözden geçirilmedi, ek divân şerhleri tek toplu kayıtta (el-A‘şâ vb.) özetlendi.
- Bazı eser durumları (Kayıp) GAS'ın yazma bildirmemesine dayanır; GAS'ın açıkça "kayıp" dediği yerler ayrıca teyit edilmedi.
- II 104 (Kavâ‘id–Bedî‘ karşılaştırması), VIII 124 ve IX 22 tam metin olarak yeniden okunmadı.


## Bağımsız denetim raporu


Değişen dosyalar: ~/yaz/slb_a.py, slb_b.py, slb_c.py, slb_d.py, build_slb.py (_EXTRA'ya ibnul-arabi, muhammed-b-habib, es-simsati eklendi); kapsam.tsv (7 sayfa yalniz-kaynak-atfi -> kullanildi). Çıktı: ~/yaz/saleb.json, saleb.md. slb_z.py kullanılmadı.

## Düzeltmeler (önce -> sonra, sayfa)
1. "en-Nâbiga el-Ca‘dî Dîvânı (Sa‘leb düzenlemesi)" (Lyall, London Or. 6771/2, Enbârî okuması) -> ‘Âmir b. et-Tufeyl divânına ait kayıt; Nâbiga el-Ca‘dî'de yalnız düzenleyenler arasında anılır. II 245; 246. İlişki ibnul-enbari de buna göre düzeltildi.
2. Mecâlis: "Sezgin filolojik tartışmaları en iyi bu eser sayesinde ..." atfı VIII 147 -> IX 152 n. 1; Mecâlis'in doksografik kısmının basıldığı IX 25 eklendi.
3. Faşîh "daha eski kitabın yeniden tertibi (İbn Hallikân)" VIII 141-144 -> VIII 123-124, el-Ferrâ'nın K. el-Behîy'i bağlamında; er-Rakkî intihal iddiası VIII 141 (Sezgin yalnız aktarır).
4. Tenkit "Ebû ‘Amr eş-Şeybânî ... dizinde sehven" -> İbnü'n-Nedîm'de sehven (VIII 121-122); Keşfü'z-zunûn el-Müberred atfı (VIII 142).
5. K. el-Yâkûte tenkiti: "Sezgin araştırılmalı der" -> el-Bistâmî/Hamza/Yâkût zinciri, GAS değerlendirmez (VIII 200; 199 işareti OCR'da yok).
6. İbnü'n-Nedîm'in İbn Mukle kopyası atfı VIII 141 -> I 386; VIII 146.
7. "Edebî-tarihsel çalışma": "Zübeydî'nin kaynağı / Merâtib'de kullanıldı" silindi; kitabın et-Târîhî tarafından el-Müberred'in Tabakât'ıyla anıldığı (IX 14-16), Zübeydî'nin et-Târîhî'den aktardığı, Merâtib'in ayrı eser olduğu yazıldı.
8. Zuheyr şerhi nüshası "Mekke Şeyhu'l-İslâm" -> Medine ‘Ârif Hikmet edeb 279 (IX 266); Tahran Millî, Meşhed Rızâ edeb 432, 433 eklendi (II 120).
9. ‘Urve b. Hizâm divânı İktibas -> Mevcut; 6 yazma ve neşirler eklendi (II 263, 265).
10. "Thaʿlab" (GAS'ta yok) silindi; "Yunan felsefesinden bağımsız" -> "muhtemelen Aristo'dan etkilenmemiş görünür" (II 104); "Kavâ‘id geleneği Merzübânî'ye bağlı" -> Schiaparelli başlığı (XVI 39); "Weil ... savunmadığını belirtir" Sezgin cümlesi olarak yeniden yazıldı; İbnü'l-A‘râbî "Nevâdir çoğunlukla Sa‘leb rivayetiyle" -> "en çok anılan rivayet Sa‘leb'in" (XVI 300); İbn Dürüsteveyh "Faşîh'i düzeltmiş" -> Taşhîhu'l-Faşîh şerhi + Sa‘leb'e reddiye (VIII 108; IX 97, 141); el-Ahfeş VIII 174-175 -> 174; Nıftaveyh VIII 150 -> 149-150; "kesin ölüm yeri" -> "Ölüm yeri belirtilmiyor"; "hatalı rivayet eleştirileri" -> "sözde hatalar" (XVI 307); "Sezgin onu önemli edebiyat eleştirmeni sayar" (dayanaksız) silindi; İbnü'l-Mu‘tez'i "bilmemiştir" (dayanaksız) silindi; İbn Sa‘leb tefsir atfı VIII 147 -> 147-148; el-Hâtimî notundan dayanaksız ayrıntılar silindi; "Sa‘lebe/es-Se‘âlibî" adaşı (I 330, dayanaksız) -> es-Sa‘lebî (I 12).
11. Me‘ânî'l-Kur'ân: "Tavassut ... (kayıp)" -> Tavassut İbn Dürüsteveyh'in eseri (VIII 108).
12. Statü ifadesi: GAS yazma bildirmeyen/kayıp demeyen adı-bilinen eserlerin özetine "Yalnız adı bilinir; GAS yazma bildirmez ve ‘kayıp' demez" yazıldı (28 kayıt). Statü alanı korundu (Kayıp = yazma bilinmiyor).
13. Cilt matrisi/dizin: VII 354, 369 ve I 188, 330 sayfaları silindi (doğrulanmadı); II 195, 395, XVI 306, 303, 319 atıfları (sayfada Sa‘leb adı yok) daraltıldı.

## Eklemeler
- Eser kayıtları 44 -> 65: Âmir b. Tufeyl, Nâbiga el-Ca‘dî (liste), A‘şâ Meymûn, A‘şâ Hirmâz/Mâzin (eski birleşik kayıt bölündü), Nâbiga ez-Zübyânî, Şenferâ, Müseyyeb, Selâme, Tufeyl el-Ğanevî, Ma‘n b. Evs, Hassân (Şüpheli), ‘Adî b. er-Rikâ' (Şüpheli), Tırımmâh, er-Râ‘î en-Nümeyrî (İktibas), İbnü'd-Dümeyne (Mevcut), Zürrumme, İbrâhîm es-Sûlî, Râfi‘ b. Hüreym, Ka‘b şerhi (Reddedilen), K. fi'l-Maksûr ve'l-memdûd (İktibas, IX 246), İbnü'l-A‘râbî Nevâdir Sa‘leb rivayeti (Mevcut parçalar, XVI 299-301), K. el-Mudâhal ve K. el-Muvaşşah (Şüpheli, VIII 155-156). Faşîh ek şerhleri, Eddâd/Eymân (IX 315), İstihrâc el-elfâz (VIII 14), Garîb el-Kur'ân/İhtilâf notları (Sbath numaraları) eklendi.
- Katkı 8 -> 18 ayrı katkı (Kûfe temsilciliği, Basra-Kûfe kaydı, ders kitapları, sarf, Faşîh, lahn, Mecâlis, lügat monografileri, garîb, Kur'an filolojisi, Kavâ‘id, divân genel, Zuheyr/Lâmiyye şerhleri, şiir derlemeleri, İbnü'l-A‘râbî rivayeti, tabakât, öğrenci ağı, envâ).
- İlişki 21 -> 28 (Muhammed b. Habîb, eş-Şimşâtî, İbnü'l-Kûfî, el-Münzirî, el-Yezîdî, el-Bâhilî, Ebû Bekr es-Sûlî). Tenkit 9 -> 11 (Faşîh/Behîy; Zuheyr yazma yeri).
- Nüsha dağılımı yeniden yazıldı (Medine, Londra, İran, Kahire eklendi).

## Kanonik slug karşılaştırması (ilk_100_alim.json)
Kanonik: ibnul-arabi, ibnul-enbari, el-ferra, el-merzubani, ibnu-n-nedim, ebu-umer-ez-zahid, niftaveyh, el-ahfes-el-asgar, ibn-durusteveyh, ibn-haleveyh, ibnus-sikkit, el-muberred, ez-zeccac, ez-zeccaci, muhammed-b-habib, es-simsati. Listede yok (uydurma kebab-case bırakıldı): el-esrem, ibn-miksem, el-hamid, harun-b-el-haik, ibn-keysan, ali-b-hamza-el-basri, ibnul-mutez, ibnul-kufi, el-munziri, el-yezidi, el-bahili, ebu-bekr-es-suli. Yazarın "ibnul-arabi kanonik olmayabilir" kaygısı yersizdi.

## Açık şüpheler
- check.py son durum: 4 "isim yok" satırı, hepsi OCR yazımı: XVI 358 (Sazleb, Şimşâṭî) ve I 566 (Aḥmed b. Yaḥyâ b. Zeyd); sayfalar elle açılıp doğrulandı.
- VIII 273 "boş sayfa" iddiası sayfa görüntüsünden doğrulanmadı.
- IX 151 işareti OCR'da yok; metin 150 ve 152 ile atıflandı. II 264, VIII 199 aynı durumda.
- Hassân, ‘Adî b. er-Rikâ', Mudâhal, Muvaşşah statüleri GAS'ın çekingen ifadesine göre Şüpheli.
- XVI 349 "el-Ebyât li Sa‘leb" kaynak listesi girdisinin Ebyâtü's-sâ'ire ile aynı eser olup olmadığı belirsiz (kayıtta belirtildi).
- XVI 56 (İbn Tabâtabâ eleştirisi) metni açılıp doğrulanmadığı için kullanılmadı.
- Kapsam örneklemesi: ~120 sayfa (II ~25, VIII ~45, IX ~25, XVI ~25, XVII 7, I, VII) açıldı; kapsam.tsv'de listede olmayıp kullanılan bazı sayfalar (II 112, 134 vb.) satır olarak eklenmedi.

## Son sayılar
Eser 65 (Mevcut 13, Kayıp 33, İktibas 12, Şüpheli 6, Reddedilen 1); katkı 18; ilişki 28; nüsha 73; tenkit 11; check.py 459 sayfa, 4 sorun (OCR).


## Son kontrol

- Denetçinin kullanmadığı XVI 56 okundu ve eklendi: İbn Tabâtabâ'nın, Sa‘leb'in şiiri yarım dizeler üzerinden ele almasına karşı tam dize ölçütünü koyması (katkı 11).
- VIII 273: Türkçe baskıda [273] işareti yok, pdf 266 boş; bu sayfadaki Sa‘leb ilavesi basılı nüshadan tamamlanmalı.
