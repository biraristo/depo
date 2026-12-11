# V5 Şema Uyum Düzeltmesi — 11 Aralık 2026 (Claude)

Mevcut 57 âlim maddesi `ALIM_YAZMA_KURALLARI.md` (V5 Anayasası) şemasına göre otomatik denetlendi ve şema hataları giderildi. **İçeriğe GAS dışı hiçbir bilgi eklenmedi.** Tarih, eser adı, nüsha veya atıf değiştirilmedi. Yalnızca alan adları, sabit değerler ve eksik alanlar düzeltildi. Değişen kararların gerekçesi aşağıdadır.

Düzeltmeden sonra 57 maddenin tamamı şema denetiminden hatasız geçiyor. Görüntüleyici (`index.html` = `GAS_Alimler_Goruntuleyici.html`) güncel verilerle yeniden üretildi.

## Yapılan düzeltmeler (sayılar)

| Konu | Sayı | Kural |
|---|---|---|
| `iliskiler[].kategori` enum dışı değer | 556 | Yalnız 5 değer: `aile-ogrenci`, `oncul`, `polemik`, `islam-etki`, `bati` |
| `eserler[].statu` enum dışı değer | 165 | Yalnız 6 değer; özgün nüans `ozet` başına yazıldı |
| Eksik `nushalar` / `nesir_tercume` alanı | 141 | Boş değerle eklendi (`sabit-b-kurre`) |
| `cilt_matrisi` | 57 madde | `cilt` Roma rakamı → sayı (1–17); `durum` "—", "tespit edilmedi" → `yok`; "atif", "kaynak" → `var` (153 hücre) |
| `kuramsal_kopus` | 57 madde | Âlime özgü 3. sütun anahtarı (`kindi`, `razi`, `alim` …) → `katki`; `sonraki` → `modern` |
| Boş `katkilar[].alt_baslik` | 62 | `ibn-sina` (26), `ibnul-heysem` (36): alt başlıklar katkının kendi metninden özetlendi |
| Boş `iliskiler[].hedef` slug'ı | 12 | Kebab-case slug üretildi; mevcut sluglar yeniden kullanıldı (`ebu-sehl-el-kuhi`, `benu-musa`, `ibn-ebi-usaybia`, `el-hakim-biemrillah`) |
| `sablon_tipi` enum dışı değer | 7 | Aşağıdaki tabloya bakınız |
| `yuzyil_hicri` metin ("4–5") | 2 | `ibn-sina`, `ibnul-heysem` → `5` (vefat yüzyılı; aralık `donem` alanında duruyor) |
| `durum.json` sayımları | 10 | `eser_sayisi` / `katki_sayisi` gerçek sayılarla eşitlendi |

`.md` dosyalarında da aynı değişiklikler yansıtıldı: şablon satırı, ilişki etiketleri, eser statü etiketleri ve alt başlıklar. Statü etiketinde özgün nüans parantez içinde korundu, örneğin `Mevcut (Yazma kaydı)`.

## Karar kuralları

### İlişki kategorisi
- **Hoca, öğrenci, aile, hami, saray çevresi, ders arkadaşı, muhatap ve düz "çağdaş"** → `aile-ogrenci`. Bu kategori, âlimin doğrudan kişisel ve ilmî çevresi olarak yorumlandı.
- **Kaynak aldığı, alıntıladığı, şerh ettiği önceki âlim veya antik yazar** → `oncul`.
- **Tenkit, reddiye, hiciv, eleştiri ilişkisi** → `polemik`.
- **Ondan yararlanan, alıntılayan, şerh eden, özetleyen sonraki İslam âlimleri ve klasik biyobibliyografik kaynaklar** (İbnü'n-Nedîm, Yâkût, Kıftî vb.) → `islam-etki`. Bu kuralın içine Farsça ve Türkçe mütercimler de girer.
- **Latince/İbranice mütercimler, Batılı takipçiler ve modern Batılı araştırmacılar** → `bati`.
- `tur` alanı hiç değiştirilmedi; ilişkinin özgün niteliği orada duruyor.
- Belirsiz olan yaklaşık 30 ilişki, `ozet` metni okunarak tek tek karara bağlandı. Örneğin `es-serahsi` maddesindeki "Kaynak Aldı" ilişkileri, sonraki müelliflerin es-Serahsî'den yararlanmasını anlatıyor; bu yüzden `islam-etki` oldu.

### Eser statüsü
- **Yazması bildirilen, ansiklopedinin (Şifâ/Necât) parçası olarak duran ve neşredilmiş eserler** → `Mevcut`.
- **Yalnız sonraki müelliflerin kullanımıyla bilinen eserler** → `İktibas`.
- **Nispeti tartışmalı veya muhtemel olan eserler** → `Şüpheli`.
- **Yalnız adı bilinen, yazması bildirilmeyen eserler** (Fihrist kaydı, "kaynaklarda anılan", "akıbeti belirsiz") → `Kayıp`. Bu kayıtların `ozet` alanının başına şu not eklendi: *"GAS bu eser için yazma bildirmez ve akıbetini ayrıca belirtmez; 'Kayıp' statüsü bu anlamda (bilinen nüshası yok) kullanılmıştır."* Böylece Sezgin'in açıkça "kayıp" demediği yerde bu yargı ona mal edilmemiş olur.
- Özgün statü ifadesi (örn. "Fihrist kaydı", "Yazışma") her eserin `ozet` alanının başında `Özgün kayıt türü: …` olarak korundu.
- `el-asmai` ve `el-merzubani` maddelerindeki "Belirsiz" kayıtları tek tek okundu:
  - Sonraki müellifin kullandığı belgelenenler → `İktibas`. Bunlar el-Asma‘î 40, 48, 51, 53 ve el-Merzübânî 17'dir.
  - GAS II'de dayanağı bulunmayan el-Asma‘î 54 → `Şüpheli`.
  - Kalanlar → `Kayıp`, yukarıdaki notla birlikte.

### Şablon tipi
| Madde | Eski | Yeni |
|---|---|---|
| ebu-hanife-ed-dineveri | filolog-ansiklopedist | polimat |
| ebubekir-er-razi | hekim-filozof | polimat |
| huneyn-b-ishak | mutercim-hekim | polimat (İshâk b. Huneyn ve Kustâ ile tutarlı) |
| el-asmai | filolog-şiir-râvîsi | dil-edebiyat |
| el-merzubani | edebiyat-tarihcisi-ve-kuramcisi | dil-edebiyat |
| ibnu-n-nedim | biyobibliyograf-kitapçı | dil-edebiyat |
| el-mesudi | tarihçi-coğrafyacı-ansiklopedist | cografya |

## Bu düzeltmenin kapsamı dışında kalanlar
- **Katkı sayısı:** 45 maddede 10 veya daha az katkı var. Yeni "üst sınır yok" kuralına göre bu maddeler eksik kalıyor. Bunu gidermek için her âlimin 17 ciltte yeniden taranması gerekir. Bu bir şema düzeltmesi değil, içerik genişletmesidir; madde madde ayrıca yapılmalıdır.
- **Kilitli klasörler:** Şu 8 klasör 10 Aralık'tan beri `claude_durum: "yaziliyor"` kilidinde duruyor ve içlerinde dosya yok: `ebu-maser-el-belhi`, `ebu-ubeyde`, `el-battani`, `el-muberred`, `el-vessa`, `ibn-dureyd`, `ibnus-sikkit`, `saleb`. Bu düzeltmede bu klasörlere dokunulmadı.
