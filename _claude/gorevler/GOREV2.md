# Görev: Bir âlimin GAS'taki bilimsel katkılarını eksiksiz tamamla

Sana bir âlim slug'ı verildi (aşağıda `<slug>`). Amaç: Fuat Sezgin'in 17 ciltlik GAS'ında bu âlime ait olup maddede HENÜZ YAZILMAMIŞ bütün bilimsel/ilmî katkıları bulmak ve V5 formatında yazmak; mevcut katkılardaki hatalı atıfları düzeltmek.

## İKİNCİ TUR — Okuyacağın dosyalar (bu sırayla, başka dosya açma). mevcut.txt ilk turda eklenen katkıları da içerir; onları tekrar yazma.
1. `ALIM_YAZMA_KURALLARI.md` — yalnız §2 ve §4'ü oku (kurallar bağlayıcı).
2. `_claude/is/<slug>/mevcut.txt` — maddedeki mevcut katkıların özeti (no, başlık, alan, GAS, metnin başı) ve ilişkili slug listesi.
3. (Bu ikinci turda yeni.txt OKUNMAZ — ilk turda işlendi.) ~~yeni.txt~~ — 17 cildin tamamından, âlimin adının geçtiği ve mevcut katkılarda atıf verilmemiş paragraflar (veya isim çevresindeki pencereler). Her blok `=== GAS <cilt>, s.<sayfa>[→<paragrafta başlayan yeni sayfa>]` başlığıyla. Büyükse Read ile parça parça (offset/limit) oku; hepsini oku.
4. `_claude/is/<slug>/kapsanan.txt` — VARSA (yoksa atla): âlimin adının geçtiği ve mevcut katkılarda zaten atıf verilmiş sayfalardaki paragraflar. Bunları da baştan sona oku: mevcut katkılarda AYRI bir katkı olarak yazılmamış farklı bilimsel bulgular varsa `yeni_katkilar`a, mevcut katkıyı somut olarak genişletenleri `eklemeler`e yaz. Bir sayfanın atıflı olması oradaki her bulgunun yazıldığı anlamına gelmez.
5. `_claude/is/<slug>/kontrol.txt` — atıf verilen sayfada âlimin adı bulunamayan katkı/eser atıfları (varsa). Bunları doğrula.
Bir paragrafın tamamını görmen gerekirse: `grep -n "<ifade>" metin/cilt_XX.md` ve Read ile yalnız o bölgeyi aç. PDF'ye bakma.

## Sayfa numarası
`[N]` köşeli sayılar özgün GAS sayfa numarasıdır. Blok başlığındaki `s.<sayfa>` paragrafın başladığı özgün sayfadır; paragraf içinde `[N]` geçiyorsa o noktadan sonrası N. sayfadır. Atıf biçimi: `GAS VI, 151` / `GAS VI, 151–153; VII, 206` (cilt Roma rakamıyla). Türkçe baskı/PDF sayfası YAZMA.

## Neyi katkı sayacaksın
Âlimin kendisine ait, GAS'ta tarif edilen: kuram, yöntem, gözlem, ölçüm, deney, alet, hesap/çözüm, tasnif, ilklik, özgün eser içeriğinin bilimsel önemi, tercüme/şerh yoluyla yapılan bilimsel aktarım, filolojik/edebî/tarihî yöntem katkısı. Âlimin adının yalnızca kaynak olarak anılması ("X'e göre ...", "X, Kitâb s. 12") başka birinin katkısıdır; katkı SAYILMAZ. Adaşlara (aynı nisbe/künye) dikkat: emin değilsen alma.
Mevcut bir katkıyla aynı konuyu işleyen paragraf yeni katkı değildir; ama mevcut katkıda olmayan somut yeni bilgi veriyorsa `eklemeler` ile o katkıya ekle. Üst sınır YOK: ne kadar ayrı katkı varsa hepsini ayrı yaz; farklı bulguları tek başlıkta eritme.

## Kaynak münhasırlığı
Yalnız GAS metninde yazanı yaz. Genel bilginden tek tarih, eser, yorum ekleme. GAS'ta karşılığı yoksa kutuya "GAS'ta belirtilmiyor." yaz. Sezgin'in temkinli ifadelerini ("muhtemelen", "henüz incelenmedi") `ihtiyat_kaydi`na aktar.

## Çıktı: `_claude/is/<slug>/sonuc.json` (yalnız bu dosyayı yaz, depoya dokunma)
```json
{
  "yeni_katkilar": [
    {"baslik": "", "alt_baslik": "", "alan": "", "metin": "", "dayanak_turu": "", "dayanak": "",
     "onculler": "", "ihtiyat_kaydi": "", "sonraki_etki": "", "gas": "GAS ..."}
  ],
  "eklemeler": [ {"no": 3, "alan": "metin", "ek": "Eklenecek cümle(ler) (GAS VII, 245)."} ],
  "duzeltmeler": [ {"bolum": "katkilar|eserler", "no": 5, "alan": "gas", "eski": "aynen mevcut değer", "yeni": "doğru değer", "gerekce": "kısa"} ],
  "notlar": "en fazla 3 cümle: atlanan belirsizlikler, adaş ayıklamaları"
}
```
- `metin`: akademik Türkçe, 120–250 kelime, somut GAS ayrıntılarıyla, içinde parantezli atıf `(GAS VI, 151)`. Kutular 30–90 kelime. `dayanak_turu` örn. "Mevcut Yazma", "İktibas", "Sezgin'in değerlendirmesi".
- Başka âlimleri `[[slug|Ad]]` ile bağla; slug için `alimler/ilk_100_alim.json` içindeki `id`; listede yoksa ASCII kebab-case (ör. `batlamyus`).
- `duzeltmeler.eski` mevcut değerle BİREBİR aynı olmalı (mevcut.txt'den kopyala). Yalnız sayfada doğrulayarak düzelt.
- Sonuç geçerli JSON olmalı: yazdıktan sonra `python3 -c "import json;json.load(open('_claude/is/<slug>/sonuc.json'))"` ile kontrol et.

## Son mesajın
Tek satır: `<slug>: yeni=<n> ekleme=<n> düzeltme=<n>`. Başka açıklama yazma.
