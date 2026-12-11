# Claude İncelemesi — el-Merzübânî

Madde Claude iş hattında yazıldı: GAS'ın 17 cildi taranarak bir yazar ajan maddeyi kurdu, ondan bağımsız bir denetçi ajan her iddiayı atıf verilen sayfada doğruladı, ana ajan otomatik atıf denetimiyle son kontrolü yaptı (2026-12-11).


## Yazar raporu


Çıktılar: ~/yaz/el-merzubani.json, ~/yaz/el-merzubani.md, ~/is/el-merzubani/kapsam.tsv (modüller ~/yaz/mrz_a-d.py, build_mrz.py).

## Sayılar
- Eserler: 41 kayıt. Mevcut 8, Kayıp 8, İktibas 6, Belirsiz 12, Şüpheli 5, Reddedilen 2 (el-Askerî'nin K. Şınâ‘a eş-şi‘r'i; Zîc-Kasîde bilgisi). "Belirsiz": GAS nüsha veya kayıp bilgisi vermeyen eserler.
- Katkı: 23. İlişki: 29 (13'ü kanonik id). Nüsha kaydı: 12 (İstanbul 5, Kahire 6 kopya/nüsha, Berlin 1, Şam 1, Necef 1). Tenkit: 21. Adaş uyarısı: 6 grup.
- kapsam.tsv: 521+ satır (kullanildi 77, adas 26, dizin 5, kalan yalniz-kaynak-atfi).

## Taranan cildler
I-XVII hepsi arandı (merzuban|merzubani). Kayıt çıkan: I, II, VI, VII, VIII, IX, XIV, XV, XVI, XVII. III, IV, V, X-XIII kayıt yok.

## Karar notları
- Mu‘cem/Muvaşşah/Muktebes'e yüzlerce kaynak atfı (özellikle II, VIII, IX, XVI) katkı sayılmadı. Yalnızca Sezgin'in korunmuş-kaynak tespitleri (XVI ve I. cilt Muvaşşah'ın kaynakları), açık değerlendirme cümleleri ve "el-Merzübânî'ye göre" aktarımları alındı.
- I. ciltte adaş sayfalar: 47, 161, 199. Önceki notlardaki "I, 32/226" madde numarasıydı, sayfa değil; düzeltildi.

## Sorunlu sayfalar / belirsizlikler
- II, 440: Türkçe metinde [440] işareti yok (K. el-Müstenîr [439]-[441] arasında); görüntüden (pdf 447, Türkçe s. 431) doğrulandı. check.py bu sayfa için "işaret yok" verir (10 satır); gerekçe budur.
- XVII, 143 görüntüden doğrulandı: yalnız 5 eser basılı; dizindeki 4 ek başlık (Du‘â', Münîr, Zem ed-dünyâ, Zem el-hüccâb) metinde yok -> Şüpheli/yalnız dizinde.
- XVII dizinindeki "XVII 290" çözülemedi (metinde 290 yok); "XVII 129" adaşa ait.
- Ölüm yılı 384/993, 384/994, 378 farkı ve VII, 357'deki "h. 378 kbl. edlmz." kısaltması açılımı belirsiz.
- XVI, 125 çapraz gönderme (s. 75) yanlış; başlık "K. el ʿArûdi" basılmış.
- XIV, 440 "el-Muntesir" ile II, 440 "el-Müstenîr" aynı eser mi, GAS belirtmez.
- IX, 271 isnadındaki "Ebî ‘Ubeyd el-Merzübânî" kimliği belirsiz; XVI, 155 "İbn Habîb" Muhammed b. Habîb'e bağlandı ama GAS ad yazmaz.
- I, 188'deki "ondan ed-Dârekutnî, el-Merzübânî rivayet etmiştir" kaydının sahibi (önceki sayfada başlıyor) madde içinde adlandırılmadı.
- check.py: "isim yok" 0; bos/okunamaz sayfa saptanmadı.
- Arapça ad GAS Türkçe baskıda verilmediği için yazılmadı.
- İlişkilerde kanonik olmayan slug'lar (yakut-el-hamevi, es-saani, ibn-tavus, el-yagmuri vb.) kısa kebab-case olarak uydurulmuştur.


## Bağımsız denetim raporu


Yöntem: modüllerdeki tüm olgusal iddialar atıf verilen sayfalarda g.py ile açıldı (XVI 21, 27, 49, 51, 57, 71-73, 125, 155, 161, 189, 196, 201, 204, 211, 225-226, 232, 234-235, 240, 242-244, 246, 286, 334, 337, 351-352; XVII 129, 142-143; VII 357-358; IX 14-20, 83, 262, 271; VIII 17, 35, 67, 138, 150, 174, 235, 290; VI 124; XIV 440; I 187-188, 270, 320, 346, 349, 374-378; II 64-66, 95-98, 101, 106, 157, 197, 209, 239, 257, 265, 277, 297, 304-306, 316, 331, 335, 355, 365, 366, 440, 448, 458, 459, 475-476, 508, 517, 553, 570, 616, 648). GAS'ta karşılığı olmayan iddia bulunmadı; sayfa/ayrıntı hataları aşağıda.

## Düzeltmeler (önce -> sonra, sayfa)
1. Dürüsteveyh b. el-Merzübân / Kıftî III,148 / Yâkût dolaylı alıntıları: "IX, 14" -> "IX, 15" ([15] işareti item 10'da; madde 14 ve 11 15. sayfada). adaş, katkı (Muktebes, dolaylı kaynak) ve ilişki kayıtlarında.
2. II, 315 -> II, 316: Yezîd b. Mu‘âviye'nin 3 varaklık derlemesi el-Merzübânî'ye dayanır (dizin 316; XVI, 352 de "GAS II, 316" der; metinde [316] işareti yok). Katkı "Şiir rivayeti" ve Şi‘r Yezîd b. Mu‘âviye eserine eklendi; şairin adı (Yezîd b. Mu‘âviye) belirtildi (önceden "bir şair").
3. VI, 123-124 -> VI, 124 (Zîc-Kasîde maddesi [124] işaretinden sonradır; dizin 124).
4. VIII, 235-236 -> VIII, 235 (el-Kinâye ve't-ta‘rîd Müstenîr'e gönderme yapar; 236'da yok). es-Se‘âlibî ilişkisi buna göre düzeltildi.
5. XVI, 155: "Sezgin İsmâ‘îl'in eserinin Muvaşşah'tan bilindiğini söyler" -> dipnot yalnız bilgi kaynağı olarak Muvaşşah 73, 176, 192'yi gösterir; cümle düzeltildi.
6. K. el-Hedâyâ: "İbnü'n-Nedîm nüshalardan birini görmüştür" -> GAS: "kopyalarından birini bilmekteydi" (XVII, 142).
7. Katkı "Tematik ve tek şairli antolojiler": A‘yân eş-şi‘r "tek şair" listesinden çıkarıldı (medih/hiciv/fahr seçkisi, tamamlanmamış).
8. Şair hükümleri katkısı (II): isimsiz "bir şair" ifadeleri adlandırıldı (Ma‘kıl b. Dırâr II,239; ‘Amr b. Ma‘dîkerib II,306; Mâlik b. Esmâ' II,331; ‘Alî b. el-Gadîr II,355; el-‘Accâc II,366; es-Seyyid el-Himyerî II,458). II, 304: "seyyid ve çok şiir yazan" -> "seyyid olarak anılır ve el-Merzübânî'ye göre verimli".
9. I, 374: "anılan müellif" -> el-‘Anezî (madde 9). I, 188'deki "ondan rivayet eden el-Merzübânî" sahibi çözüldü: madde 198, Ebû Sehl Ahmed b. Muhammed b. ‘Abdullâh b. Ziyâd el-Kattân (I, 187-188) (açık şüphe kapandı).
10. adaş el-Merzûkî: "K. el-Ezmine ve'l-emkine yazarı, Ahmed b. Muhammed b. el-Hasan; VII,357'de hemen önceki kayıt" -> VII, 357'de Ebû ‘Alî el-Fârisî maddesinde anılır; dizinde K. el-Ezmine ve'l-emkine; üç adlı künye GAS'ta yok, silindi. Tenkit metni de buna göre.
11. Tenkit "K. el-Mürşid sayfa farkı": "[243] işareti item 6 içinde" yanlıştı -> [243] 1. maddede, [244] 6. maddede; Mürşid 11. madde (XVI, 244).
12. adaş Sehl b. el-Merzübân: XVI, 248'de madde başlığı OCR'de yok; XVII, 57 göndermesiyle eşleştirildiği ve ölüm yılı farkı (430/1039 – 420/1030) notlandı.
13. Aḫbâru şu‘arâ'i'ş-şî‘a: "II, 208, 275, 307, 458'de kaynak" -> "örneğin" (II, 346, 412, 449, 604'te de geçer).

## Eksik denetimi: eklenenler
- VIII, 150 (kapsam: yalniz-kaynak-atfi idi): el-Merzübânî ve Ebü'l-Ferec, Nıftaveyh'in öğrencileri. Biyografi + ilişki (niftaveyh, kanonik id) eklendi; "yalnızca İbn Düreyd ve el-Enbârî" ifadesi düzeltildi.
- II, 570: Müstenîr'in bir bölümü İbnü'l-Mu‘tez'e ithaf edildi (eser kaydına).
- II, 459: Aḫbâr es-Seyyid günümüze ulaştı ve neşredildi (eser kaydına). II, 316 (bkz. 2).
- Şair hükümlerine eklendi: II 157 (Murakkış adı), 197 (Nehşel), 257 (Huveylid İslam kabulü), 365 (Eş-Şaletân vasiyet kasidesi övgüsü), 448 (el-Hüseyn b. Mutayr Mu‘nik'te), 475-476 (Dîkü'l-Cinn/İbn Ebî Zür‘a), 517 (Muhammed b. Vüheyb), 616 (Yûsuf b. eş-Şaykal / Lakve ayrımı).
- Muvaşşah kaynak tespitleri (katkı 5'e): XVI 161 (el-Câhiz, "belki de"), 189 (el-Medâ'inî), 201 (Yezîd b. Muhammed el-Mühellebî), 334 (Ebü'l-Hasan el-Esedî), XVII 129 (İbnü'l-Merzübân, Hilyetü'l-üdebâ', Muvaşşah'ın en önemli kaynaklarından biri gibi görünür).
- Örnekleme: kapsam.tsv'deki 415 yalniz-kaynak-atfi sayfasının tamamı otomatik tarandı ("Merzübânî, Mu‘cem/Muvaşşah/Muktebes NN" kalıbı dışındaki her ad geçişi açıldı; 56 sayfa elle okundu) + 26 adaş sayfasının tamamı açıldı (hepsi gerçekten başka kişi; XVII 129 yukarıda). Dizin (II: 64-66, 96, 101, 106, 197, 209, 265, 277, 306, 316, 366, 440, 458, 459, 508, 517, 553; VI 124; VII 357-358; VIII 17, 150, 174, 235) tablo ile karşılaştırıldı; eksik olanlar eklendi. kapsam.tsv güncellendi (kullanildi 98).

## "Belirsiz" 12 eser (GAS mevcut/kayıp bilgisi veriyor mu?)
K. eş-Şi‘r (XVI 72-73; II 106: yalnız 2000+ varak), K. el-Ezmine (VII 357-358), K. A‘yân eş-şi‘r (XVI 352: tamamlanmamış), K. et-Te‘âzî ve K. el-Merâsî (II 66; XVI 352), K. et-Tehânî (XVI 352), K. Aḫbâr men temessele (XVI 352), K. Eş‘âr el-cin (II 64; XVI 352), K. el-Hedâyâ, el-‘Iyâde, et-Teslîm ve'z-ziyâre, el-Ferec (XVII 142-143; Ferec/Müdebbec için yalnız Halep'te 7./13. yy. bilgisi): hiçbirinde "günümüze ulaştı / ulaşmadı / muhafaza edilememiştir" ifadesi YOK; ilgili sayfalar (II 64-66, 96, 98, 101, 106; XVI 71-73, 242-244, 351-352; XVII 142-143; VII 357-358) ve diğer ciltlerdeki geçişler tarandı. 12'si de "Belirsiz" kalmalıdır. (Karşılaştırma: Mu'nik II 96 "kayboldu" -> Kayıp; Eş‘âr el-hulefâ', Râ'ik "muhafaza edilememiştir" -> Kayıp; Şî‘a, Mu‘cem, Muvaşşah, Nisâ' II 96/106/65 "ulaştı" -> Mevcut; doğru.)

## Açık kalan şüpheler
- II, 440: [440] işareti Türkçe metinde yok (yazarın görüntü doğrulaması kabul edildi); II, 316: [316] işareti yok (dizin 316 + XVI 352 göndermesi). check.py bu iki sayfa için "işaret yok" verir (gerekçe bu).
- VII, 357 "h. 378 kbl. edlmz." kısaltmasının açılımı belirsiz (yazar "muhtemelen" diyor).
- IX, 271 "Ebî ‘Ubeyd el-Merzübânî", XVI, 155 "İbn Habîb" (Muhammed b. Habîb maddesinde, ad geçmez), I, 187-188 ("el-Merzübânî" kimliği Sezgin'de ayrıca belirtilmez), XIV 440 Muntesir=Müstenîr: GAS açık değil.
- XVI 213, 305, 325'teki "Muvaşşah alıntıları şu kitaba dayanır" cümleleri (yazar adı OCR/başlık kaymasıyla doğrulanamadı) eklenmedi.
- II, 265'te "çoğunlukla el-Merzübânî'nin rivayetinde ulaştı" cümlesinin şairi (Müleyh b. el-Hakem maddesinin hemen sonrası) metinden kesin okunamadı; katkıda isimsiz bırakıldı.
- Arapça ad Türkçe baskıda verilmiyor (doğru).

## Son sayılar
Eser 41 (Mevcut 8, Kayıp 8, İktibas 6, Belirsiz 12, Şüpheli 5, Reddedilen 2); katkı 23; ilişki 30 (niftaveyh eklendi); nüsha 12; tenkit 21; adaş 6 grup. build_mrz.py, render.py çalıştı; check.py: "isim yok" yalnız XVI 248 (adaş Sehl b. el-Merzübân; başlık OCR'de yok, gerekçe yukarıda), "işaret yok" yalnız II 440 ve II 316.


## Son kontrol

- Derleme ve atıf denetimi yeniden çalıştırıldı. 'İsim yok' satırları adaş kayıtlarıdır ('Merzübân' adlı başka kişiler; sayfada 'Merzübânî' biçimi geçmez) ve XVI 248'deki OCR'de okunmayan başlıktır; kabul edildi.
