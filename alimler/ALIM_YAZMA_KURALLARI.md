# GAS Dijital Bilim Tarihi Evreni — Çoklu Yapay Zekâ Âlim Yazma Kuralları (V5 Anayasası)

> **KİMLER İÇİN:** Bu belge **Gemini, Claude, ChatGPT ve diğer tüm yapay zekâ modelleri** için bağlayıcı üretim şartnamesidir. Herhangi bir yapay zekâ bir âlim üzerinde çalışmaya başlamadan önce bu dosyayı baştan sona okumak ve **her bir maddesine harfiyen uymak** zorundadır.

---

## 1. Çalışmaya Başlamadan Önce Zorunlu Adımlar

1. **Çakışma Kontrolü:** Önce `alimler/<slug>/durum.json` dosyasını kontrol et.
   - Başka bir model bu âlimi `"tamamlandi"` olarak işaretlemişse veya inceleme/katkı yapmışsa, kullanıcı açıkça istemedikçe mevcut `.json` ve `.md` dosyalarının **üzerine yazma**.
   - Çalışmaya başlarken `durum.json` içinde kendi alanını `"devam_ediyor"`, bitirince `"tamamlandi"` yap.
2. **Referans Dosyalarını Oku:**
   - Kanonik slug listesi: `alimler/ilk_100_alim.json`
   - Şehir koordinat sözlüğü: `alimler/sehirler_koordinat.json`
   - Örnek altın standart çıktı: `alimler/el-kindi/el-kindi.json`
3. **17 Cildin Tamamını Tara:**
   - Kaynak dosyalar `metin/cilt_01.md` – `metin/cilt_17.md` (veya önceden ayrıştırılmış `taramalar/<slug>_ham_dosya.txt`).
   - Âlim yalnızca kendi ana maddesinin olduğu ciltte değil, **17 cildin tamamında** (gövde metni, dipnotlar, diğer âlim maddelerindeki atıflar ve cilt sonu dizinleri) taranmalıdır.
   - GAS metnindeki `[N]` köşeli parantezli sayılar **özgün Almanca GAS sayfa numaralarıdır**; cilt sonu dizinleri bu `[N]` numaralarına atıf yapar. Tüm atıflar bu özgün GAS numaralarıyla verilmelidir (`GAS VI, 151–154`).

---

## 2. Mutlak Bilimsel Kurallar (İhlal Edilemez)

### 2.1. Kaynak Münhasırlığı (Yalnızca GAS I–XVII)
- Tüm biyografik, tarihî, bilimsel, bibliyografik ve coğrafî bilgiler **YALNIZCA Fuat Sezgin'in 17 ciltlik *Arap-İslam Bilimler Tarihi* (GAS I–XVII)** eserinden alınır.
- Kendi genel kültüründen, Wikipedia'dan, TDV İslam Ansiklopedisi'nden veya başka kaynaklardan **tek bir tarih, doğum/ölüm yeri, eser adı, nüsha veya yorum EKLEMEK KESİNLİKLE YASAKTIR**.
- GAS'ta belirtilmeyen bir bilgi (örneğin doğum yeri) uydurulmaz; `"GAS'ta açıkça belirtilmiyor"` şeklinde kaydedilir.

### 2.2. Bilimsel Katkılarda ÜST SINIR YOKTUR (Sıfır Eksik, Sıfır Sıkıştırma)
- **KESİNLİKLE 8 veya 10 maddeyle sınırlama yapılmaz!**
- Âlimin 17 cilt boyunca geçen **ne kadar bilimsel, teknik, kuramsal, deneysel, gözlemsel, metodolojik, tıbbî, matematiksel, astronomik, coğrafî, filolojik, edebî veya tarihî katkısı varsa HEPSİ** tek tek ayrı madde (`katkilar[]` öğesi) olarak yazılır.
- Bir âlimin GAS'ta 6 özgün katkısı varsa 6'sı, 18 katkısı varsa 18'i, 36 katkısı varsa **36'sı da** eksiksiz yazılır.
- Farklı bilimsel bulguları "kısa tutmak için" tek bir başlık altında eritmek, özetleyip geçmek veya seçme yapmak **YASAKTIR**.
- Her katkı maddesi **uzun, derinlikli ve akademik** yazılmalı; mutlaka **4 epistemik analiz kutusunu** eksiksiz içermelidir:
  1. `dayanak` (+ `dayanak_turu`): Bu bilginin GAS'taki somut metin/nüsha/iktibas dayanağı nedir?
  2. `onculler`: Yunan, Hint, Fars, Süryani veya önceki İslam âlimleriyle karşılaştırması nedir?
  3. `ihtiyat_kaydi`: Fuat Sezgin'in bu konudaki şüphe, temkin, "henüz incelenmedi", "muhtemelen" veya kaynak tenkidi kaydı nedir?
  4. `sonraki_etki`: Sonraki İslam âlimlerine ve Latince/İbranice tercümeler yoluyla Batı bilim tarihine etkisi nedir?

### 2.3. Eser Envanterinde Sıfır Birleştirme
- `eserler[]` dizisinde **her eser, risale, mektup, şerh, tercüme, reddiye, kayıp kayıt, şüpheli veya reddedilen nispet AYRI BİR OBJE** olarak yazılır.
- "Diğer 12 tıp risalesi" gibi toplu/birleştirilmiş satırlar **KESİNLİKLE YASAKTIR**.
- Her eserin GAS'ta geçen **TÜM yazma nüshaları** (şehir, kütüphane, katalog/demirbaş no, varak, istinsah tarihi), neşirleri, tercümeleri ve içerik özeti eksiksiz aktarılır.

### 2.4. Adaş (Homonim) Temizliği
- Aynı nisbe, künye veya benzer isimle geçen farklı şahsiyetler (ör. *el-Kindî* maddesinde tarihçi *Ebû Ömer el-Kindî* veya filolog *İbnü's-Sikkît*) ana âlime **asla karıştırılmaz**.
- Tespit edilen tüm adaşlar `adas_uyarisi[]` dizisine kaydedilir ve ana metinden tamamen ayıklanır.

### 2.5. Uzun ve Akademik Üslup
- Biyografi (`biyografi[]`) ve İlmî Şahsiyet (`ilmi_sahsiyet[]`) bölümleri kuru özet şeklinde değil, GAS'taki tüm rivayetleri, tartışmaları, tarih varyantlarını, hoca-öğrenci-hami ilişkilerini ve metodolojik değerlendirmeleri içeren **uzun, akıcı, akademik Türkçe paragraflar** hâlinde yazılır.
- Her paragrafta ve her maddede parantez içi özgün GAS atfı zorunludur: `(GAS VI, 151–154)`.

---

## 3. Zorunlu V5 JSON Şeması ve Sabit Değerler

Tüm yapay zekâların çıktılarının tek HTML platformunda sıfır hatayla birleşebilmesi için aşağıdaki alan adları ve sabit değerler (`enum`) **birebir** korunmalıdır:

### 3.1. Zorunlu Kök Alanlar (24 Alan)
```json
{
  "id": "kanonik-slug",
  "ad_kisa": "Kısa Tanınan Ad",
  "ad_tam": "Tam Künye, İsim, Nesep ve Nisbe",
  "arapca_ad": "Arapça Tam Ad",
  "lakaplar": ["Lakap 1"],
  "bati_adlari": ["Latince/Batı Adı"],
  "madde_seviyesi": "A",
  "sablon_tipi": "polimat",
  "donem": "Dönem / Yüzyıl tanımı",
  "yuzyil_hicri": 3,
  "dogum": "Doğum tarihi ve yeri (GAS atfı)",
  "vefat": "Vefat tarihi ve yeri (GAS atfı)",
  "sehirler": ["Bağdat", "Kûfe"],
  "cografya_ve_rota": {
    "dogum_yeri": { "sehir": "Kûfe", "bolge": "Irak", "gas": "GAS II, 538", "not": "..." },
    "olum_yeri": { "sehir": "Bağdat", "bolge": "Irak", "gas": "GAS III, 244", "not": "..." },
    "faaliyet_merkezleri": [
      { "sehir": "Bağdat", "bolge": "Irak", "rol": "...", "donem": "...", "gas": "GAS X, 136" }
    ],
    "seyahat_rotasi": [
      { "sira": 1, "sehir": "Kûfe", "bolge": "Irak", "aciklama": "...", "gas": "GAS II, 538" }
    ]
  },
  "disiplinler": ["Astronomi", "Matematik"],
  "epigraf_ozet": "Âlimin bilim tarihindeki yerini özetleyen 2-3 cümlelik yoğun akademik giriş.",
  "metodoloji_notu": "Bu madde yalnızca Fuat Sezgin'in 17 ciltlik GAS külliyatına dayanır...",
  "adas_uyarisi": [
    { "id": "adas-slug", "ad": "Adaş Tam Adı", "not": "Ayrım açıklaması", "gas": "GAS ..." }
  ],
  "one_cikan_katkilar": [
    { "baslik": "Kısa Başlık", "deger": "Öne Çıkan Değer/İlklik", "ozet": "...", "gas": "GAS ..." }
  ],
  "biyografi": ["Uzun paragraf 1...", "Uzun paragraf 2..."],
  "ilmi_sahsiyet": ["Uzun paragraf 1...", "Uzun paragraf 2..."],
  "katkilar": [
    {
      "no": 1,
      "baslik": "Katkı Başlığı",
      "alt_baslik": "Açıklayıcı Alt Başlık",
      "alan": "Disiplin Adı",
      "metin": "Uzun, derinlikli, tüm GAS ayrıntılarını içeren akademik anlatım...",
      "dayanak_turu": "Mevcut Yazma / İktibas / Latince Tercüme / ...",
      "dayanak": "...",
      "onculler": "...",
      "ihtiyat_kaydi": "...",
      "sonraki_etki": "...",
      "gas": "GAS ..."
    }
  ],
  "kuramsal_kopus": [
    { "konu": "Problem Hattı", "oncul": "Öncül Kuram", "katki": "Âlimin Özgün Katkısı", "modern": "Modern/Sonraki Karşılık", "gas": "GAS ..." }
  ],
  "harita_belge": [
    { "kod": "Harita/Belge Kodu", "yazma": "Kütüphane/No", "baslik": "...", "aciklama": "...", "gas": "GAS ..." }
  ],
  "iliskiler": [
    { "hedef": "hedef-slug", "ad": "Hedef Âlim Adı", "tur": "Hoca / Öğrenci / Polemik / Öncül / Takipçi / Mütercim", "kategori": "aile-ogrenci", "alan": "Disiplin", "ozet": "GAS'taki somut ilişki detayı", "gas": "GAS ..." }
  ],
  "eserler": [
    {
      "no": 1,
      "ad": "Eserin Tam Adı",
      "alternatif_ad": "Varsa diğer adları",
      "alan": "Disiplin",
      "statu": "Mevcut",
      "ozet": "İçerik özeti",
      "nushalar": ["İstanbul, Ayasofya 4832, vr. 1a–10b (5./11. yy.)"],
      "nesir_tercume": "Neşir, tahkik ve tercüme bilgileri",
      "gas": "GAS ..."
    }
  ],
  "nusha_dagilimi": [
    { "sehir": "İstanbul", "ulke": "Türkiye", "sayi": 12, "kutuphaneler": "Ayasofya, Köprülü..." }
  ],
  "kaynakca": {
    "klasik": [{ "eser": "...", "nitelik": "Biyografi/Fihrist", "bilgi": "...", "gas": "GAS ..." }],
    "nesir_tercume": [{ "eser": "...", "dil": "Arapça/Almanca/...", "bilgi": "...", "gas": "GAS ..." }],
    "incelemeler": [{ "eser": "...", "nitelik": "Makale/Monografi", "konu": "...", "gas": "GAS ..." }],
    "kataloglar": [{ "eser": "...", "nitelik": "Yazma Kataloğu", "kapsam": "...", "gas": "GAS ..." }],
    "genel_tarihler": [{ "eser": "...", "nitelik": "Bilim Tarihi", "kapsam": "...", "gas": "GAS ..." }]
  },
  "tenkitler": [
    { "baslik": "Tenkit/Tashih Başlığı", "tur": "Kaynak Tenkidi / Öz-Tashih / Nispet Tashihi", "ozet": "...", "gas": "GAS ..." }
  ],
  "gas_dizin": [
    { "gas": "GAS VI, 151–155", "bolum": "Astronomi", "icerik": "Ana madde ve eser listesi" }
  ],
  "cilt_matrisi": [
    { "cilt": 1, "konu": "Kur'an İlimleri, Hadis, Tarih, Fıkıh, Kelam, Tasavvuf", "durum": "var", "ozet": "..." }
  ]
}
```

### 3.2. Kesin Sabit Değerler (`enum`) — ASLA DIŞINA ÇIKMA!
- **`madde_seviyesi`:** `"A"` (büyük polimat / ana madde), `"B"` (orta), `"C"` (kısa)
- **`sablon_tipi`:** YALNIZCA şu 5 değerden biri:
  - `"polimat"` | `"doga-mat"` | `"islami-ilimler"` | `"dil-edebiyat"` | `"cografya"`
- **`eserler[].statu`:** YALNIZCA şu 6 değerden biri:
  - `"Mevcut"` | `"İktibas"` | `"Tercüme"` | `"Kayıp"` | `"Şüpheli"` | `"Reddedilen"`
  - *(Özel nüanslar — örn. "Fihrist kaydı", "Ansiklopedi bölümü" — `statu` yerine `ozet` veya `nesir_tercume` içine yazılır!)*
- **`iliskiler[].kategori`:** YALNIZCA şu 5 değerden biri:
  - `"aile-ogrenci"` | `"oncul"` | `"polemik"` | `"islam-etki"` | `"bati"`
- **`cilt_matrisi`:** Her zaman **tam 17 öğe** (`cilt: 1` ... `cilt: 17`), `durum` değeri YALNIZCA `"ana"`, `"var"` veya `"yok"`.
- **`kuramsal_kopus`:** 3. sütun anahtarı standart olarak `"katki"`, 4. sütun `"modern"` olsun.
- **`cografya_ve_rota`:** Şehir adları mümkün olduğunca `alimler/sehirler_koordinat.json` içindeki standart Türkçe yazımla (örn. `"Bağdat"`, `"Kûfe"`, `"Basra"`, `"Kahire"`, `"Rey"`, `"Şîrâz"`, `"Nîşâbur"`, `"Kurtuba"`) eşleşmelidir.

---

## 4. Çapraz Bağlantı ve Kanonik Slug Kuralları

- Metin içi bağlantılarda (`biyografi`, `ilmi_sahsiyet`, `katkilar[].metin` ve epistemik kutular) daima `[[slug|Görünen Ad]]` biçimini kullan (ör. `[[el-kindi|el-Kindî]]`, `[[sabit-b-kurre|Sâbit b. Kurre]]`).
- İlk 100 âlim için `alimler/ilk_100_alim.json` içindeki `id` değerini **birebir** kullan.
- İlk 100 dışındaki şahıslar için tutarlı küçük harfli ASCII kebab-case slug kullan (Türkçe karakter, boşluk ve kesme işareti olmadan: `batlamyus`, `aristoteles`, `galenos`, `ibn-en-nefis`).

---

## 5. Klasör ve Dosya Teslim Protokolü

Her âlim kendi klasörüne (`alimler/<slug>/`) şu 3 zorunlu dosyayla kaydedilir:
1. **`<slug>.json`** — Yukarıdaki V5 şemasına %100 uyumlu yapılandırılmış veri dosyası.
2. **`<slug>.md`** — Aynı içeriğin eksiksiz, uzun, okunabilir akademik Markdown makalesi (hiçbir eser, nüsha veya katkı atlanmadan).
3. **`durum.json`** — Üçlü YZ takip fişi:
   ```json
   {
     "id": "<slug>",
     "ad": "<Ad>",
     "gemini_durum": "bekliyor | tamamlandi | atandi_claude | atandi_chatgpt",
     "claude_durum": "bekliyor | tamamlandi | incelendi",
     "chatgpt_durum": "bekliyor | tamamlandi | incelendi",
     "eser_sayisi": 0,
     "katki_sayisi": 0,
     "notlar": ""
   }
   ```
- İnceleme/denetim yapan ikinci model bulgularını aynı klasörde **`claude_inceleme.md`** veya **`chatgpt_katki.md`** olarak ekler ve `durum.json` kaydını günceller.

---

## 6. Teslim Öncesi 10 Maddelik Zorunlu Kalite Kontrol Listesi

Bir âlim maddesini "tamamlandı" diye işaretlemeden önce şu 10 soruyu **EVET** diye onaylamalısın:
1. 17 cildin tamamı (gövde + dipnotlar + dizin) tarandı mı?
2. Dışarıdan (GAS dışı) tek bir bilgi bile eklenmediğinden emin misin?
3. **GAS'ta geçen TÜM bilimsel/ilmî katkılar** (10 sınırı olmadan, ne kadar varsa hepsi!) ayrı ayrı ve 4 epistemik kutuyla yazıldı mı?
4. **GAS'ta geçen TÜM eserler** birleştirilmeden ayrı objeler olarak yazıldı mı ve `statu` değerleri sadece 6 geçerli enumdan mı seçildi?
5. Tüm yazma nüshaları (şehir, kütüphane, no, varak, tarih) ve `nusha_dagilimi` eklendi mi?
6. `cografya_ve_rota` (doğum, ölüm, faaliyet merkezleri, seyahat rotası) yalnızca GAS'a dayanarak dolduruldu mu?
7. Adaşlar (homonimler) ana metinden ayıklanıp `adas_uyarisi` içine yazıldı mı?
8. 5 katmanlı `kaynakca`, `tenkitler`, `gas_dizin` ve 17 ciltlik `cilt_matrisi` eksiksiz mi?
9. `sablon_tipi`, `eserler[].statu`, `iliskiler[].kategori` değerleri şema sabitlerine %100 uyuyor mu?
10. JSON sözdizimi geçerli mi ve `<slug>.json` + `<slug>.md` + `durum.json` birlikte kaydedildi mi?

---

## 7. Başka Bir Yapay Zekâyı Başlatmak İçin Hazır Kopyala-Yapıştır Komut

Yeni bir Claude / ChatGPT / Gemini oturumu açtığınızda şu tek paragrafı vermeniz yeterlidir:

```text
Çalışmaya başlamadan önce mutlaka `ALIM_YAZMA_KURALLARI.md` dosyasını baştan sona oku ve tüm kurallarına harfiyen uy.
Özellikle şu 4 noktaya azami dikkat et:
1) Yalnızca Fuat Sezgin'in 17 ciltlik GAS metinlerini (`metin/cilt_01.md`–`cilt_17.md`) kullan; dışarıdan tek bilgi ekleme.
2) Bilimsel katkılarda (`katkilar`) KESİNLİKLE 10 sınırı koyma — GAS'ta ne kadar bilimsel/ilmî katkı varsa HEPSİNİ ayrı madde ve 4 epistemik kutuyla uzun uzun yaz.
3) Her eseri ayrı obje yaz, `sablon_tipi` ve `eserler[].statu` sabitlerine birebir uy, `cografya_ve_rota` ve `[[slug|Ad]]` kanonik bağlantılarını eksiksiz doldur.
4) Çıktıyı `alimler/<slug>/` altına `<slug>.json`, `<slug>.md` ve `durum.json` olarak kaydet; mevcut başka model incelemelerinin üzerine yazma.

Şimdi sıradaki şu âlim(ler)i hazırla: [ÂLİM ADLARINI BURAYA YAZ]
```
