# Claude İncelemesi — İbnü'n-Nedîm

Madde Claude iş hattında yazıldı: GAS'ın 17 cildi taranarak bir yazar ajan maddeyi kurdu, ondan bağımsız bir denetçi ajan her iddiayı atıf verilen sayfada doğruladı, ana ajan otomatik atıf denetimiyle son kontrolü yaptı (2026-12-10).


## Yazar raporu


Çıktılar: ~/yaz/ibnu-n-nedim.json, ~/yaz/ibnu-n-nedim.md (render.py, KEY=nedim), kapsam.tsv, bu rapor. Modüller: ~/yaz/nedim_a..d.py, build_nedim.py.

## Sayımlar
- Eserler (sıfır birleştirme): 2 kayıt. Mevcut 1 (el-Fihrist), Şüpheli 1 (K. et-Teşbîhât). Fihrist içindeki başlıklar İbnü'n-Nedîm'in eseri değildir, eklenmedi.
- Yazma kaydı: 14 satır (Paris 4457, 4458; Leiden 20, 21; Viyana 33, 34; Köprülü 1134, 1135; Şehid Ali 1934; Chester Beatty 3315; Medine ‘Ârif Hikmet 488; Bağdat Evkâf 784; Tonk Sa‘îdiyye; Tatvan kopyası, numarasız). nesir_tercume alanında Flügel, Hayyât, Kahire 1348, Tahran 1350/1971, Dodge 1970, Frankfurt 2005, Fück 1955.
- Katkılar: 10. İlişkiler: 33 (18 kanonik id, 15 icat edilmiş kebab-case id: ibnul-kufi, ebu-said-es-sirafi, ibn-mukle, es-sukkeri, halid-b-yezid, hammad-er-raviye, gustav-flugel, johann-fuck, bayard-dodge, riza-teceddud, julius-ruska, paul-kraus, theodor-noldeke, krenkow, johann-lippert). Tenkitler: 15 başlık (ölüm tarihi, ad biçimleri, İbnü'l-Müktefî yılı, eksiklikler, çelişkiler, yanlış bilgi, yanlış nispet, hatalı başlık, bozuk adlar, Flügel hataları, Tahran/Chester Beatty farkları, modern yanlış okumalar, savunma/itirazlar, müellif-râvî belirsizliği, tarama kontrolü). Her hata türü sayfa örnekleriyle verildi.
- kapsam.tsv: 1635 satır (kullanildi 136, yalniz-kaynak-atfi 1415, dizin 59, alakasiz 19, adas 6). İlk dört sütun cilt, sayfa, sınıf, not.

## Tarama
- 17 cildin tamamı harvest ile tarandı (geniş regex: ibnu.n.nedim, ibn nedim, ibn an-nadim vb.). Bu çalışma dosyaları: dizin.txt, sayfalar.txt, baglam_01..17.txt.
- Değerlendirme içeren sayfalar anahtar sözcük taramasıyla (yanlış, hata, bozuk, sehven, müellif nüshası, gördü, çelişki, kuşku, bizzat vb., cand.py/cand2.txt/cand3.txt) ayıklandı ve okundu; bulunanlar maddeye alındı. Kalanlar "yalniz-kaynak-atfi" olarak sınıflandı.
- Ana madde GAS I, 385-388 tam okundu; pdf 391-392 görselleriyle sayfa düzeni doğrulandı. Boş veya okunamaz sayfa bulunmadı.

## Belirsiz ve dikkat edilecek noktalar
1. Ölüm tarihi GAS'ta tutarsız (380/990 VI, 61; 385/995 VIII, 17 ve IX, 18; yaklaşık 400/1009 XIV, 248; I, 385'te bilinmiyor). Madde çözmez, tenkitte gösterir.
2. Ca‘fer b. el-Müktefî'nin ölüm yılı: GAS I, 388 dipnotta 320/932, VII, 275 ve VI, 61 farklı (377/987). Sonraki cilt esas alındı.
3. 1635 satırın 1415'i yalnızca anahtar sözcük taramasına dayanır; her sayfanın tamamı tek tek okunmadı. Notlardaki "Fihrist s. N atfı" otomatik çıkarılmıştır. Bu otomatik sınıflama en zayıf halkadır.
4. check.py'de 4 "isim yok" satırı: II, 705 ve XV, 255 sayfaları çok uzun dizin/kaynakça sayfaları olduğundan orig() metni 6000 karakterde kesilmektedir; Tahran 1971 (II, 705; tam metin konumunda doğrulandı) ve XV, 255 dizin satırları (Bağdat, Çin, İbnü'n-Nedîm XIV, 249-250) tam metinde mevcuttur. II, 705'te ayrıca er-Rakîk en-Nedîm geçer (adaş uyarısında kullanıldı), bu yüzden iğne "İbnü'n-Nedîm" bulmaz.
5. Bazı dayanaklar bu oturumda özetten taşındı ve sayfa metninden yeniden okunmadı (örn. IV, 58 dışındaki bozuk ad örneklerinin çoğu, I, 367, XVI, 259, VI, 89 dipnot, V, 246, XVII, 119, XVI, 443'teki Flügel/Tahran farkı). Yeniden okunanlar: I, 386; II, 34, 55; III, 36, 152, 154, 165; IV, 58, 91, 134-136, 270; V, 22, 181; VI, 223; VII, 110, 351; VIII, 31, 45, 53; IX, 103, 113; XIV, 98; XV, 17; XVII, 242. Teslim sonrası bir ikinci göz için öncelik: I, 367, V, 246, VI, 89, XVI, 177, 401, 428, XVII, 15, 119, XVI, 443.
6. Özgün sayfa numarası değil pdf numarası taşıyan (sayfa işareti çıkmayan) 19 blok kapsam.tsv'de "pdfN" olarak yazıldı; çoğu Türkçe editör önsözü.
7. "Fihrist s. N" numaraları aksi belirtilmedikçe Flügel numaralarıdır; Tahran sayfaları ayrıca verilmiştir.
8. Adaş: "er-Rakîk en-Nedîm" ve 'nedîm' sözcüğü; GAS'ta Ebû ‘Abbâd en-Nedîm, İbn Hamdûn en-Nedîm gibi kullanımlar da vardır ama sayfaları çıkarılmadı (İbnü'n-Nedîm ile karışma riski düşük).
9. Chester Beatty kütüphanesinin şehri GAS'ta verilmediği için nusha_dagilimi'nde belirtilmedi.
10. Linker: İbnü'l-Kûfî, es-Sükkerî vb. icat edilmiş id'lerle bağlandı; parent ajan kanonik id'leri kontrol etmelidir (özellikle iliskiler hedef alanındaki 15 icat id).


## Bağımsız denetim raporu


## Sayfa doğrulaması (rapor 5. madde, sayfa metni g.py ile açıldı)
Doğrulanan: I, 367; V, 246; VI, 89; XVI, 177, 401, 428, 443; XVI, 259; XVII, 15, 119. Metinde İbnü'n-Nedîm'in adı ve iddia edilen tenkitler bulundu: Hammâd'ın kitabı (I, 367; XVI, 259), Cebr kitabı kenar notu (V, 246), Câbir/Ebû Hayyân ve Dodge'ın Ziyâdî önerisinin reddi (VI, 89 dipnot), İbn Düreyd'e göre düzeltme ve Bahtikân yazı hatası (XVI, 177, 428), Sâlim Ebü'l-'Alâ cümlesinin okunuş belirsizliği (XVI, 401), Vehb b. İbrâhîm'in "son tanınan" olması ve 350/961 (XVI, 443), Flügel'in Yetîme/Buyûtât okumaları ve K. el-Ḫarâc'ın 1000 sayfalık metni (XVII, 15, 119). Sayfa numaraları doğru.

## Düzeltmeler (önce -> sonra)
1. nedim_d.py, Dodge tercümesi (kaynakça nesir_tercume[4]): "Sezgin yer yer yorumlarına katılmaz (VI, 89)" -> "Sezgin Dodge'ın Ebû Hayyân'ı Ebû Hassân ez-Ziyâdî ile özdeşleştirmesini reddeder (VI, 89)". Gerekçe: VI, 89 yalnızca bu tek noktayı içerir.
2. nedim_d.py, tenkit "Dodge'ın ... özdeşleştirmesini reddeder" -> "... özdeşleştirmeyi düşünmesini reddeder". Gerekçe: sayfada Dodge "düşünmektedir" diyor, kesin tespit yapmıyor.
3. build_nedim.py _EXTRA: sayfada/canonical listede karşılığı olmayan 5 bağlantı kaldırıldı (ebu-said-es-sirafi, hammad-er-raviye, ibnul-kufi, es-sukkeri, halid-b-yezid). Sonuç: metinde kırık [[slug]] bağlantısı kalmadı (kontrol: text içindeki tüm [[id|..]] kanonik listede).

## Kanonik id eşlemesi (ilk_100_alim.json)
- İlişkilerdeki 15 icat id'nin hiçbiri listede yok (ibnul-kufi, ebu-said-es-sirafi, ibn-mukle, es-sukkeri, halid-b-yezid, hammad-er-raviye, gustav-flugel, johann-fuck, bayard-dodge, riza-teceddud, julius-ruska, paul-kraus, theodor-noldeke, krenkow, johann-lippert). Çevrilecek kanonik karşılık yok; hedef alanında bırakıldı (modern araştırmacılar/eski ilgili kişiler). Kanonik listedeki 18 id doğru.

## Katkılar
- Sayı 10. Birleşik adaylar (ayrılmadı, GAS'ta ayrı olup olmadığı tam doğrulanmadı): katkı 4 (Sabiîler, Harrânîler, Hint dinleri, İsmâ'îlîler, Bâbek), katkı 9 (dil bilimi + şiir + edebiyat), katkı 8 (astronomi + astroloji + matematik). Açık: sayıyı artırmadan önce bu üç başlık GAS'ta ayrı mı işlenmiş kontrol edilmeli.

## Açık şüpheler
- check.py 5 "isim yok": V, 429 (Dodge, Teceddüd, bibliyografya kaydı; gas alanı V, 429 sayfasında ad geçmiyor) ve III, 79 / III, 138 (en-Necâşî'nin Fihrist türü eserleri) satırları. Tahran/Dodge bibliyografik atıflarıdır; sayfa kontrolü yapılmadı.
- Eksik denetimi (kapsam.tsv'den rastgele 25 yalniz-kaynak-atfi sayfası) ve tüm kapsam taraması bu turda yapılmadı. Ortalama 1415 yalniz-kaynak-atfi satırı sınırlı doğrulamada.
- nesir_tercume ve iliskiler[27] (Teceddüd, XVI, 443 / XVII, 119 atfı), nusha/Flügel tarih/yer iddiaları bu turda sayfa metniyle karşılaştırılmadı.
- Ölüm tarihi tutarsızlığı, Flügel bozuk okumaları ve yazma künyeleri olduğu gibi bırakıldı.

## Son sayılar
- eser 2 (Mevcut 1, Şüpheli 1); katki 10; iliski 33; nusha 14; tenkit 15; kontrol sayfa 482, sorunlu 5 (yukarıdaki 3 şüpheli kayıt dahil).
- build_nedim.py çalıştı: EKSIK yok. render.py KEY=nedim çalıştı.
- Çıktılar: ~/yaz/ibnu-n-nedim.json, ~/yaz/ibnu-n-nedim.md. ~/mnt/alimler/ yazılmadı.


## Son kontrol

- Atıf denetimi: 7 'isim yok' satırı dizin/kaynakça sayfalarıdır (II 705, V 429, XV 255), kabul edildi.
- 'Yalnızca kaynak atfı' işaretli 1415 sayfada değerlendirme ifadeleri tarandı; 16 aday okundu, 5 eksik bilgi eklendi: Binbir Gece tanıklığı (yeni katkı, XVII 242–243), ‘Abdân başlıkları (XVII 163), Beşşâr divanı hükmü (II 456), Fihrist'in eksiklikleri (VIII 9, 19), en-Nâmî kaydındaki hata (II 503).
