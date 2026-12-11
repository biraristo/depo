# GAS Dijital Bilim Tarihi — Çoklu Yapay Zekâ Ortak Çalışma Klasörü (`alimler`)

Bu klasör **Gemini + Claude + ChatGPT** üçlü çalışma düzeni için tasarlanmıştır. Her âlimin kendine ait bağımsız alt klasörü vardır; böylece herhangi bir modeli doğrudan tek bir âlim üzerinde çalıştırabilirsiniz.

## Klasör Yapısı
```
alimler/
├── README_ORTAK_CALISMA.md   # Bu kılavuz
├── ilk_100_alim.json         # İlk 100 âlimin kanonik slug listesi
├── sehirler_koordinat.json   # Harita katmanı için şehir koordinat sözlüğü
└── <alim-slug>/              # Örn: el-kindi/, es-serahsi/, el-biruni/
    ├── <alim-slug>.md        # Gemini'nin 17 cilt GAS'tan ürettiği tam akademik makale (okuma & inceleme için)
    ├── <alim-slug>.json      # V5 yapılandırılmış site veri dosyası (harita, grafik, eser tablosu dahil)
    ├── durum.json            # Üçlü iş akışı takip fişi (Gemini / Claude / ChatGPT aşamaları)
    ├── claude_inceleme.md    # (Opsiyonel) Claude'un denetim, üslup ve tenkit notları
    └── chatgpt_katki.md      # (Opsiyonel) ChatGPT'nin ek çalışma/düzenleme çıktıları
```

## Üçlü Çalışma Protokolü
1. **Gemini (Derleme & Üretim):** 17 ciltlik Fuat Sezgin GAS külliyatını eksiksiz tarar, `<slug>.json` ve `<slug>.md` dosyalarını üretir.
2. **Claude (Akademik Denetim & Derinleştirme):** `<slug>.md` ve `<slug>.json` dosyalarını okur, eksiklik/tutarlılık/üslup kontrolü yapar; bulgularını `claude_inceleme.md` içine yazar veya doğrudan metni iyileştirip `durum.json` kaydını günceller.
3. **ChatGPT (Ek İşleme / Zenginleştirme):** İlgili âlim klasöründen dosyaları alır, talep edilen ek görevleri uygular ve `durum.json` kaydını günceller.

## Ortak Altın Kurallar
- **Kaynak Münhasırlığı:** Tarihî/biyografik/bilimsel olgular **yalnızca** Fuat Sezgin'in 17 ciltlik *Arap-İslam Bilimler Tarihi* (GAS I–XVII) eserine dayanır.
- **Kanonik Sluglar:** Âlimler arası bağlantılarda `ilk_100_alim.json` içindeki `id` değerleri (`[[slug|Ad]]`) korunur.
- **Sıfır Birleştirme:** Her eser `eserler` dizisinde tekil kayıt olarak tutulur.
