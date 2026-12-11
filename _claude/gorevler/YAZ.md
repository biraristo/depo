# Görev: Yeni âlim maddesini V5 kurallarına göre eksiksiz yaz

Sana bir âlim slug'ı verildi (`<slug>`). Bu âlimin GAS (Fuat Sezgin, *Arap-İslam Bilimler Tarihi*, I–XVII) maddesini sıfırdan, V5 JSON şemasına göre eksiksiz yazacaksın.

## Okuma sırası (tüm yollar depo köküne görelidir; başka dosya açma; PDF'ye bakma)
1. `ALIM_YAZMA_KURALLARI.md` satır 23–178 (§2 kurallar, §3 şema ve enum'lar, §4 slug kuralları). Bağlayıcıdır.
2. `_claude/is/<slug>/ana.txt`: âlimin GAS'taki ana madde(ler)i (büyük harfli başlıktan bir sonraki başlığa kadar, eser listesi ve yazmalar dahil) ve adın yoğun geçtiği bölümler. Tamamını oku.
3. `_claude/is/<slug>/dagilik.txt`: 17 cildin geri kalanındaki tekil geçişler (isim çevresinde pencere). Tamamını oku.
   - Gerekirse bir paragrafın tamamı için: `grep -n "<ifade>" metin/cilt_XX.md`, ardından Read ile yalnızca o bölge.
4. Slug için `alimler/ilk_100_alim.json` içindeki `id`'ler; şehirler için `alimler/sehirler_koordinat.json` anahtarları (`sehirler[]` yalnız bu anahtarlardan olur; listede olmayan şehir `cografya_ve_rota` içinde serbest yazılabilir).

## Sayfa ve atıf
- `[N]` = özgün GAS sayfası. Blok başlığındaki `s.<sayfa>` paragrafın başladığı sayfadır. Paragraf içinde `[N]` geçiyorsa, o noktadan sonrası N. sayfadır.
- Atıf biçimi her yerde `GAS V, 246–248; VI, 140` (cilt Roma rakamıyla). Türkçe baskı/PDF sayfası YAZMA. Cilt sonu dizin sayfalarına atıf verme; dizinin gösterdiği gövde sayfasına git.
- `biyografi[]` ve `ilmi_sahsiyet[]` her paragrafı, her katkı metni parantez içi `(GAS V, 247)` atfı taşır.

## İçerik kuralları (özet; asıl metin ALIM_YAZMA_KURALLARI.md)
- Yalnız GAS. Genel bilgiden tek tarih, yer, eser, yorum ekleme. GAS'ta yoksa "GAS'ta açıkça belirtilmiyor." yaz.
- Adaşları ayıkla (`adas_uyarisi[]`). Ana metne karıştırma. ana.txt'de adaşlara ait ayrı başlıklar olabilir (ör. aynı künyeli başka biri).
- **Eserler:** her eser/risale/mektup/şerh ayrı obje; GAS'taki tüm yazmalar (şehir, kütüphane, numara, varak, tarih) `nushalar[]` dizisinde birer string; `statu` yalnız 6 enum'dan biri. Kayıp/İktibas için nüansı `ozet`e yaz.
- **Katkılar:** üst sınır yok. GAS'ta anlatılan her ayrı bilimsel bulgu/yöntem/ispat/alet/gözlem/tercüme-şerh katkısı ayrı madde. `metin` 120–250 kelime; 4 kutu (`dayanak`+`dayanak_turu`, `onculler`, `ihtiyat_kaydi`, `sonraki_etki`) her biri 30–90 kelime, GAS'ta yoksa "GAS'ta belirtilmiyor." `alt_baslik` dolu.
- Yalnızca başlığı, yeri veya nüshası bilinen, içeriği GAS'ta anlatılmayan bir eser KATKI DEĞİLDİR; yalnız `eserler[]`e yazılır. Katkı, GAS'ın içerik, yöntem, sonuç veya değerlendirme olarak anlattığı somut bir bilimsel/ilmî iş olmalıdır.
- `iliskiler[].kategori` yalnız: `aile-ogrenci`, `oncul`, `polemik`, `islam-etki`, `bati`. `hedef` kebab-case slug.
- `kuramsal_kopus[]` anahtarları tam olarak: `konu`, `oncul`, `katki`, `modern`, `gas`.
- `cilt_matrisi`: 17 obje, `cilt` 1..17 sayı, `durum` yalnız `ana`/`var`/`yok`. `konu` değerleri sırayla: İslami İlimler; Şiir; Tıp & Zooloji; Simya & Kimya; Matematik; Astronomi; Astroloji & Met.; Sözlükbilim; Dilbilgisi; Mat. Coğrafya I; Mat. Coğrafya II; Haritalar; Coğrafya Müellif.; Beşeri Coğ. I; Beşeri Coğ. II; Edebiyat I; Edebiyat II. Ana maddenin olduğu cilt `ana`, adının geçtiği ciltler `var`, diğerleri `yok`.
- `kaynakca` 5 anahtar: `klasik`, `nesir_tercume`, `incelemeler`, `kataloglar`, `genel_tarihler` (alt alanlar §3.1'deki gibi; GAS'ın andığı kaynaklar).
- `gas_dizin[]`: âlimin geçtiği her gövde sayfası/aralığı bir kayıt (`gas`, `bolum`, `icerik`).
- `metodoloji_notu`: yalnız GAS'a dayanıldığını, varsa ana maddenin bulunmadığını/OCR boşluklarını belirt.
- `madde_seviyesi`: GAS'taki hacme göre A/B/C. `sablon_tipi`: matematikçiler için genellikle `doga-mat` (çok alanlıysa `polimat`).

## Çıktı
`_claude/is/<slug>/<slug>.json` (UTF-8, `ensure_ascii=False`, `indent=2`). Büyük olacağından bölüm bölüm yazabilirsin: önce iskelet, sonra Python ile alanları doldur. Depoya hiçbir şey yazma.

## Teslimden önce zorunlu denetim
`python3 _claude/araclar/tekdenetle.py _claude/is/<slug>/<slug>.json`
ŞEMA ve EK "temiz" olana kadar düzelt. SAYFA bölümünde listelenen atıflar (atıf verilen sayfada âlimin adı bulunamadı) için sayfayı kontrol et, yanlışsa düzelt. Adın geçmediği ama doğru olan sayfa (ör. eser listesinin devamı) kalabilir.

## Son mesajın
Tek satır: `<slug>: katkı=<n> eser=<n> ilişki=<n> denetim=<temiz|kalan sorun özeti>`
