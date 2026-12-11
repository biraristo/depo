# JSON -> MD (el-kindi.md biçimi). Kullanım: mdyaz.py <depo> <slug>
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from yol import ARAC, DEPO, IS
import json, sys
R, slug = sys.argv[1], sys.argv[2]
j = json.load(open(f'{R}/alimler/{slug}/{slug}.json', encoding='utf-8'))
o = []
w = o.append
def L(x): return ', '.join(x) if isinstance(x, list) else (x or '')
def kv(d): return ' | '.join(f'**{k}:** {v}' for k, v in d.items())

w(f"# {j['ad_kisa']}")
w(f"**Tam Adı:** {j['ad_tam']}")
w(f"**Arapça:** {j['arapca_ad']}\n")
w("## 1. Kimlik ve Temel Bilgiler")
w(f"- **Kanonik Slug:** `{j['id']}`")
w(f"- **Madde Seviyesi / Şablon:** {j['madde_seviyesi']} / {j['sablon_tipi']}")
w(f"- **Lakaplar:** {L(j['lakaplar'])}")
w(f"- **Batı Kaynaklarındaki Adları:** {L(j['bati_adlari'])}")
w(f"- **Dönem:** {j['donem']}")
w(f"- **Hicrî Yüzyıl:** {j['yuzyil_hicri']}")
w(f"- **Doğum:** {j['dogum']}")
w(f"- **Vefat:** {j['vefat']}")
w(f"- **Şehirler:** {L(j['sehirler'])}")
w(f"- **Disiplinler:** {L(j['disiplinler'])}\n")
w(f"> {j['epigraf_ozet']}\n")
w(f"**Metodoloji Notu:** {j['metodoloji_notu']}\n")

c = j['cografya_ve_rota']
w("## 2. Coğrafya, Şehirler ve Hareket Rotası (Harita Verisi)")
for key, lab in (('dogum_yeri', 'Doğum Yeri'), ('olum_yeri', 'Ölüm Yeri')):
    d = c.get(key) or {}
    w(f"- **{lab}:** {d.get('sehir','')} ({d.get('bolge','')}) — {d.get('not','')} ({d.get('gas','')})")
w("\n### Faaliyet Merkezleri")
for f in c.get('faaliyet_merkezleri', []):
    w(f"- **{f.get('sehir','')}** ({f.get('bolge','')}, {f.get('donem','')}): {f.get('not','')} ({f.get('gas','')})")
w("\n### Seyahat / Hareket Rotası")
for i, f in enumerate(c.get('seyahat_rotasi', []), 1):
    w(f"{i}. **{f.get('sehir','')}** ({f.get('bolge','')}): {f.get('not','')} ({f.get('gas','')})")

w("\n## 3. Adaş (Homonim) Uyarıları — Karıştırılmaması Gereken Kişiler")
for a in j['adas_uyarisi']:
    w(f"- **{a.get('ad','')}** (`{a.get('id','')}`): {a.get('not','')} ({a.get('gas','')})")
if not j['adas_uyarisi']: w("- GAS'ta karıştırılma riski taşıyan bir adaş tespit edilmedi.")

w("\n## 4. Öne Çıkan Bilimsel / İlmî Katkılar")
for a in j['one_cikan_katkilar']:
    w(f"- **{a.get('baslik','')}** [{a.get('deger','')}]: {a.get('ozet','')}")

w("\n## 5. Biyografi")
for p in j['biyografi']: w(p + '\n')
w("## 6. İlmî Şahsiyet ve Yöntem")
for p in j['ilmi_sahsiyet']: w(p + '\n')

w("## 7. Bilimsel Katkılar (4 Kutulu Epistemik Analiz)")
for k in j['katkilar']:
    w(f"### 7.{k['no']} {k['baslik']} — *{k['alt_baslik']}* (`{k['alan']}`)")
    w(k['metin'] + '\n')
    w(f"- **Dayanak ({k['dayanak_turu']}):** {k['dayanak']}")
    w(f"- **Öncüllerle Karşılaştırma:** {k['onculler']}")
    w(f"- **Sezgin'in İhtiyat Kaydı:** {k['ihtiyat_kaydi']}")
    w(f"- **Sonraki Etkisi:** {k['sonraki_etki']}")
    w(f"- **GAS Atfı:** {k['gas']}\n")

w("## 8. Kuramsal Kopuş Tablosu")
for k in j['kuramsal_kopus']: w('- ' + kv(k))
w("\n## 9. Harita ve Görsel Belgeler")
for k in j['harita_belge']: w('- ' + kv(k))
if not j['harita_belge']: w("- GAS'ta bu âlime ait harita veya görsel belge kaydı yoktur.")

w(f"\n## 10. İlişkiler Ağı ({len(j['iliskiler'])} Bağlantı)")
for r in j['iliskiler']:
    w(f"- **{r.get('ad','')}** (`{r.get('hedef','')}`) — [{r.get('kategori','')} / {r.get('tur','')} | {r.get('alan','')}]: {r.get('ozet','')} ({r.get('gas','')})")

w(f"\n## 11. Eserler ve Yazma Nüshalar ({len(j['eserler'])} Eser)")
for e in j['eserler']:
    w(f"### {e['no']}. {e['ad']}")
    w(f"- **Alan:** {e['alan']} | **Statü:** {e['statu']} | **GAS:** {e['gas']}")
    w(f"- **İçerik:** {e['ozet']}")
    if e.get('nesir_tercume'): w(f"- **Neşir / Tercüme:** {e['nesir_tercume']}")
    n = e.get('nushalar') or []
    w(f"- **Yazma Nüshalar ({len(n)}):**" if n else "- **Yazma Nüshalar:** GAS'ta bildirilmiyor.")
    for x in n: w(f"  - {x}")
    w('')

w("## 12. Yazma Nüsha Şehir / Ülke Dağılımı")
for d in j['nusha_dagilimi']:
    w(f"- **{d.get('sehir','')}** ({d.get('ulke','')}) — {d.get('sayi','')} nüsha: {d.get('kutuphaneler','')}")
w("\n## 13. Beş Katmanlı Kaynakça")
for key, lab in (('klasik', 'Klasik Kaynaklar'), ('nesir_tercume', 'Neşir ve Tercümeler'), ('incelemeler', 'İncelemeler'), ('kataloglar', 'Kataloglar'), ('genel_tarihler', 'Genel Tarihler')):
    w(f"### {lab}")
    for x in j['kaynakca'].get(key, []): w('- ' + kv(x))
    w('')
w(f"## 14. Fuat Sezgin'in Kaynak Tenkitleri ve Tashihleri ({len(j['tenkitler'])})")
for t in j['tenkitler']: w(f"- **{t.get('baslik','')}** [{t.get('tur','')}]: {t.get('ozet','')} ({t.get('gas','')})")
w(f"\n## 15. GAS 17 Cilt Dizin ve Sayfa Dökümü ({len(j['gas_dizin'])} Kayıt)")
for g in j['gas_dizin']: w(f"- **GAS {g.get('gas','')}** ({g.get('bolum','')}): {g.get('icerik','')}")
w("\n## 16. 17 Ciltlik Varlık Matrisi")
w("| Cilt | Konu | Durum | Özet |\n|---|---|---|---|")
for c in j['cilt_matrisi']: w(f"| {c['cilt']} | {c.get('konu','')} | {c['durum']} | {c.get('ozet','')} |")
open(f'{R}/alimler/{slug}/{slug}.md', 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print(slug, 'md', sum(len(x) for x in o) // 1000, 'KB')
