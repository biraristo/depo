# CLAUDE.md — GAS Dijital Âlim Ansiklopedisi (devir belgesi)

Bu dosya, bu klasör bir Claude sohbetine eklendiğinde otomatik okunur. Son güncelleme: 11 Aralık 2026, Claude (Opus) oturumu.

## 1. Proje ne?
Fuat Sezgin'in 17 ciltlik *Geschichte des arabischen Schrifttums* (GAS, Türkçe baskı OCR metni `metin/`) külliyatına dayanan dijital âlim ansiklopedisi. Gemini, Claude ve ChatGPT ortak çalışır. Her âlim `alimler/<slug>/` klasöründedir: `<slug>.json` (V5 şeması, asıl veri), `<slug>.md` (okunabilir sürüm), `durum.json` (kim ne yaptı), isteğe bağlı `claude_inceleme.md` / `chatgpt_katki.md`. Görüntüleyici: `index.html` = `GAS_Alimler_Goruntuleyici.html` (tüm veri içine gzip+base64 olarak gömülü).

**Bağlayıcı kurallar: `ALIM_YAZMA_KURALLARI.md` (V5 Anayasası).** Özellikle: yalnız GAS'tan bilgi; atıflar özgün GAS sayfa numarasıyla (`[N]` işaretleri) `GAS V, 246–248; VI, 140`; katkılarda üst sınır yok ve 4 epistemik kutu; enum'lar sabit (ilişki kategorisi 5 değer, eser statüsü 6 değer, şablon 5 değer, cilt durumu ana/var/yok).

## 2. Kullanıcı tercihleri (önemli)
- Türkçe konuş; mobilden yazıyor, kısa ve net rapor ister.
- **Kota/token tasarrufu çok önemli.** Aynı anda çok ajan çalıştırma; **tek ajan, sırayla**. Yazımı Sonnet ajanına ver, denetimi betiklerle yap; ana modelin bağlamını küçük tut.
- "Kusursuz" ister: her maddeyi teslimden önce betikle denetle, birkaç katkıyı kaynak sayfayla karşılaştır.
- Ağır/pahalı bir işe girmeden önce kapsamı söyle; küçük düzeltmeleri doğrudan yap.

## 3. Mevcut durum (11 Aralık 2026 akşamı)
- 85 âlimin JSON'u var; hepsi şema denetiminden temiz geçiyor. İlk-100 listesinde 81 tamamlandı (+4 faz-2 dil âlimi).
- **Öncelikli 41 listesi** (`alimler/bilim_oncelikli_41.json`, `YAPILACAK_ALIMLER.md`): Matematik 12/12 ve Coğrafya 8/8 bitti. **Kalan 18:** Astronomi 10 (muhammed-b-umer-b-el-ferruhan, abdurrahman-es-sufi, ibn-yunus, ibnuz-zerkali, masaallah, sehl-b-bisr, el-mecriti, ibnus-semh, nasiruddin-et-tusi, ibnus-satir) ve Tıp/Botanik 8 (ali-b-abbas-el-mecusi, ez-zehravi, ali-b-isa-el-kehhal, ibn-rabben-et-taberi, ibn-maseveyh, sabur-b-sehl, ibnul-baytar, ibnun-nefis).
- `ahmed-b-yusuf` = depodaki `ibnud-daye` (aynı kişi, mükerrer kayıt) — yazma.
- **GitHub:** Bu oturumda push izni yoktu; yerel commit'ler kullanıcıya zip olarak verildi. Bu klasör GitHub'dan ileride olabilir. İlk iş: `git status`, `git fetch`, `git log HEAD..origin/main` ile uzak değişiklikleri kontrol et; çakışma varsa âlim dosyalarında içeriği koru, `README.md`/`YAPILACAK_ALIMLER.md` sayaçlarını birleşik duruma göre güncelle, görüntüleyiciyi `goruntuleyici.py` ile yeniden üret. Push yalnız kullanıcı isterse.

## 4. Araçlar (`_claude/araclar/`)
Tüm betikler yolları kendileri bulur (`yol.py`): DEPO = bu klasör, çalışma alanı = `_claude/is/` (git'e girmez). 17 cildin paragraf önbelleği ilk çalıştırmada `_claude/is/_cache.pkl` olarak kurulur. Çalıştırma: `python3 _claude/araclar/<betik>.py . <slug>` (depo kökünden).

| Betik | İş |
|---|---|
| `denetle.py .` | Tüm maddelerde V5 şema/enum/alan/durum.json denetimi (çıktı `---` sonrası boşsa temiz) |
| `tekdenetle.py <json>` | Tek madde: şema + şehir anahtarları + TR/PDF sayfa yasağı + katkı uzunluğu + atıf biçimi + sayfa-isim doğrulaması |
| `atifdogrula.py . <slug>...` | Her katkı/eser atfında atıf verilen sayfada âlimin adı geçiyor mu |
| `hamcikar.py . <slug>` | Yeni âlim için 17 ciltten çıkarım: `ana.txt` (büyük harfli başlıktan sonraki başlığa kadar ana madde) + `dagilik.txt` (diğer geçişler) |
| `mdyaz.py . <slug>` | JSON'dan `.md` üretir (el-kindi biçimi) |
| `yerlestir.py . <slug>` | `_claude/is/<slug>/<slug>.json` → depo; md, durum.json, liste durumları, görüntüleyici |
| `goruntuleyici.py .` | Görüntüleyicinin gömülü verisini tüm JSON'lardan yeniden üretir (âlim sayısı sayfada otomatik) |
| `cikar2.py`, `hazirla.py`, `birlestir.py`, `mdtasi.py` | Mevcut maddelere **katkı taraması** iş hattı (bkz. §6) |
| `kontrol.sh <slug>` | Yazılan maddenin hızlı özeti + denetim |
| `goruntuleyici_test.py` | Playwright ile görüntüleyiciyi açıp JS hatası arar (Chrome yolu sabit: `/usr/bin/google-chrome`) |
| `tek_seferlik/` | 11 Aralık'ta bir kez uygulanmış dönüşümler (enum düzeltme, TR/PDF → özgün sayfa çevirisi); tekrar çalıştırma |

Ajan görev dosyaları: `_claude/gorevler/YAZ.md` (yeni âlim yazımı), `GOREV.md` (katkı taraması), `GOREV2.md` (katkı taraması 2. tur).

## 5. Yeni âlim yazma iş hattı (Matematik grubunda kullanıldı)
1. `python3 _claude/araclar/hamcikar.py . <slug>` → `_claude/is/<slug>/ana.txt`, `dagilik.txt`. Çıktıdaki ANA MADDE başlıklarına bak: adaşları (aynı nisbe/künye) not et. Ana madde yoksa (ör. Ömer Hayyâm GAS'ın zaman sınırı dışında) ajana söyle.
2. Tek Sonnet ajanı: "`_claude/gorevler/YAZ.md` dosyasını oku ve <slug> için uygula" (+ adaş notları). Görev dosyalarındaki yollar depo köküne görelidir; ajana depo kökünün mutlak yolunu söyle.
3. `bash _claude/araclar/kontrol.sh <slug>`: ŞEMA/EK temiz olmalı; SAYFA uyarılarını sayfada doğrula. `!!` işaretli katkılar: yalnız eser başlığından ibaretse katkılardan çıkar (eser listesinde kalır).
4. 1–2 katkıyı kaynak sayfayla karşılaştır (grep ile).
5. `python3 _claude/araclar/yerlestir.py . <slug>` → `denetle.py .` → commit.
Maliyet: âlim başına ~110–245 bin ajan token'ı, 6–15 dk.

## 6. Mevcut maddelere bilimsel katkı taraması (yarım kaldı)
Amaç: "katkı üst sınırı yok" kuralı gereği eski maddelerde GAS'ta olup yazılmamış katkıları eklemek.
- Bitti (23): el-kindi es-serahsi el-biruni el-harizmi cabir-b-hayyan ibn-kuteybe el-farabi el-cahiz sabit-b-kurre huneyn-b-ishak ebubekir-er-razi ibn-sina ibnul-heysem ebu-hanife-ed-dineveri ihvan-i-safa abdulmelik-b-habib el-asmai ibnus-serrac ebu-said-ed-darir ebu-zeyd-el-belhi kusta-b-luka kusyar-b-lebban el-mesudi.
- **İkinci tur gerekli (11)** — ilk turda yalnız atıfsız sayfalar okundu, atıflı sayfalar (`kapsanan.txt`) okunmadı: el-kindi es-serahsi el-harizmi ibn-kuteybe el-farabi el-cahiz sabit-b-kurre ihvan-i-safa abdulmelik-b-habib ibnus-serrac ebu-said-ed-darir → `GOREV2.md`.
- **Hiç taranmadı (34):** el-mufaddal-b-seleme ibnud-daye ishak-b-huneyn el-merzubani el-hemdani es-siczi ebu-sehl-el-mesihi ebu-ziyad-el-kilabi ebu-ishak-es-sabi ebul-ayna ebus-sakr-el-kabisi ibnul-bazyar ibnul-cezzar kusacim lugde-el-isfahani yakub-b-tarik yahya-b-adi el-ahfes-el-asgar el-fergani el-hattabi el-musebbihi el-vezir-el-magribi ez-ziyadi es-saymeri es-serif-el-murtada es-serif-er-radi es-simsati ibn-hurdazbih ibn-miskeveyh ibn-vahsiyye ibnul-amid ibnus-saffar habes-el-hasib ibnu-n-nedim (+ başka modellerin sonradan eklediği maddeler).
- Akış: `cikar2.py . <slug>` (yeni.txt + kapsanan.txt) → `hazirla.py . <slug>` (mevcut.txt, kontrol.txt) → Sonnet ajanı `GOREV.md` → `_claude/is/<slug>/sonuc.json` → `birlestir.py . <slug>` → `atifdogrula.py` + `denetle.py` → commit. `kapsanan.txt` yalnız taramadan önce ≤10 katkısı olan maddeler için tutulur.

## 7. Dersler / tuzaklar
- **Adaşlar:** GAS'ta aynı künyeli ayrı maddeler var (ör. V, 304–306 "Ebû Caʿfer Muḥammed b. el-Ḥüseyn" ≠ Ebû Caʿfer el-Ḫâzin; İbn ʿAkîl ≠ Ebü'l-Vefâ; el-Kerhî ≠ el-Kerecî; Ahmed b. Yûsuf el-Ümevî ≠ İbnü'd-Dâye).
- **Ad varyantları:** `ilk_100_alim.json` `sorgu` kalıpları bazı biçimleri kaçırır (ör. "Ebû Naṣr b. ʿİrâk"). Yeni maddede ek varyant araması yap.
- **Dizin sayfaları:** Cilt sonu dizinlerinde de `[N]` var (ör. VI cildi gövdesi 482'de biter). Dizin sayfasına atıf verme.
- **OCR:** `[1969]` gibi yıllar sayfa işareti sanılabilir (>1500'ü yok say). Bazı sayfalar boş (Dîneverî VIII 169–170).
- **Türkçe baskı/PDF sayfası** yasak; 11 Aralık'ta 18 maddede ~2.900 atıf `[N]` eşlemesiyle özgün sayfaya çevrildi. Dizin/içindekiler atıfları (özgün karşılığı yok) bırakıldı.
- Yalnız başlığı bilinen eser **katkı değildir**.
- `md` dosyalarında "## 4. Öne Çıkan … Katkılar" bölümü ile "## 7. Bilimsel Katkılar" karışmasın (birlestir.py bunu artık ayırıyor).
- Gemini/ChatGPT paralel çalışıyor: aynı dosyaya dokunmadan önce `durum.json` ve uzak commit'leri kontrol et.
- Kullanıcının bilgisayarına köprü (device bridge) bu oturumda bağlı değildi; dosyalar sohbete zip olarak gönderildi.
