# Claude İncelemesi — Muhammed b. Ömer b. el-Ferruhân

Madde Claude iş hattında yazıldı (2026-12-11): Sonnet yazar ajan GAS'ın 17 cildini taradı ve maddeyi kurdu; Opus bağımsız denetçi her iddiayı atıf verilen sayfada doğruladı ve kapsamı yeniden taradı; ana ajan şema, şablon (el-Kindî) ve otomatik atıf denetimiyle son kontrolü yaptı.


## Yazar raporu

# Rapor: Muhammed b. Ömer b. el-Ferruhân (muhammed-b-umer-b-el-ferruhan)
- Ana maddeler: GAS V, 227-228 (matematik), VI, 137 (astronomi), VII, 130 (astroloji). Başka cilt maddesi yok.
- Sayılar: 12 eser (1 İktibas, 11 Kayıp), 0 nüsha, 3 katkı, 4 ilişki, 7 tenkit, 1 adaş (baba), 8 gas_dizin.
- Taranan: 17 cilt (hits.py 'ferruhan'); V, VI, VII dizinleri.
- Yer: GAS hiçbir yer bildirmez; şehir, rota boş. YENİ ŞEHİRLER: yok.
- Şüpheler: (1) Mikyâs başlığı Sezgin'de (?) ; statü Kayıp. (2) Usturlap/Mikyâs için GAS "kayıp" demez, nüsha da vermez. (3) V dizin girişi OCR'de seçilemedi. (4) Baba ile başlık çakışması (Mesâ'il, Mevâlid, İhtiyârât) tenkitte; nüshalar babaya ait. (5) Sayfa görüntüsü açılmadı; metin temiz görünüyor. (6) C2 619/705 hitleri OCR çakışması.
- Çıktılar: ~/yaz/muhammed-b-umer-b-el-ferruhan.json/.md; son_kontrol SORUN yok, check.py 0 sorunlu.


## Bağımsız denetim raporu

# Denetim: Muhammed b. ‘Umer b. el-Ferruhân (muhammed-b-umer-b-el-ferruhan)
Denetçi: bağımsız GAS denetçisi (Opus). Tarih: 2026-12-11. Yedekler: `den/*.orig`; arama betiği `den/s.py`; ham tarama `den/ferr.txt`.

## 1. Bağımsız kapsam taraması
- 17 cilt, uzunluk koruyan normalleştirme ile tarandı (hits.py normalleştirmesi metin boyunu değiştirdiği için sayfa etiketleri kayabiliyor; kendi betiğim harf harf eşliyor). Regexler: `f[ae]r+u[hk]`, `r\s?u\s?h\s?a\s?n` (OCR bölünmesi), `muhammed b. ‘umer`, `ebu bekr … et-taberi`, `umer b. hafs|hafs b. el-f`, `ibnu'l-ferruhan`, `ebu bekr|albubather|omar…` (V–VII), `ifradu'l-makal`, `hint dairesi`, `Kennedy no. 104`, `Suter s. 17`.
- Sonuç: Oğul hakkında GAS'ta yalnızca üç ana madde var (V, 227–228; VI, 137; VII, 130) + V/VI/VII dizinleri + V/VI/VII içindekiler. Yazarın "3 ana madde" tespiti DOĞRU; başka âlim maddelerinde (el-Bîrûnî, İbnü'n-Nedîm/İbnü'l-Kıftî aktarımları, Tûsî kaynak listesi, Latince tercümeler) oğula atıf yok.
- Baba sayfaları tam okundu: V 226, VI 135, VII 111–113, 324–325, 372 — oğula dair TEK cümle yok.
- "İbnü'l-Ferruhân et-Taberî" geçen kayıtlar: VI 137 (babayı kastediyor), VII 22 (Tûsî, Sefîne kaynakları), VII 325 (Marsh. 618 parçası). Dizinler (VI, VII) bu adı babaya gönderiyor → babaya ait; tenkit ve adaş olarak eklendi.

## 2. Düzeltmeler (önce → sonra)
1. Biyografi ¶2 (VI 137): "astronomi bölümünde ise **babasının** ‘pek çok astroloji eserinin yanı sıra birkaç da astronomi eseri’ kaleme aldığı" → **oğlun** ("meşhur astrolog İbnü'l-Ferruhân et-Taberî'nin bu oğlu") yazdığı. (Olgu hatası: kişi karışmış.)
2. Biyografi ¶2: "Zîc için Suter (s. 17) ve Kennedy no. 104 anılır" → bunlar matematik maddesinin genel kaynakçası (İbnü'n-Nedîm 273 ile birlikte), yalnız Zîc'e özgü değil (V 228). Eser 1 özetinde de aynı düzeltme.
3. Kaynakça/İbnü'n-Nedîm: "(Zîc hariç)" ifadesi GAS'ta yok → silindi; V 228 kaynakçasında anıldığı yazıldı.
4. "Ölçü âleti" (epigraf, disiplinler, one_cikan, eser 3 özeti): Sezgin Mikyâs'ı tercüme etmez, "(?)" ile verir → "K. el-Mikyâs (?)" olarak bırakıldı, glos silindi; VI dizinindeki "Muhammed b. ‘Umar b. Farruhân" yazımı eklendi.
5. Astroloji eser özetleri (4–12): GAS'ta olmayan içerik glosları ("zaman seçimi", "yön verme", "astrolojiye giriş türünde", "doğum haritalarında…") → yalnız başlık + listedeki sıra + "GAS içerik vermez"; İhtiyârât için Sezgin'in babanın eseri için verdiği "başlangıçlar hakkında" glosu kaynağıyla (VII 113) belirtildi.
6. Katkı 2 metni: yazarın "başlıklar başlıca alt dalları kapsayan bir yelpaze oluşturur" yorumu silindi; yerine VII dizinindeki ayrı başlık girişleri. alt_baslik ve one_cikan'daki konu glosları başlık adlarıyla değiştirildi.
7. Tenkit "Nesep": "‘Hafs’ babanın künyesi Ebû Hafs ile örtüşür" (çıkarım) → "babanın künyesi Ebû Hafs (V 226); GAS ‘Hafs’ halkasını açıklamaz".
8. Tenkit "Dizin ve OCR": "V dizinindeki giriş seçilemedi" YANLIŞ → V dizininde "Muhammed b. ‘Umer b. el-Ferruhân et-Taberî Ebû Bekr 228" var. VII dizininde Mevâlid/Müdhal/Misâlât/Tahvîl-‘âlem girişleri OCR'de seçilemediği eklendi (önce "dokuz başlık 130'a gönderilir" deniyordu; doğrulanabilen 5 başlık).
9. Tenkit "Kayıp oluşu" ve eser 2–3: Usturlap/Mikyâs için "Kayıp" gerekçesi: GAS "kayıp" demez; yalnız İbnü'n-Nedîm/İbnü'l-Kıftî başlık kaydı, alıntı/yazma yok → İktibas değil, ihtiyatla Kayıp. Zîc = İktibas (el-Bîrûnî alıntıları) doğru.
10. kuramsal_kopus: satır 1 "modern" sütunu (Kennedy/Suter bir değerlendirme değil) düzeltildi; satır 2 öncül ifadesi GAS'a uygun hâle getirildi, eksik başlıklar tamamlandı, gas'a V 228 eklendi.
11. cilt_matrisi "konu" etiketleri yanlıştı (XVI "Tarih (İlave)", XVII "Dizin", XI "Haritalar" vb.) → el-Kindî şablonundaki etiketler (XVI Edebiyat I, XVII Edebiyat II, X/XI Mat. Coğrafya I/II…). V/VI/VII özetleri dizin/içindekiler ve baba sayfalarıyla zenginleştirildi.
12. kapsam.tsv: VII dizin satırları (405–436) özgün sayfa değil pdf numarasıydı → tek "VII Dizin" satırı; tablo tüm hitlerle (I–XVII, 66 satır) yeniden yazıldı.

## 3. Eklenenler
- Tenkit (yeni): "‘İbnü'l-Ferruhân et-Taberî’ adının babaya bağlanması" (VI 137; VII 22, 325; dizinler).
- Tenkit "Babanın eserleriyle başlık benzerliği" genişletildi: babanın Mevâlid'inin Latince tercümesi De nativitatibus (VII 112), el-Kasrânî'nin Muhtasaru'l-Mesâ'il'i (VII 139), K. Hermis fî tahvîli sinî'l-‘âlem (VII 113, "?"), ek yazmalar (VII 372) babaya ait; oğula yüklenmez.
- Adaş (yeni 2): Ebû Bekr el-Hasan b. (Ebî) el-Hasîb (Albubather; aynı künye, örtüşen Müdhal/Tahvîl/Mevâlid başlıkları, Latince tercümeler; VII 122–124); Muhammed b. ‘Umer b. ‘Alî b. Ahmed el-Fârikî (VII 169, dizin).
- Babanın adaş notuna VI 137, VII 22, 139 eklendi.
- metodoloji_notu: tarama varyantları ve dış atıf yokluğu; "İbnü'l-Ferruhân" ayrımı.
- Biyografi ¶3: üç maddenin babaya gönderme biçimleri ve baba sayfalarında oğuldan söz edilmediği.
- gas_dizin 8 → 11 (V Dizin; V/VI/VII İçindekiler; VII 22/325); VI ve VII dizin kayıtları somut girişlerle.
- kuramsal_kopus 2 → 3 (astronomi aletleri).
- Eser 12 özeti: babaya "?" ile nispet edilen K. Hermis fî tahvîli sinî'l-‘âlem ile GAS'ın bağ kurmadığı notu.

## 4. Eser eşleştirme
VI 137: 1 Zîc, 2 Asturlâb, 3 Mikyâs (?) → eser 1–3. VII 130: 9 başlık (sırasıyla) → eser 4–12. V 228: yalnız Zîc. Çakışma/birleştirme yok; toplam 12. Nüsha, neşir, tercüme: GAS'ta hiç yok (0) — doğru.

## 5. Doğrulanan (değişmeyen) olgular
Nesep (V 228), 3./9. yy. ilk yarısı (üç madde), "babası gibi ağırlıklı olarak astrolog", el-Bîrûnî İfrâdü'l-makâl 87, 108–109 (gölge gözlemi + Hint dairesi), İbnü'n-Nedîm 273, Kıftî 284, Suter 17, Kennedy no. 104, "muhtemelen tümü kayıp", "ayrıca astronomiyle ilgilendi" — hepsi sayfasında doğrulandı. İlişki slugları: el-biruni, ibnu-n-nedim kanonik; umer-b-el-ferruhan, ibnul-kifti, ibnul-hasib, muhammed-b-umer-el-fariki listede yok (uydurma kebab-case). Yer bilgisi: GAS hiçbir yer vermez (Taberî nisbesi dışında; nisbe yer bildirimi olarak kullanılmadı) → şehir/rota boş doğru.

## 6. Açık şüpheler
- VII 169 başı (Türkçe pdf 167 = s. 147) taranmış görüntüde tamamen boş; el-Hasan b. Ca‘fer / el-Fârikî metni okunamadı (yalnız adaşı ilgilendirir).
- VII dizininin iki sütunlu OCR'si karışık; Mevâlid, Müdhal, Misâlât, Tahvîlü sinî'l-‘âlem için oğula ait dizin girişi doğrulanamadı.
- ad_kisa "Muhammed b. ‘Umer b. el-Ferruhân" (GAS yazımı); kanonik listede "Muhammed b. Ömer b. el-Ferruhân" — ana ajan teslimde karar versin.
- check.py istenen iğnelerle ('Ferruh|ferruh|FERRUH') 74 "isim yok" verir: hepsi metindeki "Ferruḫân" (ḫ) yazımından; iğnelere 'Ferruḫ|Farruh|Ferrûh' eklenince 98 sayfadan yalnız 3 sorun kalır: VII 123, 124 (İbnü'l-Hasîb adaş kaydı, doğal) ve VII 169 (sayfa işareti OCR'de yok).

## 7. Son sayılar
eser 12 (İktibas 1, Kayıp 11) · nüsha 0 · katkı 3 · ilişki 4 · tenkit 8 (önce 7) · adaş 3 (önce 1) · gas_dizin 11 (önce 8) · kuramsal_kopus 3 (önce 2) · kapsam.tsv 66 satır · son_kontrol: SORUN yok.

## Ana ajan son kontrolü
- ad_kisa kanonik listeye göre 'Muhammed b. Ömer b. el-Ferruhân' yapıldı (ad_tam GAS yazımıyla).
- check.py: 98 sayfa, 3 uyarı (VII 123–124 İbnü'l-Hasîb adaş kaydı; VII 169 el-Fârikî adaşı, sayfa işareti OCR'de yok) — gerekçeli.
- son_kontrol.py: şema/enum/coğrafya sorunu yok. GAS bu âlim için yer bildirmez; coğrafya alanları bilinçli olarak boş.
