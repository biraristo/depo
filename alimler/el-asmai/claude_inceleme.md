# Claude İncelemesi — el-Asma‘î

Madde Claude iş hattında yazıldı: GAS'ın 17 cildi taranarak bir yazar ajan maddeyi kurdu, ondan bağımsız bir denetçi ajan her iddiayı atıf verilen sayfada doğruladı, ana ajan otomatik atıf denetimiyle son kontrolü yaptı (2026-12-10).


## Yazar raporu


Üretilen: ~/yaz/el-asmai.json, ~/yaz/el-asmai.md, ~/is/el-asmai/kapsam.tsv. Modüller: ~/yaz/asm_a.py, asm_b.py, asm_c.py, asm_d.py, build_asm.py.

## Sayımlar
- Eser kaydı: 110 (Mevcut 25, Kayıp 57, İktibas 19, Şüpheli 7, Reddedilen 2). Bunların 46'sı XVI, 275–276 listesindeki dîvân düzenlemeleri (şair başına ayrı kayıt) ve ayrıca Eş‘âru's-sitte, Hüzeyl ve Şenferâ rivayetleri.
- Katkı: 34. İlişki: 38 (16'sı ilk_100_alim.json'daki kanonik id, 22'si türetilmiş slug). Yazma kaydı: 168 satır (nushalar listelerinin toplamı). Tenkit: 14.
- Tarama: I–IV, VI–XVII (V ve XII'de eşleşme yok); X, XI, XIII isabetleri gürültü (alakasız).
- Kapsam tablosu: 476 satır (kullanıldı 142, yalnız-kaynak-atfı 263, dizin 46, alakasız 19, adaş 6).

## Boş/sorunlu sayfalar (check.py'de ‘işaret yok’)
Metin boş değil, sayfa işareti Türkçe metinde eksik/düzensiz: VIII 12, 13, 52, 260, 266–268; XVI 274; II 320, 396; VIII 44. Sayfalar komşu işaretler ve satır içi ‘[268 ]’, ‘S. 73/75/76’ ipuçlarıyla kuruldu. XVI 409 da işaretsizdir. ‘isim yok’: XIV 437 (çağdaş adaş, dizin kaydı; OCR yazımı farklı) ve VIII 45. Harvest sayfa numaralarında küçük kayma var (örn. I 161 = gerçek 162).

## Belirsiz noktalar / ihtiyatlı seçimler
- Ölüm tarihi iki biçimde (213/828 ve 216/831); karar verilmedi, ikisi de verildi.
- XVI, 275–276 listesindeki şairlerden GAS'ın açıkça ‘günümüze ulaştı’ demediği tüm dîvân düzenlemeleri ihtiyaten ‘Kayıp’ kaydedildi ve nüshası ‘GAS'ta belirtilmiyor’ yazıldı; bu, ‘kayıp’ iddiası değil ‘GAS'ta nüsha yok’ anlamındadır. İbn Ahmer'in GAS II sayfası doğrulanmadı (yalnız XVI, 275–276 verildi).
- K. el-Eddâd (Şüpheli), K. en-Nebât (Şüpheli: Silberberg'in görüşü Sezgin'den aktarıldı), Nihâyetü'l-ereb (Reddedilen), K. en-Nahl (Reddedilen).
- Kapsam tablosunda ‘yalnız-kaynak-atfı’ satırları (özellikle II'deki şair maddeleri) toplu sınıflandırıldı; el-Asma‘î'nin dîvân düzenlemesi olarak bildirilen sayfalar eser kayıtlarında ayrıca kullanılmıştır.
- Kanonik olmayan ilişki slug'ları türetildi (el-halil-b-ahmed, hammad-er-raviye, er-riyasi, es-sukkeri, ibn-side, yakut vb.).
- Nusha dağılımı yalnız nushalar alanındaki satırlardan otomatik sayıldı.
- Çelişkiler ve atıf hataları tenkitlerde; adaşlar adas_uyarisi'nde.


## Bağımsız denetim raporu


Yöntem: asm_b–asm_d içindeki eser, katkı, ilişki, tenkit ve kaynakça iddiaları atıf sayfalarında g.py ile tek tek karşılaştırıldı; 46 dîvân şairi maddesi (GAS II) ve XVI 275–276 listesi tarandı; kapsamdan 27 sayfa örneklendi. Yedekler: ~/yaz/asm_[abcd].py.bak. Sonuç: check.py kalan "isim yok/işaret yok" satırları bilinen sayfa-işaret artefaktlarıdır (VIII 71 başlık önceki pencerede; VIII 11 ve IV 308'de ad "Eṣmaʿî/ESMA'I" yazımıyla geçer; II 320, 396, VIII 267–268, XVI 274 işaretsiz sayfalar; II 86 ve I 22/30/286 adaş maddeler).

## Düzeltmeler (önce → sonra, sayfa)
- Dîvân düzenlemeleri statüsü: hepsi "Kayıp" → Mevcut 9 (Mütelemmis II 174, Tufeyl 211, el-Hâdire 213–214, Ebû Kebîr 252, Ebû Zü‘eyb 256, Ebû Hırâş 257, Ferezdak 362–363, el-‘Accâc 367, Zürrumme 396); Kayıp yalnız GAS'ın "kayıp/bulunamadı" dediği 6 (Mühelhil 149, Evs 172, A‘şâ Bâhile 187, İbn Ahmar 196, Mütemmim 205, ‘Abbâs b. Mirdâs 243); GAS'ın el-Asma‘î tertibinin akıbetini belirtmediği 31 madde "Belirsiz" (yeni statü, bkz. şüphe 1). XVI 275–276 başlığı "Kısmen muhafaza edilmiş dîvân düzenlemeleri".
- Sayfalar: Selâme 196 → 192–193; Zürrumme 395–398 → 396 (398 Muzâhim); İbn Ahmar = GAS II, 196 (doğrulandı); Lebîd 127; Ziyâd el-A‘cem IX 282; el-Ağleb II 163 (XVI listesinde yok).
- Ölüm yılı: 213/828 → VIII 71, IX 66, XV 7 (baskıda "213/328" baskı hatası), XVI 26, 262, 274 (g.py 273 altında gösterir, işaretsiz); 216/831 → II 62 ("civarı"), 87, 613, III 364, IV 333, VII 344, XVI 262.
- Fuhûle: "Vehb b. Cerîr/1953 s. 33" desteksiz → silindi; Torrey = İngilizce tercüme; Abâza 7323 "27–59 ve devamı".
- Asma‘iyyât: Ahlwardt yalnızca hükmün Asma‘iyyât'a ait olmadığını gördü → Sezgin'e atfedilen "dîvân düzenlemeleri" yorumu kaldırıldı (II 55); neşir atfı XVI 262 → 275.
- Eddâd: Reisülküttap 875/B. Vehbi 1947 İbnü's-Sikkît'in Eddâd'ına ait (VIII 133); Haffner Viyana 355/6'yı el-Asma‘î adıyla neşretti, Abdel-Tawab "leyse li'l-Eşma‘î", yazma muhtemelen İbnü's-Sikkît redaksiyonu; Şüpheli kaldı. Enbârî 24 alıntı "muhtemelen" (VIII 267).
- Fe‘altü ve ef‘altü: Mevcut → Şüpheli; IX 66 el-Asma‘î altında verir, IX 76 Ebû Hâtim'e ait sayar ve luğa 265 atfını yanlış bulur (eski ifade ters çevrilmişti).
- Munâzarât: Şüpheli → Mevcut (Kâzımiyye yazması, VIII 76). Nihâyetü'l-ereb: Grignaschi "kesin olmamakla birlikte"; Brockelmann eşleştirmesini Sezgin yanlış bulur; Paris/Londra/Cambridge/Gotha nüshaları "ve devamı".
- Nahl: Haffner metni VIII 75'te Ebû ‘Ubeyd Garîb bölümü, IV 336'da muhtemelen Ebû Hâtim → ikisi de belirtilip çelişki tenkite eklendi. Nebât: Teymûr ta'rîh 890 eski nüsha; "137 alıntı" VIII 75.
- Halk el-insân: Berlin 7038 nüsha listesinden çıkarıldı, Suyûtî "tahminen". Şıfâti'l-ard: "Hârzencî Tekmile" iddiası silindi; VII 345, XV 8 eklendi. Envâ: "366–369" ve İbn Sîde "22 yerde" yanlış yerleşimi düzeltildi (VII 345, el-Muhassas'ta 22 yer). Dârât: "konutla ilgili terimler" silindi. İştikâk: "tür adlarının kökenine" silindi. Fuhûle/Ecnâs/Şu‘arâ'/Nekâ'id/Me‘ânî'ş-şi‘r/Emsâl/Lugât/Kalb/Elfâz/Fark/Şâ'/İbil/Evkât/Miyâh/Cezîret/Müzekker/Memdûd/Mesâdir eser notları atıf sayfasına göre yeniden yazıldı.
- Katkılar (asm_c): metin eleştirisi "Nâbiğa (II 121)" → ‘Alkame; "en erken derlemeler (VIII 13)" desteksiz → VIII 11 ("oldukça erken", yalnız zıt anlamlılar); İbnü'l-Mu‘tez beş terim = Sezgin'in kendi kanaati (XVI 66); "Eser bugün mevcut değil" (Emsâl) → alıntılardan yeniden kurulmuş (XVI 277); zooloji: İbnü'n-Nedîm listesi cümlesi (Ebû ‘Ubeyde'ye ait) ve "Câhiz, Demîrî (VII 345)" silindi; Vuhûş: Ebû ‘Ubeyd ~90, Sâgânî; Eddâd, Şâ', Şıfât, Envâ notları düzeltildi.
- asm_a: adaş "Muhammed ‘Abdülcevâd el-Asma‘î" XIV 437 (metinde yok) → XVI 379; Kureybe Ümmü'l-Behlûl VIII 43–45 atfı silindi.
- asm_d: Fuhûle neşri dil "İngilizce tercüme"; İbnü'n-Nedîm hükmü, Nihâyetü'l-ereb, Fe‘altü, Nebât tenkitleri düzeltildi; 2 yeni tenkit (Nahl IV 336/VIII 75; Ecnâs VIII 73/XVI 27).

## Eklemeler
- nusha_dagilimi: Leiden, Cambridge, Gotha, Vatikan, Tahran. Dîvân yazmaları (Mütelemmis, Hâdire, Zürrumme, el-‘Accâc vb.) eser kayıtlarına eklendi.
- Şairler hakkındaki el-Asma‘î hükümleri (II 456 Beşşâr, II 154, XVI 187 ‘Îsâ b. Yezîd; örneklemede bulundu) metin eleştirisi katkısına eklendi.
- kapsam.tsv: IV 336 ve IV 341 "dizin" → "kullanildi" (gerçek bilgi içeriyor; IV 341 Silberberg: Ebû Hanîfe'nin kaynakları arasında el-Asma‘î'nin yazıları). Ayrı katkı olarak yazılmadı (bkz. şüphe 3).

## Açık şüpheler
1. "Belirsiz" talimattaki statü listesinde (Mevcut/Kayıp/İktibas/Şüpheli/Tercüme/Reddedilen) yok; render/check kabul ediyor ama koordinatör onaylamalı ya da "Şüpheli"ye çevirmeli.
2. Dîvân satırlarında "Mevcut", el-Asma‘î'ye dayanan bir metnin ulaştığı anlamındadır; tam özgün tertip olduğu anlamına gelmez (Kays b. Hatîm "muhtemelen el-Asma‘î'nin tahkiki").
3. IV 341/IV 336 ve XVI 187, II 154 gibi örnekleme bulguları için ayrı katkı kaydı açılmadı; yalnız mevcut katkı metinlerine işlendi. Dizin karşılaştırması yalnız IV ve VII için tam yapıldı; diğer ciltlerin dizin girişleri dizin.txt'den çıkarılmadı.
4. Zâhiriyye/Ahmediye vb. nüsha ayrıntıları yalnız GAS metnindeki sayılarla; kısmen "ve devamı" ifadeleriyle bırakıldı.

## Sayım (build_asm.py)
eser 110 (Belirsiz 31, Kayıp 29, Mevcut 28, İktibas 13, Şüpheli 7, Reddedilen 2); katkı 34; ilişki 38; nüsha 176; tenkit 16. Kontrol edilen sayfa 655; kapsam örnekleme 27 sayfa.


## Son kontrol

- Atıf denetimi yeniden çalıştırıldı; kalan uyarılar sayfa işareti eksikliğinden kaynaklanıyor.
- 31 divan düzenlemesi için GAS tek tek mevcut/kayıp bilgisi vermediğinden statü 'Belirsiz' bırakıldı (XVI 275–276 başlığı: kısmen muhafaza edilmiş divan düzenlemeleri).

## Bilimsel katkı taraması (2026-12-11)

17 cildin tamamında âlimin adının geçtiği ve maddede atıf verilmemiş paragraflar tarandı. Katkı sayısı 34 → 39 (yeni 5), mevcut katkılara ekleme 12, atıf düzeltmesi 1.

Yeni katkılar:
- 35. Fuhûl ölçütünün tek tek şairlere uygulanması (GAS II, 148, 228, 242–243, 246–247, 257, 306, 388, 394, 400)
- 36. Beğeni ve ret hükümleri: şiir türlerine göre nitelik değerlendirmesi (GAS I, 92; II, 172, 210–211, 253, 295, 444, 447, 458, 464, 534; XVI, 187; XVII, 13)
- 37. Eski şiirin yazıya geçirilmesine ve araya sokulan beyitlere dair tanıklıklar (GAS II, 24, 98, 273–274, 299–300, 324–325)
- 38. Dîvân tertiplerinin râvî zinciri ve Endülüs'e aktarımı (GAS II, 112, 174, 211–212, 214, 345, 398)
- 39. Bedevî bilgi vericilere ve doğrudan hocalara dayanan malzeme (GAS I, 367; II, 124; VIII, 30, 48–49, 56, 129)

Notlar: Cilt III–VI ve X–XIII'teki bloklar ‘esmâ'’ kökü, Ebû ‘Ubeyd ve benzeri eşleşmelerden oluştuğundan katkı çıkmadı; İbn Ahi'l-Asma‘î, Ebû ‘Ubeyde, Pseudo-Asma‘î ve şiir râvîsi/kaynak olarak anılan yüzlerce geçiş katkı sayılmadı. kontrol.txt'teki eser 99 atfı (GAS VIII, 268) doğrulandı: Ekler'de ‘S. 76, el-Eşma‘î’ girişi 268. sayfadadır, düzeltme gerekmedi. II, 273–274'te soruyu yönelttiği kişi ve II, 30 dipnotundaki konuşmanın içeriği belirsiz olduğundan ihtiyat kaydıyla verildi.
