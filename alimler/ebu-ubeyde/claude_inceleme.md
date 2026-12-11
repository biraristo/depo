# Claude İncelemesi — Ebû ‘Ubeyde

Madde Claude iş hattında yazıldı: GAS'ın 17 cildi taranarak bir yazar ajan maddeyi kurdu, ondan bağımsız bir denetçi ajan her iddiayı atıf verilen sayfada doğruladı, ana ajan otomatik atıf denetimiyle son kontrolü yaptı (2026-12-11).


## Yazar raporu


Üretilen dosyalar: ~/yaz/ebu-ubeyde.json, ~/yaz/ebu-ubeyde.md, ~/yaz/ubd_a.py, ubd_b.py, ubd_c.py, ubd_d.py, ubd_e.py, ~/yaz/build_ubd.py, ~/is/ebu-ubeyde/kapsam.tsv (ubd_z.py/KOD_z.py kullanılmadı).

## Sayılar
- Eser kaydı: 132 (Mevcut 6, İktibas 29, Kayıp 89, Şüpheli 5, Reddedilen 3). Kayıp sayısının 20 kadarı XVI, 273–274'teki okunamayan antoloji listesinden (yalnız XVII başlık dizini).
- Katkı: 32; ilişki: 42; yazma künyesi: 23 (13 şehir); tenkit: 16; kuramsal kopuş: 5.
- kapsam.tsv: 358 (cilt, sayfa) satırı: kullanıldı 212, yalnız-kaynak-atfı 132, dizin 11, adaş 3.

## Taranan ciltler
I, II, III, VI, VII, VIII, IX, XIV, XV, XVI, XVII metin isabeti; IV yalnız dizin girdisi (341: Ebû Hanîfe'nin kaynakları). V, X–XIII isabet yok. Ad OCR varyantları ('Ebû ʿbeyde', satır sonu bölünmesi, 'Ebû ʿUbeyda') hizalı normalizasyonla yakalandı (h2.py). 'Ebû ʿUbeyd' (Kâsım b. Sellâm) hariç tutuldu.

## Boş / sorunlu sayfalar
- XVI, 273 sonu–274 başı (Türkçe s. 247, pdf 271): taranmamış boş sayfa. Antolojiler 1–14. maddeleri okunamadı; başlıklar XVII dizininden. Basılı nüshadan okunmalı.
- Sayfa işareti eksik: VIII 12–13, 15, 28, 266–268; IX 11, 188; XVI 274. Bilgiler cilt dizini ve çapraz atıfla yerleştirildi.
- VIII, 67 sayfa başı Kutrub'un liste devamıdır; Ebû ‘Ubeyde maddesi 'EBÛ ʿUBEYDE' başlığından başlar.
- XVII dizin/kaynakça sayfaları işaretsiz (kuyruk); bu sayfalar 'XVII, dizin' olarak anıldı.
- check.py: kalan 34 'işaret yok' satırı yukarıdaki işaretsiz sayfalardan kaynaklanır; 'isim yok' sıfır.

## Belirsizlikler
- Ölüm yılı GAS'ta tutarsız (207–213, 208, 210, 212, '210/829'); doğum yılı iki yerde baskı hatası. Tenkitlerde.
- XVII, 84–85 'Ebû ʿbeyde'nin yazılarından seçme' Reyhânî bağlamıdır; adaş/atıf belirsizliği olarak ele alındı.
- K. el-Envâ’/Esvâku'l-‘arab ve K. eş-Şi‘r ve'ş-şu‘arâ' durumu GAS içinde çelişkili/varsayımsaldır.
- II, 131–613 şair maddelerindeki yüzlerce Nekâ’id/Mecâz sayfa atfı yalnız-kaynak-atfı sayıldı; bunların büyük kısmı ayrı satırlarla incelenmedi, yalnız bağlam penceresiyle taranmıştır.
- Kayıp eser kayıtlarının bir kısmı (özellikle XVI, 147–150) GAS'ta yalnız başlık ve kaynak künyesiyle verildiğinden özetleri kısadır.
- Bazı relations hedefleri ilk 100 listede olmadığı için uydurma kebab-id'dir (örn. el-esrem, demaz, et-taberi).


## Bağımsız denetim raporu


## Doğrulananlar
- XVI, 273–274: pdf 271 (Türkçe s. 247) görüntüde tamamen boş; 270'in sonu (Ebü'l-Minhâl bitişi, "EBÛ ‘UBEYDE" girişi ve ilk paragraf) ile 272'nin başı (Halep'te bir kütüphanede..., 15. K. en-Nevâkih, Çeşitli hususlar 1–3) görüntüde okunur. Boş-tarama tespiti doğru. Metindeki "1–14. maddeler" boşluğu bu sayfadadır.
- Sayfa örneklemesi (>25 sayfa açıldı): II 174, 256, 267, 286, 310, 445, 457, 459, 512, 148 (+ ~100 II "yalniz-kaynak-atfi" sayfasının Ebû ‘Ubeyde bağlamları taranarak), VIII 23, 38, 56, 57, 67–71, 127, 156, 208, IX 48, 65–66, 71, I 211, 307, III 345, 363–364, VII 343, XV 5, XVI 25, 141, 142, 145, 151, 152, 270, IV 341.
- Ebû ‘Ubeyd el-Kâsım karışması: III 364, VIII 156, VIII 208, IX 71, XVI 152, I 211 adaş uyarısındaki tüm iddialar sayfasında doğrulandı; eser ve katkılarda Ebû ‘Ubeyd'e ait bir eser/katkı yok (VIII 84–86, 85 atıfları yalnız "Ebû ‘Ubeyd'in aynı adlı eserinde kısmen korunmuş" çapraz atfıdır).
- "Kayıp" örneklemesi: GAS VIII 68–71'de başlıkların çoğu yalnızca "İbnü'n-Nedîm/el-Kıftî'ye göre" der; "kayıp" kelimesi geçmez. III 364 ise hayvan monograflarından yalnız K. el-Hayl'ın ulaştığını açıkça söyler (K. el-Hayevân, el-İbil, el-Hamâm, el-Hayyât, el-‘Akârib, el-Bâzî için "kayıp" doğrulanır). Başlık-yalnız kayıtlar "ulaşan nüshası bildirilmiyor" anlamında Kayıp bırakıldı.

## Düzeltmeler
1. biyografi/ilişkiler: "el-Asma‘î'ye karşı bilinen bir düşmanlığı vardır (II, 174; VIII, 127)". Önce: VIII 127'nin sayfası da kanıt gösteriliyordu. Sonra: düşmanlık yalnız II, 174'e dayandırıldı (Sezgin: "bilinen düşmanlığından dolayı... hiçbir rivayette bulunmadı"); VIII 127'de İbnü'l-A‘râbî'nin ikisine antipatisi ayrı cümle olarak verildi.
2. katkı "el-Asma‘î ile Rekabet" ve ilişki kaydı: "el-Mütelemmis'i ondan rivayet etmemiştir" / "birbirlerinden rivayet etmemeleri" (II, 174'te yok; metin "buna ilişkin hiçbir rivayette bulunmadı" der, "buna" = el-Esrem'in düzenlemesindeki el-Asma‘î incelemesi). Sonra: GAS'taki ifadeye sadık yeniden yazıldı.
3. biyografi: "Şiir malzemesinin büyük kısmını el-Ahfeş el-Ekber'den aldığı (XVI, 270; IX, 48)". Sonra: XVI, 270 el-Ahfeş'in şiirine dair en fazla malzemeyi Ebû ‘Ubeyde'nin rivayet ettiğini söyler (yön ters okunmuştu); IX, 48 Kur'an'ı ondan dinleyenler arasında anar. Cümle ve ilişki kaydı düzeltildi.
4. Eserler 104–115 (XVI, 273 dîvân başlıkları) ve 116 (Eş‘âr el-kabâ’il): "(Ebû ‘Ubeyde'nin inceleme yazısı)", "Dîvân Neşri" ve "Kayıp" ifadeleri GAS metninde okunamayan sayfaya dayanıyordu (sayfa boş). Sonra: ad "(Ebû ‘Ubeyde)", alan "Antoloji / Dîvân (tür doğrulanamadı)", statü Şüpheli (geçici), açıklama "yalnız XVII dizininden, tür ve statü doğrulanamadı". Katkı "Dîvân Neşirleri" ve one_cikan/epigraf metinleri aynı ihtiyatla yeniden yazıldı; "XVI, 274" alanı "Antoloji / Çeşitli (tür doğrulanamadı)" yapıldı.
5. K. ed-Defâ’in (117) ile K. el-Karâ’in (?) (127) birleştirildi: XVI 274 (görüntü 272) "belki de K. ed-Defâ’in" der, XVII dizini aynı sayfaya gönderir; tek kayıt. Eser sayısı 132 → 131.

## Eklenenler
- II, 310 (el-Hırnık maddesi): Sezgin, Ebû ‘Ubeyde'nin de onun yaşamı ve şiirleriyle ilgilendiğini "anlaşılıyor" biçiminde bildirir (Hizâne II 307; Kâlî Emâlî II 158, 169). "Dîvân Neşirleri" katkısına eklendi (gas listesi güncellendi). XVI 270 (rivayetler, Dîvân Hırnık incelemesi II, 310 çapraz atfı) ile uyumlu.
- II, 512: İbrâhîm b. Dâha, Ebû ‘Ubeyde'nin öğrencisi (Câhız, Hayevân III 402): öğrenci listesine eklendi.
- Tarama sonucu: II 131–613 şair maddelerinde Ebû ‘Ubeyde'nin kendi bilgisini taşıyan diğer sayfalar (II 256, 267, 286, 457, 459, 41) zaten kullanılmıştı; kalan "yalniz-kaynak-atfi" sayfaları yalnız Nekâ’id/Mecâz sayfa atfı ve râvi anışıdır (II 445: İbn Habîb'in kaynaklarından biri Ebû ‘Ubeyde; İbn Habîb maddesine ait, katkı değil). 

## Açık şüpheler
- XVI 273–274: 1–14. maddeler okunamıyor; 104–129 arası kayıtların türü ve statüsü basılı nüshadan doğrulanmalı. K. el-Ahkâm, el-Hammâlîn, el-Hurrât, el-Mevâlî, en-Nevâşiz, Men şukira... yalnız XVII dizininden.
- Başlık-yalnız Kayıp kayıtlarda GAS "kayıp" demez; statü "ulaşan nüsha bildirilmiyor" anlamındadır.
- II 148, 400 (Ebû ‘Ubeyde bir râvi/şerh zincirinde) kullanılmadı: kendi bilgisi yok.

## Son sayılar
Eser 131 (Mevcut 6, İktibas 29, Kayıp 75, Şüpheli 18, Reddedilen 3); katkı 32; ilişki 42; nüsha kaydı 23; tenkit 16. check.py: "isim yok" yalnız IV 341 (başlık büyük harfle "EBU ʿUBEYDE", sorun yok); "işaret yok" satırları işaretsiz sayfalardan.


## Son kontrol

- Derleme ve atıf denetimi yeniden çalıştırıldı; kalan uyarılar sayfa işareti eksikliği ve IV 341'deki büyük harfli başlıktır.
- XVI 273–274 (pdf 271) boş taranmış sayfa; buradaki 1–14. maddeler basılı nüshadan tamamlanmalı, ilgili kayıtlar geçici olarak 'Şüpheli'.
