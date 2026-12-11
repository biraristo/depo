#!/usr/bin/env python3
"""
GAS Dijital Bilim Tarihi Evreni — V6 Cloudflare Pages Statik Veri Derleyicisi.
alimler/<slug>/<slug>.json dosyalarını okuyarak ışık hızında açılan iki indeks üretir:
  1) site_data/manifest.json       (Katalog, Bilimsel Gelişme Süreçleri, Küresel Graf, Atlas, Backlinks)
  2) site_data/eserler_index.json  (Tüm âlimlerin tüm eserleri içinde anlık küresel arama indeksi)
"""
import datetime
import json
import os
import re

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALIMLER_DIR = os.path.join(REPO_ROOT, "alimler")
OUT_DIR = os.path.join(REPO_ROOT, "site_data")

BILIM_HATLARI = [
    ("matematik", "Matematik, Cebir & Geometri", ("matemat", "cebir", "geomet", "trigon", "aritmet", "sayı", "hesap", "oran")),
    ("astronomi", "Astronomi, Zîc & Aletler", ("astron", "zîc", "zic", "usturlap", "astroloj", "gnomon", "kozmolog", "yıldız", "gezegen")),
    ("fizik-optik", "Optik, Fizik & Meteoroloji", ("optik", "fizik", "meteor", "hidroloj", "envâ", "mekanik", "jeoloj", "yerbilim")),
    ("tip", "Tıp, Cerrahi & Eczacılık", ("tıp", "tip", "eczac", "farmak", "oftalmol", "anatom", "cerrah", "klinik", "beslenme")),
    ("kimya-botanik", "Kimya, Botanik & Zooloji", ("kimya", "simya", "botanik", "ziraat", "tarım", "zooloj", "hayvan", "bitki")),
    ("cografya", "Coğrafya & Haritacılık", ("coğraf", "cograf", "harita", "kartograf", "topograf", "jeodezi", "seyyah")),
]

# Bilinen ekstra koordinatlar (sehirler_koordinat.json eksiklerini tamamlar)
EXTRA_COORDS = {
    "Ramle": {"lat": 31.9292, "lon": 34.8656, "bolge": "Filistin"},
    "er-Remle": {"lat": 31.9292, "lon": 34.8656, "bolge": "Filistin"},
    "Denia": {"lat": 38.8408, "lon": 0.1057, "bolge": "Endülüs"},
    "Errecân": {"lat": 30.65, "lon": 50.25, "bolge": "Fars / Hûzistan"},
    "Saymera": {"lat": 30.45, "lon": 48.18, "bolge": "Irak / Basra"},
    "Mısır": {"lat": 30.0444, "lon": 31.2357, "bolge": "Mısır"},
    "Irak": {"lat": 33.3152, "lon": 44.3661, "bolge": "Irak"},
    "Sicilya": {"lat": 38.1157, "lon": 13.3615, "bolge": "Sicilya"},
    "Palermo": {"lat": 38.1157, "lon": 13.3615, "bolge": "Sicilya"},
    "Sebte": {"lat": 35.8894, "lon": -5.3213, "bolge": "Mağrib"},
    "Cürcân": {"lat": 36.8427, "lon": 54.4439, "bolge": "Taberistan"},
    "Tûs": {"lat": 36.486, "lon": 59.517, "bolge": "Horasan"},
    "Merâga": {"lat": 37.3919, "lon": 46.2391, "bolge": "Azerbaycan"},
    "Tuleytula": {"lat": 39.8628, "lon": -4.0273, "bolge": "Endülüs"},
    "İsfahan": {"lat": 32.6546, "lon": 51.6680, "bolge": "İran"},
    "İsfahân": {"lat": 32.6546, "lon": 51.6680, "bolge": "İran"},
    "Hemedan": {"lat": 34.7990, "lon": 48.5150, "bolge": "İran"},
    "Hemedân": {"lat": 34.7990, "lon": 48.5150, "bolge": "İran"},
    "Dînever": {"lat": 34.583, "lon": 47.433, "bolge": "Cibâl"},
    "Sâmerrâ": {"lat": 34.1959, "lon": 43.8857, "bolge": "Irak"},
    "Harran": {"lat": 36.865, "lon": 39.031, "bolge": "Cezîre"},
    "Harrân": {"lat": 36.865, "lon": 39.031, "bolge": "Cezîre"},
    "Rakka": {"lat": 35.950, "lon": 39.009, "bolge": "Cezîre"},
    "Kudüs": {"lat": 31.7683, "lon": 35.2137, "bolge": "Filistin"},
    "San‘â": {"lat": 15.3694, "lon": 44.1910, "bolge": "Yemen"},
    "Buhara": {"lat": 39.7747, "lon": 64.4286, "bolge": "Mâverâünnehir"},
    "Buhârâ": {"lat": 39.7747, "lon": 64.4286, "bolge": "Mâverâünnehir"},
    "Kayrevan": {"lat": 35.6781, "lon": 10.0963, "bolge": "İfrîkıyye"},
    "Kayrevân": {"lat": 35.6781, "lon": 10.0963, "bolge": "İfrîkıyye"},
    "Hîre": {"lat": 31.883, "lon": 44.483, "bolge": "Irak"},
    "Merv": {"lat": 37.663, "lon": 62.192, "bolge": "Horasan"},
    "Belh": {"lat": 36.756, "lon": 66.897, "bolge": "Horasan"},
    "Gazne": {"lat": 33.545, "lon": 68.417, "bolge": "Afganistan"},
    "Hârizm": {"lat": 41.55, "lon": 60.63, "bolge": "Hârizm"},
}


def extract_year(text: str):
    """Vefat/doğum metninden Miladî yılı (3-4 haneli) çıkarır."""
    if not text:
        return None
    m = re.search(r"/\s*(\d{3,4})", str(text))
    if m:
        return int(m.group(1))
    m2 = re.search(r"\b(7\d\d|8\d\d|9\d\d|10\d\d|11\d\d|12\d\d|13\d\d|14\d\d)\b", str(text))
    return int(m2.group(1)) if m2 else None


def detect_tracks(disiplinler: list, sablon: str):
    joined = " ".join(disiplinler or []).lower()
    tracks = []
    for key, _, kws in BILIM_HATLARI:
        if any(k in joined for k in kws):
            tracks.append(key)
    if not tracks:
        if sablon == "cografya":
            tracks.append("cografya")
        elif sablon == "doga-mat":
            tracks.append("matematik")
        else:
            tracks.append("filoloji-tarih")
    return tracks


def collect_cities(d: dict):
    cities = []
    seen = set()
    def add(c):
        if c and isinstance(c, str):
            c = c.strip()
            if c and c not in seen:
                seen.add(c)
                cities.append(c)
    g = d.get("cografya_ve_rota") or {}
    if isinstance(g.get("dogum_yeri"), dict):
        add(g["dogum_yeri"].get("sehir"))
    for item in (g.get("seyahat_rotasi") or []):
        if isinstance(item, dict):
            add(item.get("sehir"))
    for item in (g.get("faaliyet_merkezleri") or []):
        if isinstance(item, dict):
            add(item.get("sehir"))
    if isinstance(g.get("olum_yeri"), dict):
        add(g["olum_yeri"].get("sehir"))
    for c in (d.get("sehirler") or []):
        add(c)
    return cities


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    # Şehir koordinatları
    sehirler = dict(EXTRA_COORDS)
    sp = os.path.join(ALIMLER_DIR, "sehirler_koordinat.json")
    if os.path.exists(sp):
        raw_s = json.load(open(sp, "r", encoding="utf-8"))
        base_s = raw_s.get("sehirler", raw_s) if isinstance(raw_s, dict) else {}
        sehirler.update(base_s)

    # Sıra haritası
    sira_map = {}
    lp = os.path.join(ALIMLER_DIR, "ilk_100_alim.json")
    if os.path.exists(lp):
        for item in json.load(open(lp, "r", encoding="utf-8")):
            sira_map[item["id"]] = item.get("sira", 999)

    alimler_raw = {}
    cards = []
    global_works = []
    global_edges = []
    backlinks = {}
    routes = []

    slugs = sorted(
        d for d in os.listdir(ALIMLER_DIR)
        if os.path.isdir(os.path.join(ALIMLER_DIR, d))
        and os.path.exists(os.path.join(ALIMLER_DIR, d, f"{d}.json"))
    )
    slugs.sort(key=lambda s: (sira_map.get(s, 999), s))
    loaded_set = set(slugs)

    for idx, slug in enumerate(slugs, 1):
        sdir = os.path.join(ALIMLER_DIR, slug)
        jpath = os.path.join(sdir, f"{slug}.json")
        try:
            d = json.load(open(jpath, "r", encoding="utf-8"))
        except Exception as exc:
            print(f"[ATLANDI] {slug}: JSON okuma hatasi ({exc})")
            continue
        alimler_raw[slug] = d

        has_claude = os.path.exists(os.path.join(sdir, "claude_inceleme.md"))
        has_chatgpt = os.path.exists(os.path.join(sdir, "chatgpt_katki.md"))
        discs = d.get("disiplinler") or []
        tracks = detect_tracks(discs, d.get("sablon_tipi", ""))
        cities = collect_cities(d)
        vefat_yili = extract_year(d.get("vefat"))
        dogum_yili = extract_year(d.get("dogum"))
        eserler = d.get("eserler") or []
        katkilar = d.get("katkilar") or []
        iliskiler = d.get("iliskiler") or []
        nushalar = d.get("nusha_dagilimi") or []
        total_mss = sum(int(x.get("sayi") or 0) for x in nushalar if isinstance(x, dict))
        bib_total = sum(len(v) for v in (d.get("kaynakca") or {}).values() if isinstance(v, list))
        active_vols = sum(1 for c in (d.get("cilt_matrisi") or []) if isinstance(c, dict) and c.get("durum") != "yok")

        # Kuramsal kopuş özeti (Bilimsel Gelişme Süreçleri görünümü için)
        kopus_ozet = []
        for r in (d.get("kuramsal_kopus") or [])[:4]:
            if isinstance(r, dict):
                oz_key = next((k for k in r.keys() if k not in ("konu", "oncul", "modern", "sonraki", "gas")), None)
                kopus_ozet.append({
                    "konu": r.get("konu", ""),
                    "oncul": r.get("oncul", ""),
                    "katki": r.get(oz_key, "") if oz_key else "",
                    "modern": r.get("modern") or r.get("sonraki") or "",
                    "gas": r.get("gas", ""),
                })

        one_cikan = (d.get("one_cikan_katkilar") or [])[:3]

        cards.append({
            "id": slug,
            "sira": idx,
            "ad_kisa": d.get("ad_kisa", slug),
            "ad_tam": d.get("ad_tam", d.get("ad_kisa", slug)),
            "arapca_ad": d.get("arapca_ad", ""),
            "donem": d.get("donem", ""),
            "yuzyil_hicri": d.get("yuzyil_hicri"),
            "dogum": d.get("dogum", ""),
            "vefat": d.get("vefat", ""),
            "dogum_yili": dogum_yili,
            "vefat_yili": vefat_yili,
            "sablon_tipi": d.get("sablon_tipi", "polimat"),
            "madde_seviyesi": d.get("madde_seviyesi", "A"),
            "epigraf_ozet": d.get("epigraf_ozet", ""),
            "disiplinler": discs,
            "hatlar": tracks,
            "sehirler": cities,
            "eser_sayisi": len(eserler),
            "katki_sayisi": len(katkilar),
            "iliski_sayisi": len(iliskiler),
            "nusha_sayisi": total_mss,
            "kaynakca_sayisi": bib_total,
            "aktif_cilt": active_vols,
            "has_claude": has_claude,
            "has_chatgpt": has_chatgpt,
            "one_cikan": one_cikan,
            "kopus": kopus_ozet,
        })

        # Seyahat rotası (Atlas için)
        g = d.get("cografya_ve_rota") or {}
        rota_sehirler = [
            x.get("sehir") for x in (g.get("seyahat_rotasi") or [])
            if isinstance(x, dict) and x.get("sehir") in sehirler
        ]
        if len(rota_sehirler) >= 2:
            routes.append({"id": slug, "ad": d.get("ad_kisa", slug), "sehirler": rota_sehirler})

        # Küresel Eser Arama İndeksi
        for w in eserler:
            if isinstance(w, dict) and w.get("ad"):
                global_works.append({
                    "a": slug,
                    "an": d.get("ad_kisa", slug),
                    "ad": w.get("ad", ""),
                    "al": w.get("alan", ""),
                    "st": w.get("statu", ""),
                    "oz": (w.get("ozet") or "")[:160],
                    "g": w.get("gas", ""),
                })

        # Küresel İlişki Ağı + Ters Bağlantılar
        for r in iliskiler:
            if not isinstance(r, dict):
                continue
            tgt = r.get("hedef")
            if tgt in loaded_set and tgt != slug:
                global_edges.append({
                    "s": slug,
                    "t": tgt,
                    "k": r.get("kategori", "islam-etki"),
                    "tur": r.get("tur", ""),
                    "oz": (r.get("ozet") or "")[:180],
                    "g": r.get("gas", ""),
                })
                backlinks.setdefault(tgt, []).append({
                    "kaynak_id": slug,
                    "kaynak_ad": d.get("ad_kisa", slug),
                    "tur": r.get("tur", ""),
                    "ozet": r.get("ozet", ""),
                    "gas": r.get("gas", ""),
                })

    manifest = {
        "guncelleme": datetime.datetime.now().isoformat(timespec="seconds"),
        "istatistik": {
            "alim_sayisi": len(cards),
            "eser_sayisi": sum(c["eser_sayisi"] for c in cards),
            "katki_sayisi": sum(c["katki_sayisi"] for c in cards),
            "iliski_sayisi": sum(c["iliski_sayisi"] for c in cards),
            "nusha_sayisi": sum(c["nusha_sayisi"] for c in cards),
            "kaynakca_sayisi": sum(c["kaynakca_sayisi"] for c in cards),
            "ic_bag_sayisi": len(global_edges),
            "inceleme_sayisi": sum(1 for c in cards if c["has_claude"] or c["has_chatgpt"]),
        },
        "bilim_hatlari": [
            {"id": k, "ad": lbl} for k, lbl, _ in BILIM_HATLARI
        ] + [{"id": "filoloji-tarih", "ad": "Filoloji, Edebiyat & Tarih"}],
        "alimler": cards,
        "graf_kenarlar": global_edges,
        "backlinks": backlinks,
        "sehirler_koordinat": sehirler,
        "rotalar": routes,
    }

    m_path = os.path.join(OUT_DIR, "manifest.json")
    w_path = os.path.join(OUT_DIR, "eserler_index.json")
    with open(m_path, "w", encoding="utf-8") as mf:
        json.dump(manifest, mf, ensure_ascii=False, separators=(",", ":"))
    with open(w_path, "w", encoding="utf-8") as wf:
        json.dump(global_works, wf, ensure_ascii=False, separators=(",", ":"))

    print(f"[TAMAM] {len(cards)} alim derlendi -> {m_path} ({os.path.getsize(m_path)/1024:.1f} KB)")
    print(f"        {len(global_works)} eser indekslendi -> {w_path} ({os.path.getsize(w_path)/1024:.1f} KB)")
    print(f"        {len(global_edges)} ic baglanti | {len(routes)} seyahat rotasi")


if __name__ == "__main__":
    main()
