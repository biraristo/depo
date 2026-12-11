/* GAS Dijital Bilim Tarihi Evreni — V6 Cloudflare Pages Uygulama Motoru */
(function () {
  let MANIFEST = null;
  let GLOBAL_WORKS = null;
  const SCHOLAR_CACHE = {};
  const REVIEW_CACHE = {};

  let activeTrackFilter = "all";
  let activeSurecTrack = "matematik";
  let activeGlobalGraphCat = "all";
  let selectedGraphNode = null;
  let activeAtlasCity = null;

  let currentScholar = null;
  let relFilter = "all";
  let bibFilter = "klasik";

  const catColors = {
    "aile-ogrenci": { stroke: "#1f6448", dark: "#67c49b", label: "Aile & Öğrenciler" },
    "oncul": { stroke: "#9a6d1f", dark: "#dfb35c", label: "Antik & Erken Öncüller" },
    "polemik": { stroke: "#8f2d2d", dark: "#e38282", label: "Polemik & Reddiye" },
    "islam-etki": { stroke: "#1b3a5c", dark: "#7ab3e8", label: "İslam Takipçileri" },
    "bati": { stroke: "#5a3a7a", dark: "#b997de", label: "Batı Aktarımı" }
  };

  function el(id) { return document.getElementById(id); }
  function isDark() { return document.documentElement.getAttribute("data-theme") === "dark"; }
  function catStroke(k) {
    const c = catColors[k] || catColors["islam-etki"];
    return isDark() ? c.dark : c.stroke;
  }
  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  function loadedSet() {
    if (!MANIFEST) return new Set();
    return new Set(MANIFEST.alimler.map(a => a.id));
  }

  function linkify(text) {
    const loaded = loadedSet();
    return esc(text).replace(/\[\[([a-z0-9-]+)\|([^\]]+)\]\]/g, (_, slug, label) => {
      const ok = loaded.has(slug);
      return `<span class="scholar-inline ${ok ? "loaded" : ""}" data-slug="${slug}" title="${ok ? "Tam maddeye git" : "Bağlantı detayı"}">${label}</span>`;
    });
  }

  function inlineMd(s) {
    return esc(s)
      .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
      .replace(/\*([^*]+)\*/g, "<em>$1</em>")
      .replace(/`([^`]+)`/g, "<code class='gas-code'>$1</code>");
  }

  function renderSimpleMarkdown(md) {
    if (!md) return "";
    const lines = md.split(/\r?\n/);
    let html = "", inUl = false;
    for (const raw of lines) {
      const line = raw.trimEnd();
      if (/^###\s+/.test(line)) { if (inUl) { html += "</ul>"; inUl = false; } html += `<h3>${inlineMd(line.replace(/^###\s+/, ""))}</h3>`; }
      else if (/^##\s+/.test(line)) { if (inUl) { html += "</ul>"; inUl = false; } html += `<h2>${inlineMd(line.replace(/^##\s+/, ""))}</h2>`; }
      else if (/^#\s+/.test(line)) { if (inUl) { html += "</ul>"; inUl = false; } html += `<h1>${inlineMd(line.replace(/^#\s+/, ""))}</h1>`; }
      else if (/^[-*]\s+/.test(line)) { if (!inUl) { html += "<ul>"; inUl = true; } html += `<li>${inlineMd(line.replace(/^[-*]\s+/, ""))}</li>`; }
      else if (/^---+$/.test(line.trim())) { if (inUl) { html += "</ul>"; inUl = false; } html += "<hr style='border:none;border-top:1px solid var(--border);margin:14px 0'/>"; }
      else if (line.trim() === "") { if (inUl) { html += "</ul>"; inUl = false; } }
      else { if (inUl) { html += "</ul>"; inUl = false; } html += `<p style="margin:6px 0">${inlineMd(line)}</p>`; }
    }
    if (inUl) html += "</ul>";
    return html;
  }

  // ==================== ROUTING ====================
  window.navigate = function (hash) {
    if (window.location.hash !== hash) {
      window.location.hash = hash;
    } else {
      handleRoute();
    }
  };

  function showOnly(viewId, navKey) {
    ["view-katalog", "view-surecler", "view-grafik", "view-atlas", "view-eser-ara", "view-alim"].forEach(id => {
      el(id).style.display = (id === viewId) ? "block" : "none";
    });
    document.querySelectorAll(".top-nav-btn").forEach(b => {
      b.classList.toggle("active", b.dataset.view === navKey);
    });
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  async function handleRoute() {
    if (!MANIFEST) return;
    const h = window.location.hash || "#/";
    if (h.startsWith("#/alim/")) {
      const slug = h.replace("#/alim/", "").split("?")[0].trim();
      showOnly("view-alim", "");
      await loadAndRenderScholar(slug);
    } else if (h === "#/surecler") {
      showOnly("view-surecler", "surecler");
      renderSurecler();
    } else if (h === "#/grafik") {
      showOnly("view-grafik", "grafik");
      renderGlobalGraph();
    } else if (h === "#/atlas") {
      showOnly("view-atlas", "atlas");
      renderAtlas();
    } else if (h === "#/eserler") {
      showOnly("view-eser-ara", "eser-ara");
      await ensureGlobalWorks();
      renderGlobalWorks();
    } else {
      showOnly("view-katalog", "katalog");
      renderCatalog();
    }
  }

  // ==================== VIEW 1: CATALOG ====================
  function initCatalogChrome() {
    const st = MANIFEST.istatistik;
    el("brand-sub").textContent = `Fuat Sezgin Külliyatı (I–XVII) · ${st.alim_sayisi} Âlim · ${st.eser_sayisi.toLocaleString("tr-TR")} Eser`;
    el("last-updated").textContent = `Son Derleme: ${(MANIFEST.guncelleme || "").replace("T", " ").slice(0, 16)}`;

    el("kpi-strip").innerHTML = `
      <div class="kpi-card"><div class="kpi-val">${st.alim_sayisi}</div><div class="kpi-lbl">Tamamlanan Âlim</div></div>
      <div class="kpi-card"><div class="kpi-val">${st.eser_sayisi.toLocaleString("tr-TR")}</div><div class="kpi-lbl">Tekil Eser Kaydı</div></div>
      <div class="kpi-card"><div class="kpi-val">${st.katki_sayisi}</div><div class="kpi-lbl">4-Kutulu Epistemik Katkı</div></div>
      <div class="kpi-card"><div class="kpi-val">${st.iliski_sayisi.toLocaleString("tr-TR")}</div><div class="kpi-lbl">Toplam Bilgi Bağı</div></div>
      <div class="kpi-card"><div class="kpi-val">${st.ic_bag_sayisi}</div><div class="kpi-lbl">Canlı İç Bağlantı</div></div>
      <div class="kpi-card"><div class="kpi-val">${st.nusha_sayisi.toLocaleString("tr-TR")}</div><div class="kpi-lbl">Yazma Nüshası</div></div>
    `;

    // Century select
    const centuries = [...new Set(MANIFEST.alimler.map(a => a.yuzyil_hicri).filter(Boolean))].sort((a, b) => a - b);
    el("cat-century").innerHTML = `<option value="all">Tüm Yüzyıllar (H.)</option>` +
      centuries.map(c => `<option value="${c}">Hicrî ${c}. Yüzyıl</option>`).join("");

    // Track chips
    const counts = { all: MANIFEST.alimler.length };
    MANIFEST.bilim_hatlari.forEach(t => {
      counts[t.id] = MANIFEST.alimler.filter(a => (a.hatlar || []).includes(t.id)).length;
    });
    el("cat-track-chips").innerHTML =
      `<button class="filter-chip active" data-tr="all" onclick="setTrackFilter('all')">Tümü (${counts.all})</button>` +
      MANIFEST.bilim_hatlari.map(t =>
        `<button class="filter-chip" data-tr="${t.id}" onclick="setTrackFilter('${t.id}')">${esc(t.ad)} (${counts[t.id] || 0})</button>`
      ).join("");

    // Quick scholar switcher
    el("quick-scholar-select").innerHTML = MANIFEST.alimler.map(a =>
      `<option value="${a.id}">#${a.sira} ${esc(a.ad_kisa)} (${a.eser_sayisi} eser)</option>`
    ).join("");
  }

  window.setTrackFilter = function (tr) {
    activeTrackFilter = tr;
    document.querySelectorAll("#cat-track-chips .filter-chip").forEach(b => b.classList.toggle("active", b.dataset.tr === tr));
    renderCatalog();
  };

  window.renderCatalog = function () {
    const q = (el("cat-search").value || "").toLowerCase().trim();
    const cent = el("cat-century").value;
    const sortBy = el("cat-sort").value;

    let list = MANIFEST.alimler.filter(a => {
      if (activeTrackFilter !== "all" && !(a.hatlar || []).includes(activeTrackFilter)) return false;
      if (cent !== "all" && String(a.yuzyil_hicri) !== cent) return false;
      if (q) {
        const hay = [a.ad_kisa, a.ad_tam, a.arapca_ad, a.donem, ...(a.disiplinler || []), ...(a.sehirler || [])].join(" ").toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    if (sortBy === "katki") list.sort((a, b) => b.katki_sayisi - a.katki_sayisi);
    else if (sortBy === "eser") list.sort((a, b) => b.eser_sayisi - a.eser_sayisi);
    else if (sortBy === "kronoloji") list.sort((a, b) => (a.vefat_yili || 9999) - (b.vefat_yili || 9999));
    else if (sortBy === "ad") list.sort((a, b) => a.ad_kisa.localeCompare(b.ad_kisa, "tr"));
    else list.sort((a, b) => a.sira - b.sira);

    el("cat-count").textContent = `${list.length} / ${MANIFEST.alimler.length} âlim gösteriliyor`;
    el("scholar-grid").innerHTML = list.map(a => {
      const aiBadges = [];
      if (a.has_claude) aiBadges.push("Claude İnceledi");
      if (a.has_chatgpt) aiBadges.push("ChatGPT Katkısı");
      return `
        <article class="scholar-card" onclick="navigate('#/alim/${a.id}')">
          <div>
            <div class="sc-top">
              <span class="badge badge-gold">${a.yuzyil_hicri ? "H. " + a.yuzyil_hicri + ". yy" : "GAS"}${a.vefat_yili ? " · ö. " + a.vefat_yili : ""}</span>
              <span class="sc-ar">${esc(a.arapca_ad || "")}</span>
            </div>
            <div class="sc-title">${esc(a.ad_kisa)}</div>
            <div class="sc-full">${esc(a.ad_tam)}</div>
            <div class="sc-epigraph">${esc((a.epigraf_ozet || "").slice(0, 155))}${(a.epigraf_ozet || "").length > 155 ? "…" : ""}</div>
          </div>
          <div class="sc-metrics">
            <span class="sc-pill gold">${a.katki_sayisi} katkı</span>
            <span class="sc-pill">${a.eser_sayisi} eser</span>
            <span class="sc-pill">${a.iliski_sayisi} bağ</span>
            ${(a.sehirler || []).slice(0, 2).map(s => `<span class="sc-pill">${esc(s)}</span>`).join("")}
            ${aiBadges.map(b => `<span class="sc-pill ai">${b}</span>`).join("")}
          </div>
        </article>`;
    }).join("");
  };

  // ==================== VIEW 2: BİLİMSEL GELİŞME SÜREÇLERİ ====================
  window.setSurecTrack = function (tr) {
    activeSurecTrack = tr;
    renderSurecler();
  };

  function renderSurecler() {
    el("track-selector").innerHTML = MANIFEST.bilim_hatlari.map(t => {
      const cnt = MANIFEST.alimler.filter(a => (a.hatlar || []).includes(t.id)).length;
      return `<button class="filter-chip ${activeSurecTrack === t.id ? "active" : ""}" onclick="setSurecTrack('${t.id}')">${esc(t.ad)} (${cnt})</button>`;
    }).join("");

    const scholars = MANIFEST.alimler
      .filter(a => (a.hatlar || []).includes(activeSurecTrack))
      .sort((a, b) => (a.vefat_yili || (a.yuzyil_hicri || 9) * 100 + 622) - (b.vefat_yili || (b.yuzyil_hicri || 9) * 100 + 622));

    el("timeline-body").innerHTML = scholars.map(a => {
      const kopusHtml = (a.kopus && a.kopus.length)
        ? `<div class="tl-kopus-grid">${a.kopus.map(k => `
            <div class="tl-kopus-card">
              <div class="konu">${esc(k.konu)}</div>
              <div class="arrow-flow">
                <span style="color:var(--ink-muted)">${esc((k.oncul || "").slice(0, 110))}</span>
                <strong style="color:var(--gold)"> → </strong>
                <strong>${esc((k.katki || "").slice(0, 140))}</strong>
                ${k.modern ? `<strong style="color:var(--emerald)"> → </strong><span>${esc(k.modern.slice(0, 110))}</span>` : ""}
              </div>
              <div class="gas-code" style="margin-top:5px">${esc(k.gas)}</div>
            </div>`).join("")}</div>`
        : (a.one_cikan && a.one_cikan.length)
          ? `<div class="tl-kopus-grid">${a.one_cikan.map(p => `
              <div class="tl-kopus-card">
                <div class="konu">${esc(p.baslik)} <span class="badge badge-gold" style="margin-left:4px">${esc(p.deger)}</span></div>
                <div class="arrow-flow">${esc(p.ozet)}</div>
                <div class="gas-code" style="margin-top:5px">${esc(p.gas)}</div>
              </div>`).join("")}</div>`
          : "";

      return `
        <div class="tl-item">
          <div class="tl-dot"></div>
          <div class="tl-head">
            <div>
              <span class="tl-name" onclick="navigate('#/alim/${a.id}')">${esc(a.ad_kisa)}</span>
              <span style="font-size:13px;color:var(--ink-muted);margin-left:8px">${esc(a.vefat || a.donem)}</span>
            </div>
            <div style="display:flex;gap:6px;flex-wrap:wrap">
              <span class="badge badge-gold">${a.katki_sayisi} epistemik katkı</span>
              <span class="badge badge-accent">${a.eser_sayisi} eser</span>
              <button class="pill-btn" onclick="navigate('#/alim/${a.id}')">Monografiyi Aç →</button>
            </div>
          </div>
          <p style="margin:4px 0 0;font-size:13.5px;color:var(--ink-soft)">${esc(a.epigraf_ozet)}</p>
          ${kopusHtml}
        </div>`;
    }).join("");
  }

  // ==================== VIEW 3: KÜRESEL BİLGİ GRAFİĞİ (CANVAS) ====================
  let graphNodes = [];
  let graphHovered = null;

  window.setGlobalGraphFilter = function (cat) {
    activeGlobalGraphCat = cat;
    document.querySelectorAll("[data-gcat]").forEach(b => b.classList.toggle("active", b.dataset.gcat === cat));
    drawGlobalGraph();
  };

  function renderGlobalGraph() {
    const canvas = el("global-graph-canvas");
    const rect = canvas.parentElement.getBoundingClientRect();
    const dpr = window.devicePixelRatio || 1;
    const W = Math.max(rect.width, 640), H = 600;
    canvas.width = W * dpr;
    canvas.height = H * dpr;
    canvas.style.width = W + "px";
    canvas.style.height = H + "px";

    const ctx = canvas.getContext("2d");
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

    // Compute degree for sizing & concentric ring layout
    const deg = {};
    MANIFEST.graf_kenarlar.forEach(e => {
      deg[e.s] = (deg[e.s] || 0) + 1;
      deg[e.t] = (deg[e.t] || 0) + 1;
    });
    const sorted = [...MANIFEST.alimler].sort((a, b) => (deg[b.id] || 0) - (deg[a.id] || 0));
    const cx = W / 2, cy = H / 2;

    graphNodes = sorted.map((a, idx) => {
      const ring = idx < 12 ? 0 : idx < 36 ? 1 : 2;
      const ringCount = ring === 0 ? Math.min(12, sorted.length) : ring === 1 ? Math.min(24, Math.max(sorted.length - 12, 1)) : Math.max(sorted.length - 36, 1);
      const localIdx = ring === 0 ? idx : ring === 1 ? idx - 12 : idx - 36;
      const rx = ring === 0 ? W * 0.16 : ring === 1 ? W * 0.31 : W * 0.44;
      const ry = ring === 0 ? H * 0.21 : ring === 1 ? H * 0.36 : H * 0.45;
      const angle = (2 * Math.PI * localIdx) / ringCount - Math.PI / 2 + ring * 0.28;
      return {
        id: a.id,
        ad: a.ad_kisa,
        x: cx + rx * Math.cos(angle),
        y: cy + ry * Math.sin(angle),
        r: Math.min(5.5 + Math.sqrt(deg[a.id] || 1) * 2.1, 14),
        deg: deg[a.id] || 0,
        track: (a.hatlar || ["filoloji-tarih"])[0],
        data: a,
      };
    });

    el("global-graph-stats").textContent = `${graphNodes.length} Âlim · ${MANIFEST.graf_kenarlar.length} Canlı İç Bağlantı`;
    drawGlobalGraph();

    canvas.onmousemove = (ev) => {
      const r = canvas.getBoundingClientRect();
      const mx = ev.clientX - r.left, my = ev.clientY - r.top;
      const hit = graphNodes.find(n => Math.hypot(n.x - mx, n.y - my) <= n.r + 5);
      if ((hit ? hit.id : null) !== (graphHovered ? graphHovered.id : null)) {
        graphHovered = hit || null;
        canvas.style.cursor = hit ? "pointer" : "grab";
        drawGlobalGraph();
      }
    };
    canvas.onclick = (ev) => {
      const r = canvas.getBoundingClientRect();
      const mx = ev.clientX - r.left, my = ev.clientY - r.top;
      const hit = graphNodes.find(n => Math.hypot(n.x - mx, n.y - my) <= n.r + 6);
      if (hit) {
        selectedGraphNode = hit.id;
        drawGlobalGraph();
        renderGraphInspector(hit);
      }
    };
  }

  function drawGlobalGraph() {
    const canvas = el("global-graph-canvas");
    if (!canvas || !graphNodes.length) return;
    const dpr = window.devicePixelRatio || 1;
    const W = canvas.width / dpr, H = canvas.height / dpr;
    const ctx = canvas.getContext("2d");
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, W, H);

    const nodeMap = Object.fromEntries(graphNodes.map(n => [n.id, n]));
    const focusId = (graphHovered && graphHovered.id) || selectedGraphNode;
    const edges = activeGlobalGraphCat === "all"
      ? MANIFEST.graf_kenarlar
      : MANIFEST.graf_kenarlar.filter(e => e.k === activeGlobalGraphCat);

    const neighbors = new Set();
    if (focusId) {
      neighbors.add(focusId);
      edges.forEach(e => { if (e.s === focusId) neighbors.add(e.t); if (e.t === focusId) neighbors.add(e.s); });
    }

    // Draw edges
    edges.forEach(e => {
      const a = nodeMap[e.s], b = nodeMap[e.t];
      if (!a || !b) return;
      const isFocus = focusId && (e.s === focusId || e.t === focusId);
      ctx.beginPath();
      ctx.moveTo(a.x, a.y);
      ctx.lineTo(b.x, b.y);
      ctx.strokeStyle = catStroke(e.k);
      ctx.globalAlpha = focusId ? (isFocus ? 0.85 : 0.06) : 0.22;
      ctx.lineWidth = isFocus ? 2 : 1;
      ctx.stroke();
    });

    // Draw nodes
    ctx.globalAlpha = 1;
    const inkColor = isDark() ? "#ede9df" : "#1a1815";
    const bgColor = isDark() ? "#161c25" : "#fffdf8";
    graphNodes.forEach(n => {
      const dimmed = focusId && !neighbors.has(n.id);
      ctx.globalAlpha = dimmed ? 0.18 : 1;
      ctx.beginPath();
      ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2);
      ctx.fillStyle = (n.id === selectedGraphNode || n.id === (graphHovered && graphHovered.id))
        ? (isDark() ? "#dfb35c" : "#9a6d1f")
        : (isDark() ? "#7ab3e8" : "#1b3a5c");
      ctx.fill();
      ctx.lineWidth = 2;
      ctx.strokeStyle = bgColor;
      ctx.stroke();

      if (!dimmed && (n.r >= 8.5 || neighbors.has(n.id) || !focusId && n.deg >= 5)) {
        ctx.font = `${n.id === focusId ? "700" : "600"} 11px Inter, sans-serif`;
        ctx.fillStyle = inkColor;
        ctx.textAlign = "center";
        ctx.fillText(n.ad, n.x, n.y - n.r - 5);
      }
    });
    ctx.globalAlpha = 1;
  }

  function renderGraphInspector(node) {
    const out = MANIFEST.graf_kenarlar.filter(e => e.s === node.id);
    const inc = MANIFEST.graf_kenarlar.filter(e => e.t === node.id);
    const nameMap = Object.fromEntries(MANIFEST.alimler.map(a => [a.id, a.ad_kisa]));

    el("graph-inspector").innerHTML = `
      <div class="ledger-title">Seçili Âlim</div>
      <div style="font-family:var(--font-serif);font-size:22px;font-weight:700;margin-bottom:4px">${esc(node.ad)}</div>
      <div style="font-size:12px;color:var(--ink-muted);margin-bottom:10px">${esc(node.data.donem)} · ${node.data.eser_sayisi} eser · ${node.data.katki_sayisi} katkı</div>
      <button class="top-nav-btn active" style="width:100%;margin-bottom:14px" onclick="navigate('#/alim/${node.id}')">Tam Monografiyi Aç →</button>
      <div class="ledger-title">Giden Bağlar (${out.length})</div>
      ${out.map(e => `
        <div style="padding:7px 0;border-bottom:1px dashed var(--border);font-size:12.5px;cursor:pointer" onclick="navigate('#/alim/${e.t}')">
          <strong>→ ${esc(nameMap[e.t] || e.t)}</strong> <span class="badge badge-outline" style="font-size:10px">${esc(e.tur)}</span>
          <div style="color:var(--ink-muted);font-size:11.5px;margin-top:2px">${esc(e.oz)}</div>
        </div>`).join("") || `<p style="font-size:12px;color:var(--ink-muted)">Kayıt yok.</p>`}
      <div class="ledger-title" style="margin-top:14px">Gelen Bağlar (${inc.length})</div>
      ${inc.map(e => `
        <div style="padding:7px 0;border-bottom:1px dashed var(--border);font-size:12.5px;cursor:pointer" onclick="navigate('#/alim/${e.s}')">
          <strong>← ${esc(nameMap[e.s] || e.s)}</strong> <span class="badge badge-outline" style="font-size:10px">${esc(e.tur)}</span>
          <div style="color:var(--ink-muted);font-size:11.5px;margin-top:2px">${esc(e.oz)}</div>
        </div>`).join("") || `<p style="font-size:12px;color:var(--ink-muted)">Kayıt yok.</p>`}
    `;
  }

  // ==================== VIEW 4: ATLAS ====================
  function renderAtlas() {
    const coords = MANIFEST.sehirler_koordinat || {};
    const cityScholars = {};
    MANIFEST.alimler.forEach(a => {
      (a.sehirler || []).forEach(c => {
        if (coords[c]) {
          cityScholars[c] = cityScholars[c] || [];
          cityScholars[c].push(a);
        }
      });
    });

    const W = 1040, H = 410;
    const minLon = -11, maxLon = 78, minLat = 13, maxLat = 45;
    const proj = (lon, lat) => [
      36 + ((lon - minLon) / (maxLon - minLon)) * (W - 72),
      H - 30 - ((lat - minLat) / (maxLat - minLat)) * (H - 60)
    ];

    let grid = "";
    for (let lon = 0; lon <= 75; lon += 15) {
      const [x] = proj(lon, minLat);
      grid += `<line x1="${x}" y1="18" x2="${x}" y2="${H-22}" stroke="var(--border)" stroke-dasharray="3 4" />`;
    }
    for (let lat = 15; lat <= 45; lat += 10) {
      const [, y] = proj(minLon, lat);
      grid += `<line x1="20" y1="${y}" x2="${W-20}" y2="${y}" stroke="var(--border)" stroke-dasharray="3 4" />`;
    }

    // Curved gold travel routes
    let routeSvg = "";
    (MANIFEST.rotalar || []).forEach(r => {
      for (let i = 0; i < r.sehirler.length - 1; i++) {
        const c1 = coords[r.sehirler[i]], c2 = coords[r.sehirler[i + 1]];
        if (!c1 || !c2) continue;
        const [x1, y1] = proj(c1.lon, c1.lat), [x2, y2] = proj(c2.lon, c2.lat);
        const mx = (x1 + x2) / 2, my = (y1 + y2) / 2 - 22;
        routeSvg += `<path d="M ${x1.toFixed(1)} ${y1.toFixed(1)} Q ${mx.toFixed(1)} ${my.toFixed(1)} ${x2.toFixed(1)} ${y2.toFixed(1)}" fill="none" stroke="var(--gold)" stroke-width="1.4" stroke-opacity="0.38" />`;
      }
    });

    let dots = "";
    Object.entries(cityScholars).sort((a, b) => a[1].length - b[1].length).forEach(([city, list]) => {
      const c = coords[city];
      const [x, y] = proj(c.lon, c.lat);
      const r = Math.min(5 + Math.sqrt(list.length) * 2.5, 19);
      const isAct = activeAtlasCity === city;
      dots += `
        <g class="atlas-node" data-city="${esc(city)}" style="cursor:pointer">
          <circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r}" fill="${isAct ? "var(--crimson)" : "var(--accent)"}" fill-opacity="0.82" stroke="var(--surface)" stroke-width="2" />
          <text x="${x.toFixed(1)}" y="${(y - r - 4).toFixed(1)}" text-anchor="middle" fill="var(--ink)" font-size="11" font-weight="${isAct || list.length >= 4 ? "700" : "500"}">${esc(city)} (${list.length})</text>
        </g>`;
    });

    el("atlas-svg-wrap").innerHTML = `
      <svg viewBox="0 0 ${W} ${H}" width="100%" height="${H}" style="display:block;min-width:740px">
        <rect x="0" y="0" width="${W}" height="${H}" rx="12" fill="var(--surface-2)" />
        ${grid}
        <text x="54" y="38" fill="var(--ink-muted)" font-size="11" font-weight="600">ENDÜLÜS · MAĞRİB</text>
        <text x="330" y="38" fill="var(--ink-muted)" font-size="11" font-weight="600">MISIR · ŞAM · ANADOLU</text>
        <text x="580" y="38" fill="var(--ink-muted)" font-size="11" font-weight="600">IRAK · İRAN</text>
        <text x="800" y="38" fill="var(--ink-muted)" font-size="11" font-weight="600">HORASAN · MÂVERÂÜNNEHİR · HİND</text>
        ${routeSvg}
        ${dots}
      </svg>`;

    el("atlas-svg-wrap").querySelectorAll(".atlas-node").forEach(n => {
      n.addEventListener("click", () => {
        activeAtlasCity = n.dataset.city;
        renderAtlas();
      });
    });

    if (activeAtlasCity && cityScholars[activeAtlasCity]) {
      const list = cityScholars[activeAtlasCity];
      el("atlas-city-panel").innerHTML = `
        <div class="graph-shell">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px">
            <h2 class="sec-heading" style="border:none;margin:0;padding:0">${esc(activeAtlasCity)} — ${list.length} Âlim</h2>
            <button class="pill-btn" onclick="activeAtlasCity=null;renderAtlas()">Seçimi Temizle</button>
          </div>
          <div class="city-detail-grid">
            ${list.map(a => `
              <div class="rel-card" onclick="navigate('#/alim/${a.id}')">
                <div style="font-family:var(--font-serif);font-size:18px;font-weight:700;margin-bottom:3px">${esc(a.ad_kisa)}</div>
                <div style="font-size:12px;color:var(--ink-muted);margin-bottom:6px">${esc(a.donem)} · ${a.eser_sayisi} eser · ${a.katki_sayisi} katkı</div>
                <div style="font-size:12.5px;color:var(--ink-soft)">${esc((a.epigraf_ozet || "").slice(0, 120))}…</div>
              </div>`).join("")}
          </div>
        </div>`;
    } else {
      const topCities = Object.entries(cityScholars).sort((a, b) => b[1].length - a[1].length).slice(0, 12);
      el("atlas-city-panel").innerHTML = `
        <div class="graph-shell">
          <h2 class="sec-heading" style="border:none;margin:0 0 12px;padding:0">En Yoğun İlim Merkezleri</h2>
          <div class="city-grid">
            ${topCities.map(([c, l]) => `
              <div class="city-row" onclick="selectAtlasCity('${esc(c)}')">
                <div class="city-top"><span>${esc(c)}</span><span style="color:var(--accent)">${l.length} âlim</span></div>
                <div class="bar-track"><div class="bar-fill" style="width:${(l.length / topCities[0][1].length * 100).toFixed(1)}%"></div></div>
                <div class="city-libs">${l.slice(0, 4).map(x => esc(x.ad_kisa)).join(", ")}${l.length > 4 ? "…" : ""}</div>
              </div>`).join("")}
          </div>
        </div>`;
    }
  }
  window.selectAtlasCity = function (c) { activeAtlasCity = c; renderAtlas(); };

  // ==================== VIEW 5: GLOBAL WORKS SEARCH ====================
  async function ensureGlobalWorks() {
    if (GLOBAL_WORKS) return;
    const res = await fetch("site_data/eserler_index.json");
    GLOBAL_WORKS = await res.json();
  }

  window.renderGlobalWorks = function () {
    if (!GLOBAL_WORKS) return;
    const q = (el("gw-search").value || "").toLowerCase().trim();
    const st = el("gw-status").value;
    const filtered = GLOBAL_WORKS.filter(w => {
      if (st !== "all" && w.st !== st) return false;
      if (q && !(w.ad + " " + w.an + " " + w.al + " " + w.oz + " " + w.g).toLowerCase().includes(q)) return false;
      return true;
    });
    el("gw-count").textContent = `${filtered.length.toLocaleString("tr-TR")} / ${GLOBAL_WORKS.length.toLocaleString("tr-TR")} eser`;
    const slice = filtered.slice(0, 180);
    el("gw-tbody").innerHTML = slice.map(w => {
      const stCls = ["Mevcut", "İktibas", "Tercüme", "Kayıp", "Şüpheli", "Reddedilen"].includes(w.st) ? `st-${w.st}` : "st-İktibas";
      return `
        <tr style="cursor:pointer" onclick="navigate('#/alim/${w.a}')">
          <td style="font-weight:700;white-space:nowrap;color:var(--accent)">${esc(w.an)}</td>
          <td>
            <div style="font-family:var(--font-serif);font-size:15px;font-weight:700">${esc(w.ad)}</div>
            <div style="font-size:12px;color:var(--ink-muted)">${esc(w.oz)}</div>
          </td>
          <td style="white-space:nowrap;color:var(--ink-muted)">${esc(w.al)}</td>
          <td><span class="st ${stCls}">${esc(w.st || "-")}</span></td>
          <td class="gas-code">${esc(w.g)}</td>
        </tr>`;
    }).join("") + (filtered.length > 180 ? `<tr><td colspan="5" style="text-align:center;color:var(--ink-muted);padding:14px">İlk 180 sonuç gösteriliyor — daha spesifik arama yapın (${filtered.length} eşleşme).</td></tr>` : "");
  };

  // ==================== VIEW 6: SCHOLAR MONOGRAPH ====================
  async function loadAndRenderScholar(slug) {
    el("alim-loader").style.display = "block";
    el("alim-content").style.display = "none";
    el("quick-scholar-select").value = slug;

    try {
      if (!SCHOLAR_CACHE[slug]) {
        const res = await fetch(`alimler/${slug}/${slug}.json`);
        if (!res.ok) throw new Error(`Âlim bulunamadı: ${slug}`);
        SCHOLAR_CACHE[slug] = await res.json();
      }
      if (!REVIEW_CACHE[slug]) {
        const card = MANIFEST.alimler.find(a => a.id === slug);
        const rev = {};
        if (card && card.has_claude) {
          const r = await fetch(`alimler/${slug}/claude_inceleme.md`);
          if (r.ok) rev.claude = await r.text();
        }
        if (card && card.has_chatgpt) {
          const r = await fetch(`alimler/${slug}/chatgpt_katki.md`);
          if (r.ok) rev.chatgpt = await r.text();
        }
        REVIEW_CACHE[slug] = rev;
      }
      currentScholar = SCHOLAR_CACHE[slug];
      relFilter = "all";
      bibFilter = "klasik";
      renderScholarView(currentScholar, REVIEW_CACHE[slug] || {});
      el("alim-loader").style.display = "none";
      el("alim-content").style.display = "block";
      switchTab("monografi");
    } catch (e) {
      el("alim-loader").innerHTML = `<p style="color:var(--crimson)">${esc(e.message)}</p><button class="pill-btn" onclick="navigate('#/')">Kataloğa Dön</button>`;
    }
  }

  function renderScholarView(A, rev) {
    document.title = `${A.ad_kisa} — GAS Bilim Tarihi Evreni`;

    const dbBar = el("disambig-bar");
    if (A.adas_uyarisi && A.adas_uyarisi.length) {
      dbBar.style.display = "flex";
      dbBar.innerHTML = `<span class="disambig-label">Adaş Ayrımı:</span>
        <span style="color:var(--ink-muted)">Bu madde <strong>${esc(A.ad_tam)}</strong> hakkındadır. Karıştırılmamalıdır:</span>` +
        A.adas_uyarisi.map((x, i) => `<button class="pill-btn" data-adas="${i}">${esc((x.ad || "").split(" (")[0])}</button>`).join("");
      dbBar.querySelectorAll("[data-adas]").forEach(b => {
        b.addEventListener("click", () => {
          const item = A.adas_uyarisi[Number(b.dataset.adas)];
          openModal("Adaş / Farklı Şahsiyet", item.ad, item.not, item.gas, "/alim/" + (item.id || ""));
        });
      });
    } else {
      dbBar.style.display = "none";
    }

    el("hero-arabic").textContent = A.arapca_ad || "";
    el("hero-title").textContent = A.ad_tam || A.ad_kisa;
    el("hero-epigraph").textContent = A.epigraf_ozet || "";
    el("hero-method").textContent = A.metodoloji_notu || "Kaynak: Yalnızca Fuat Sezgin, Arap-İslam Bilimler Tarihi (GAS I–XVII).";
    el("hero-badges").innerHTML = `
      <span class="badge badge-accent">Seviye ${esc(A.madde_seviyesi || "A")} · ${esc(A.sablon_tipi || "polimat")}</span>
      <span class="badge badge-gold">${esc(A.donem || "")}</span>
      ${(A.bati_adlari && A.bati_adlari.length) ? `<span class="badge badge-outline">Batı'da: ${esc(A.bati_adlari.join(", "))}</span>` : ""}
    `;
    el("hero-tags").innerHTML = (A.disiplinler || []).map(d => `<span class="tag">${esc(d)}</span>`).join("");

    const totalMss = (A.nusha_dagilimi || []).reduce((s, x) => s + (Number(x.sayi) || 0), 0);
    const activeVols = (A.cilt_matrisi || []).filter(c => c.durum && c.durum !== "yok").length;
    el("hero-ledger").innerHTML = `
      <div class="ledger-title">Arşiv Künyesi</div>
      <div class="ledger-row"><span class="ledger-k">Lakap</span><span class="ledger-v">${esc((A.lakaplar || ["-"])[0])}</span></div>
      <div class="ledger-row"><span class="ledger-k">Doğum</span><span class="ledger-v">${esc(A.dogum || "-")}</span></div>
      <div class="ledger-row"><span class="ledger-k">Vefat</span><span class="ledger-v">${esc(A.vefat || "-")}</span></div>
      <div class="ledger-row"><span class="ledger-k">Merkezler</span><span class="ledger-v">${esc((A.sehirler || []).join(" · ") || "-")}</span></div>
      <div class="ledger-row"><span class="ledger-k">GAS Kapsamı</span><span class="ledger-v">${activeVols} / 17 Cilt</span></div>
      <div class="ledger-row"><span class="ledger-k">Kodlanmış Eser</span><span class="ledger-v">${(A.eserler || []).length} kayıt</span></div>
      <div class="ledger-row"><span class="ledger-k">Yazma Nüshası</span><span class="ledger-v">${totalMss} nüsha / ${(A.nusha_dagilimi || []).length} şehir</span></div>
      <div class="ledger-row"><span class="ledger-k">Bilgi Grafiği Bağı</span><span class="ledger-v">${(A.iliskiler || []).length} âlim/ekol</span></div>
    `;

    el("hero-pillars").innerHTML = (A.one_cikan_katkilar || []).map(p => `
      <div class="pillar">
        <div>
          <div class="pillar-val">${esc(p.deger || "")}</div>
          <div class="pillar-title">${esc(p.baslik || "")}</div>
        </div>
        <p class="pillar-desc">${esc(p.ozet || "")}</p>
        <div class="gas-code">${esc(p.gas || "")}</div>
      </div>`).join("");

    const bl = (MANIFEST.backlinks || {})[A.id] || [];
    el("cnt-rel").textContent = (A.iliskiler || []).length + (bl.length ? ` + ${bl.length}` : "");
    el("cnt-works").textContent = (A.eserler || []).length;
    el("cnt-mss").textContent = totalMss;
    el("cnt-bib").textContent = Object.values(A.kaynakca || {}).reduce((s, arr) => s + (Array.isArray(arr) ? arr.length : 0), 0);

    const revCount = (rev.claude ? 1 : 0) + (rev.chatgpt ? 1 : 0);
    el("tab-inceleme").style.display = revCount ? "inline-flex" : "none";
    el("cnt-rev").textContent = revCount;

    el("toc-contribs").innerHTML = (A.katkilar || []).map(k => `<li><a href="#katki-${k.no}">${k.no}. ${esc(k.baslik)}</a></li>`).join("");
    el("bio-body").innerHTML = (A.biyografi || []).map(p => `<p>${linkify(p)}</p>`).join("");
    el("sahsiyet-body").innerHTML = (A.ilmi_sahsiyet || []).map(p => `<p>${linkify(p)}</p>`).join("");

    const g = A.cografya_ve_rota || {};
    const dy = g.dogum_yeri ? `${esc(g.dogum_yeri.sehir)} (${esc(g.dogum_yeri.bolge || "-")}) — ${esc(g.dogum_yeri.not || "")} <span class="gas-code">${esc(g.dogum_yeri.gas || "")}</span>` : "GAS'ta açıkça belirtilmiyor.";
    const oy = g.olum_yeri ? `${esc(g.olum_yeri.sehir)} (${esc(g.olum_yeri.bolge || "-")}) — ${esc(g.olum_yeri.not || "")} <span class="gas-code">${esc(g.olum_yeri.gas || "")}</span>` : "GAS'ta açıkça belirtilmiyor.";
    const rotaHtml = (g.seyahat_rotasi || []).map((r, i) =>
      `${i > 0 ? `<span class="geo-arrow">→</span>` : ""}<div class="geo-step"><strong>${esc(r.sehir)}</strong><div style="font-size:11px;color:var(--ink-muted)">${esc(r.aciklama || "")}</div><div class="gas-code">${esc(r.gas || "")}</div></div>`
    ).join("");
    el("geo-body").innerHTML = `
      <div class="geo-box">
        <div style="margin-bottom:6px"><strong>Doğum Yeri:</strong> ${dy}</div>
        <div style="margin-bottom:8px"><strong>Ölüm Yeri:</strong> ${oy}</div>
        ${(g.faaliyet_merkezleri && g.faaliyet_merkezleri.length) ? `<div style="margin-bottom:8px"><strong>Faaliyet Merkezleri:</strong><ul style="margin:4px 0 0;padding-left:18px">${g.faaliyet_merkezleri.map(m => `<li><strong>${esc(m.sehir)}</strong> (${esc(m.donem || "-")}): ${esc(m.rol || "")} <span class="gas-code">${esc(m.gas || "")}</span></li>`).join("")}</ul></div>` : ""}
        ${rotaHtml ? `<div><strong>Hareket Rotası:</strong><div class="geo-route">${rotaHtml}</div></div>` : ""}
      </div>`;

    el("katkilar-heading").textContent = `Bilim Tarihine Katkıları (${(A.katkilar || []).length} Tematik Alan · 4'lü Epistemik Analiz)`;
    el("contribs-body").innerHTML = (A.katkilar || []).map(k => `
      <div class="contrib-block" id="katki-${k.no}">
        <div class="contrib-head">
          <span class="contrib-num">KATKI ${String(k.no).padStart(2, "0")} · ${esc((k.alan || "").toUpperCase())}</span>
          <span class="gas-code">${esc(k.gas || "")}</span>
        </div>
        <h3 class="contrib-title">${esc(k.baslik || "")}</h3>
        <p class="contrib-sub">${esc(k.alt_baslik || "")}</p>
        <div class="prose"><p>${linkify(k.metin || "")}</p></div>
        <div class="epistemic-grid">
          <div class="epi-box"><span class="epi-label">Dayanak (${esc(k.dayanak_turu || "GAS")})</span>${linkify(k.dayanak || "")}</div>
          <div class="epi-box"><span class="epi-label">Öncüllerle Karşılaştırma</span>${linkify(k.onculler || "")}</div>
          <div class="epi-box caution"><span class="epi-label">Fuat Sezgin'in İhtiyat Kaydı</span>${linkify(k.ihtiyat_kaydi || "")}</div>
          <div class="epi-box"><span class="epi-label">Sonraki Etkisi</span>${linkify(k.sonraki_etki || "")}</div>
        </div>
      </div>`).join("");

    if (A.harita_belge && A.harita_belge.length) {
      el("harita-section").style.display = "block";
      el("map-exhibit").innerHTML = A.harita_belge.map(h => `
        <div class="exhibit">
          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px;margin-bottom:6px">
            <span class="badge badge-gold">${esc(h.kod || "Belge")}</span>
            <span class="gas-code">${esc(h.yazma || "")}</span>
          </div>
          <div style="font-family:var(--font-serif);font-size:19px;font-weight:700;margin-bottom:6px">${esc(h.baslik || "")}</div>
          <p style="margin:0 0 8px;font-size:13.5px;line-height:1.65">${esc(h.aciklama || "")}</p>
          <div class="gas-code">${esc(h.gas || "")}</div>
        </div>`).join("");
    } else {
      el("harita-section").style.display = "none";
    }

    el("kopus-alim-th").textContent = `${A.ad_kisa}'nin Özgün Katkısı`;
    if (A.kuramsal_kopus && A.kuramsal_kopus.length) {
      el("kopus-section").style.display = "block";
      el("kopus-tbody").innerHTML = A.kuramsal_kopus.map(r => {
        const ozKey = Object.keys(r).find(k => !["konu", "oncul", "modern", "sonraki", "gas"].includes(k));
        return `
          <tr>
            <td><strong>${esc(r.konu || "")}</strong></td>
            <td style="color:var(--ink-muted)">${esc(r.oncul || "")}</td>
            <td><strong>${esc(ozKey ? r[ozKey] : "")}</strong></td>
            <td>${esc(r.modern || r.sonraki || "")}</td>
            <td class="gas-code">${esc(r.gas || "")}</td>
          </tr>`;
      }).join("");
    } else {
      el("kopus-section").style.display = "none";
    }

    document.querySelectorAll("#view-alim .scholar-inline").forEach(sp => {
      sp.addEventListener("click", () => openScholarBySlug(sp.dataset.slug));
    });

    renderScholarGraph(A, bl);
    populateWorkFilters(A);
    renderWorks();
    renderManuscriptCities(A);
    renderBib();
    renderTenkitAndMatrix(A);
    renderReviews(rev);
  }

  function openScholarBySlug(slug) {
    if (loadedSet().has(slug) && (!currentScholar || slug !== currentScholar.id)) {
      navigate(`#/alim/${slug}`);
      return;
    }
    const rel = currentScholar && (currentScholar.iliskiler || []).find(r => r.hedef === slug);
    if (rel) {
      openModal(`${rel.tur} · ${rel.alan}`, rel.ad, rel.ozet, rel.gas, "/alim/" + rel.hedef);
    } else {
      openModal("Bağlı Âlim", slug, "Bu âlim henüz arşive eklenmemiş; eklendiğinde doğrudan tam maddesine geçiş açılacaktır.", "GAS I–XVII", "/alim/" + slug);
    }
  }

  function openModal(badge, title, body, gas, url) {
    el("m-badge").textContent = badge || "";
    el("m-title").textContent = title || "";
    el("m-body").textContent = body || "";
    el("m-gas").textContent = gas || "";
    el("m-url").textContent = url || "";
    el("modal-bg").classList.add("open");
  }
  window.closeModal = function () { el("modal-bg").classList.remove("open"); };

  function renderScholarGraph(A, bl) {
    const loaded = loadedSet();
    const list = relFilter === "all" ? (A.iliskiler || []) : (A.iliskiler || []).filter(r => r.kategori === relFilter);
    const W = 940, H = 480, cx = W / 2, cy = H / 2, rx = 350, ry = 185;
    let lines = "", nodes = "";
    list.forEach((r, idx) => {
      const angle = (2 * Math.PI * idx) / Math.max(list.length, 1) - Math.PI / 2;
      const x = cx + rx * Math.cos(angle), y = cy + ry * Math.sin(angle);
      const col = catStroke(r.kategori);
      const ok = loaded.has(r.hedef);
      lines += `<line x1="${cx}" y1="${cy}" x2="${x.toFixed(1)}" y2="${y.toFixed(1)}" stroke="${col}" stroke-width="${ok ? 2.2 : 1.3}" stroke-opacity="${ok ? 0.78 : 0.4}" />`;
      const anchor = Math.cos(angle) > 0.25 ? "start" : Math.cos(angle) < -0.25 ? "end" : "middle";
      const tx = x + (anchor === "start" ? 10 : anchor === "end" ? -10 : 0);
      const ty = y + (anchor === "middle" ? (Math.sin(angle) < 0 ? -12 : 20) : 4);
      const shortName = (r.ad || "").length > 22 ? r.ad.slice(0, 21) + "…" : (r.ad || "");
      nodes += `
        <g class="svg-node" data-slug="${esc(r.hedef)}" style="cursor:pointer">
          <circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${ok ? 9 : 6.5}" fill="${col}" stroke="${ok ? "var(--gold)" : "var(--surface)"}" stroke-width="${ok ? 3 : 2}" />
          <text x="${tx.toFixed(1)}" y="${ty.toFixed(1)}" text-anchor="${anchor}" fill="var(--ink)" font-size="11.5" font-weight="${ok ? "700" : "600"}">${esc(shortName)}${ok ? " ★" : ""}</text>
        </g>`;
    });

    el("svg-graph").innerHTML = `
      <svg viewBox="0 0 ${W} ${H}" width="100%" height="${H}" style="display:block;min-width:740px">
        <ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="none" stroke="var(--border)" stroke-dasharray="4 4" />
        ${lines}${nodes}
        <g>
          <circle cx="${cx}" cy="${cy}" r="42" fill="var(--accent)" stroke="var(--surface)" stroke-width="4" />
          <text x="${cx}" y="${cy - 2}" text-anchor="middle" fill="#fff" font-size="12.5" font-weight="700" font-family="Georgia,serif">${esc(A.ad_kisa)}</text>
          <text x="${cx}" y="${cy + 14}" text-anchor="middle" fill="#fff" font-size="11" opacity="0.85">${list.length} bağ</text>
        </g>
      </svg>`;

    el("svg-graph").querySelectorAll(".svg-node").forEach(g => g.addEventListener("click", () => openScholarBySlug(g.dataset.slug)));

    el("rel-cards").innerHTML = list.map(r => {
      const col = catStroke(r.kategori);
      const ok = loaded.has(r.hedef);
      return `
        <div class="rel-card" data-slug="${esc(r.hedef)}">
          <div style="display:flex;justify-content:space-between;gap:8px;margin-bottom:6px;align-items:center">
            <span class="badge" style="background:color-mix(in srgb, ${col} 16%, transparent);color:${col}">${esc(r.tur || "")}</span>
            <span class="gas-code">${ok ? "★ Maddeye Git" : "/alim/" + esc(r.hedef)}</span>
          </div>
          <div style="font-family:var(--font-serif);font-weight:700;font-size:17px;margin-bottom:4px">${esc(r.ad || "")}</div>
          <p style="margin:0 0 8px;font-size:12.5px;color:var(--ink-muted);line-height:1.55">${esc(r.ozet || "")}</p>
          <div class="gas-code">${esc(r.gas || "")}</div>
        </div>`;
    }).join("");
    el("rel-cards").querySelectorAll(".rel-card").forEach(c => c.addEventListener("click", () => openScholarBySlug(c.dataset.slug)));

    if (bl && bl.length) {
      el("backlinks-wrap").style.display = "block";
      el("backlinks-grid").innerHTML = bl.map(b => `
        <div class="rel-card" onclick="navigate('#/alim/${esc(b.kaynak_id)}')">
          <div style="display:flex;justify-content:space-between;gap:8px;margin-bottom:4px">
            <span class="badge badge-gold">← ${esc(b.kaynak_ad)}</span>
            <span class="gas-code">${esc(b.tur || "")}</span>
          </div>
          <p style="margin:4px 0 6px;font-size:12.5px;color:var(--ink-muted)">${esc(b.ozet || "")}</p>
          <div class="gas-code">${esc(b.gas || "")}</div>
        </div>`).join("");
    } else {
      el("backlinks-wrap").style.display = "none";
    }
  }

  function populateWorkFilters(A) {
    const discs = [...new Set((A.eserler || []).map(w => w.alan).filter(Boolean))];
    el("work-disc").innerHTML = `<option value="all">Tüm Disiplinler (${(A.eserler || []).length})</option>` +
      discs.map(d => `<option value="${esc(d)}">${esc(d)}</option>`).join("");
    const stats = [...new Set((A.eserler || []).map(w => w.statu).filter(Boolean))];
    el("work-status").innerHTML = `<option value="all">Tüm Statüler</option>` +
      stats.map(s => `<option value="${esc(s)}">${esc(s)}</option>`).join("");
    el("work-search").value = "";
  }

  function formatNusha(n) {
    if (typeof n === "string") return esc(n);
    if (n && typeof n === "object") return esc([n.sehir, n.kutuphane, n.no, n.varak, n.tarih, n.not].filter(Boolean).join(", "));
    return "";
  }

  window.renderWorks = function () {
    const A = currentScholar;
    if (!A) return;
    const q = (el("work-search").value || "").toLowerCase();
    const d = el("work-disc").value;
    const st = el("work-status").value;

    const filtered = (A.eserler || []).filter(w => {
      if (d !== "all" && w.alan !== d) return false;
      if (st !== "all" && w.statu !== st) return false;
      if (q && !JSON.stringify(w).toLowerCase().includes(q)) return false;
      return true;
    });

    el("works-count").textContent = `${filtered.length} / ${(A.eserler || []).length} tekil eser`;
    el("works-tbody").innerHTML = filtered.map(w => {
      const nList = (w.nushalar || []).map(formatNusha).filter(Boolean);
      const stCls = ["Mevcut", "İktibas", "Tercüme", "Kayıp", "Şüpheli", "Reddedilen"].includes(w.statu) ? `st-${w.statu}` : "st-İktibas";
      return `
        <tr>
          <td class="gas-code">${esc(w.no)}</td>
          <td>
            <div style="font-family:var(--font-serif);font-weight:700;font-size:15px">${esc(w.ad || "")}</div>
            ${w.alternatif_ad ? `<div style="font-size:11.5px;color:var(--gold);font-style:italic">Alt: ${esc(w.alternatif_ad)}</div>` : ""}
            <div style="font-size:12px;color:var(--ink-muted);margin-top:2px">${esc(w.ozet || "")}</div>
          </td>
          <td style="white-space:nowrap;color:var(--ink-muted)">${esc(w.alan || "")}</td>
          <td><span class="st ${stCls}">${esc(w.statu || "-")}</span></td>
          <td style="font-size:12px">
            ${nList.length ? `<div style="margin-bottom:3px"><strong>Nüshalar:</strong> ${nList.join(" · ")}</div>` : ""}
            ${w.nesir_tercume ? `<div style="color:var(--ink-muted)"><strong>Neşir/Kaynak:</strong> ${esc(w.nesir_tercume)}</div>` : ""}
          </td>
          <td class="gas-code">${esc(w.gas || "")}</td>
        </tr>`;
    }).join("");
  };

  function renderManuscriptCities(A) {
    const list = A.nusha_dagilimi || [];
    const maxN = Math.max(...list.map(c => Number(c.sayi) || 0), 1);
    el("city-grid").innerHTML = list.length ? list.map(c => `
      <div class="city-row" data-city="${esc(c.sehir)}">
        <div class="city-top">
          <span>${esc(c.sehir)} <span style="font-weight:400;color:var(--ink-muted)">(${esc(c.ulke || "-")})</span></span>
          <span style="color:var(--accent)">${esc(c.sayi)} nüsha</span>
        </div>
        <div class="bar-track"><div class="bar-fill" style="width:${((Number(c.sayi) || 0) / maxN * 100).toFixed(1)}%"></div></div>
        <div class="city-libs">${esc(c.kutuphaneler || "")}</div>
      </div>`).join("") : `<p style="color:var(--ink-muted)">Bu madde için şehir bazlı yazma dağılımı kaydı bulunmamaktadır.</p>`;

    el("city-grid").querySelectorAll(".city-row").forEach(row => {
      row.addEventListener("click", () => {
        el("work-search").value = row.dataset.city;
        el("work-disc").value = "all";
        el("work-status").value = "all";
        renderWorks();
        switchTab("eserler");
      });
    });
  }

  function renderBib() {
    const A = currentScholar;
    if (!A) return;
    const q = (el("bib-search").value || "").toLowerCase();
    const arr = ((A.kaynakca || {})[bibFilter] || []).filter(item => !q || JSON.stringify(item).toLowerCase().includes(q));
    el("bib-tbody").innerHTML = arr.length ? arr.map(x => {
      if (typeof x === "string") return `<tr><td colspan="4">${esc(x)}</td></tr>`;
      return `
        <tr>
          <td style="font-family:var(--font-serif);font-weight:600;font-size:14.5px">${esc(x.eser || x.baslik || x.ad || "")}</td>
          <td>${esc(x.nitelik || x.dil || x.tur || "Kaynak")}</td>
          <td style="color:var(--ink-muted)">${esc(x.bilgi || x.konu || x.kapsam || x.not || "")}</td>
          <td class="gas-code">${esc(x.gas || "")}</td>
        </tr>`;
    }).join("") : `<tr><td colspan="4" style="color:var(--ink-muted)">Bu kategoride kayıt bulunamadı.</td></tr>`;
  }

  function renderTenkitAndMatrix(A) {
    el("tenkit-grid").innerHTML = (A.tenkitler || []).map(t => `
      <div class="epi-box ${(t.tur || "").includes("Öz-Tashih") ? "caution" : ""}">
        <div style="display:flex;justify-content:space-between;gap:8px;margin-bottom:4px">
          <span class="epi-label" style="margin:0">${esc(t.tur || "Tenkit")}</span>
          <span class="gas-code">${esc(t.gas || "")}</span>
        </div>
        <div style="font-family:var(--font-serif);font-weight:700;font-size:16px;margin-bottom:4px">${esc(t.baslik || "")}</div>
        <div style="color:var(--ink-muted)">${esc(t.ozet || "")}</div>
      </div>`).join("");

    el("vol-grid").innerHTML = (A.cilt_matrisi || []).map(v => `
      <div class="vol-box ${esc(v.durum || "yok")}">
        <div style="display:flex;justify-content:space-between;font-weight:700;margin-bottom:3px">
          <span>Cilt ${esc(v.cilt)}</span>
          <span style="color:${v.durum === 'ana' ? 'var(--accent)' : 'var(--ink-muted)'}">${v.durum === 'ana' ? 'Ana' : v.durum === 'var' ? 'Var' : 'Yok'}</span>
        </div>
        <div style="font-weight:600;margin-bottom:2px">${esc(v.konu || "")}</div>
        <div style="font-size:11.5px;color:var(--ink-muted);line-height:1.4">${esc(v.ozet || "")}</div>
      </div>`).join("");

    el("dizin-tbody").innerHTML = (A.gas_dizin || []).map(d => `
      <tr>
        <td class="gas-code" style="font-weight:700">${esc(d.gas || "")}</td>
        <td style="font-weight:600">${esc(d.bolum || "")}</td>
        <td style="color:var(--ink-muted)">${esc(d.icerik || "")}</td>
      </tr>`).join("");
  }

  function renderReviews(rev) {
    let html = "";
    if (rev.claude) html += `<div class="md-box"><div style="margin-bottom:10px"><span class="badge badge-accent">Claude Akademik İnceleme Raporu</span></div>${renderSimpleMarkdown(rev.claude)}</div>`;
    if (rev.chatgpt) html += `<div class="md-box"><div style="margin-bottom:10px"><span class="badge badge-gold">ChatGPT Katkı &amp; Analiz Notu</span></div>${renderSimpleMarkdown(rev.chatgpt)}</div>`;
    el("reviews-body").innerHTML = html || `<p style="color:var(--ink-muted)">Bu âlim için henüz ek Claude/ChatGPT inceleme dosyası bulunmuyor.</p>`;
  }

  window.switchTab = function (tabId) {
    document.querySelectorAll(".tab-panel").forEach(p => p.classList.toggle("active", p.id === "panel-" + tabId));
    document.querySelectorAll(".nav-tab").forEach(b => b.classList.toggle("active", b.dataset.tab === tabId));
  };
  window.setRelFilter = function (cat) {
    relFilter = cat;
    document.querySelectorAll("[data-relf]").forEach(b => b.classList.toggle("active", b.dataset.relf === cat));
    if (currentScholar) renderScholarGraph(currentScholar, (MANIFEST.backlinks || {})[currentScholar.id] || []);
  };
  window.setBibFilter = function (cat) {
    bibFilter = cat;
    document.querySelectorAll("[data-bibf]").forEach(b => b.classList.toggle("active", b.dataset.bibf === cat));
    renderBib();
  };
  window.filterBib = renderBib;

  window.toggleTheme = function () {
    const html = document.documentElement;
    const dark = html.getAttribute("data-theme") === "dark";
    html.setAttribute("data-theme", dark ? "light" : "dark");
    el("theme-btn").textContent = dark ? "Gece Teması" : "Parşömen Teması";
    localStorage.setItem("gas_theme", dark ? "light" : "dark");
    if (window.location.hash === "#/grafik") drawGlobalGraph();
  };

  window.addEventListener("hashchange", handleRoute);

  document.addEventListener("DOMContentLoaded", async () => {
    const savedTheme = localStorage.getItem("gas_theme");
    if (savedTheme === "dark") {
      document.documentElement.setAttribute("data-theme", "dark");
      el("theme-btn").textContent = "Parşömen Teması";
    }
    try {
      const res = await fetch("site_data/manifest.json");
      MANIFEST = await res.json();
      initCatalogChrome();
      await handleRoute();
    } catch (e) {
      el("scholar-grid").innerHTML = `<div class="loader" style="color:var(--crimson)">Veri yüklenemedi: ${esc(e.message)}</div>`;
    }
  });
})();
