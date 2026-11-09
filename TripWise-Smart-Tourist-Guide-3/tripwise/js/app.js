/* =========================================================
   TripWise – Smart Tourist Guide (demo app logic)
   Features:
   1. Location-based guide      4. Smart food guide ("What can I eat now?")
   2. Tourist place information 5. Voice & language support
   3. Smart navigation          6. Emergency assistance
   ========================================================= */
(function () {
  "use strict";

  /* ---------------- Safe localStorage (works even when storage is blocked) ---------------- */
  const store = {
    get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch (e) { /* ignore */ } }
  };

  /* ---------------- Data (filled from the JSON database in boot()) ---------------- */
  let DISTRICTS = [], DEMO_LOCATION = { lat: 10.79, lng: 78.70 };
  let ATTRACTIONS = [], RESTAURANTS = [], SERVICES = [], HELPLINES = [];
  let ALL = [];
  const byId = (id) => ALL.find((x) => x.id === id);

  /* ---------------- State ---------------- */
  const state = {
    lang: store.get("tw-lang") || "en",
    loc: { lat: DEMO_LOCATION.lat, lng: DEMO_LOCATION.lng },
    locMsg: "locating",   // i18n key describing current location source
    locMode: "pending",   // pending | live | demo
    district: "all",
    cat: "all",
    query: "",
    simTime: "now",       // "now" or minutes since midnight (for demo)
    availOnly: false,
    dish: "",
    dest: null,
    view: "explore"
  };

  const CATEGORIES = [
    { key: "all", label: "catAll", icon: "✨" },
    { key: "attraction", label: "catAttraction", icon: "🏛️" },
    { key: "restaurant", label: "catRestaurant", icon: "🍴" },
    { key: "hotel", label: "catHotel", icon: "🏨" },
    { key: "hospital", label: "catHospital", icon: "🏥" },
    { key: "police", label: "catPolice", icon: "👮" },
    { key: "atm", label: "catAtm", icon: "🏧" }
  ];

  /* ---------------- Helpers ---------------- */
  const $ = (s) => document.querySelector(s);

  function t(key, vars) {
    let s = (STRINGS[state.lang] && STRINGS[state.lang][key]) ?? STRINGS.en[key] ?? key;
    if (vars) Object.keys(vars).forEach((k) => (s = s.replace("{" + k + "}", vars[k])));
    return s;
  }
  // pick the current language from a {en, ta, hi} object
  function pick(v) {
    if (v == null) return "";
    if (typeof v === "string") return v;
    return v[state.lang] || v.en;
  }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  }
  function toast(msg) {
    const el = $("#toast");
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(toast._t);
    toast._t = setTimeout(() => el.classList.remove("show"), 2600);
  }

  // Haversine distance in km
  function distKm(a, b) {
    const R = 6371, rad = Math.PI / 180;
    const dLat = (b.lat - a.lat) * rad, dLng = (b.lng - a.lng) * rad;
    const h = Math.sin(dLat / 2) ** 2 + Math.cos(a.lat * rad) * Math.cos(b.lat * rad) * Math.sin(dLng / 2) ** 2;
    return 2 * R * Math.asin(Math.sqrt(h));
  }
  // When a district is chosen, distances & map centre use that district's centre;
  // otherwise they use the user's (live or demo) location.
  function districtCenter() {
    const d = DISTRICTS.find((x) => x.key === state.district);
    return d ? { lat: d.lat, lng: d.lng } : null;
  }
  const origin = () => (state.district !== "all" && districtCenter()) || state.loc;
  const inDistrict = (item) => state.district === "all" || item.district === state.district;
  const distFromMe = (item) => distKm(origin(), item);
  function fmtDist(km) {
    return km < 1 ? Math.round(km * 1000) + " " + t("m") : km.toFixed(1) + " " + t("km");
  }
  function fmtDur(min) {
    min = Math.max(1, Math.round(min));
    if (min < 60) return min + " " + t("min");
    return Math.floor(min / 60) + " " + t("hr") + " " + (min % 60) + " " + t("min");
  }

  /* ---------------- Time & food availability ---------------- */
  const toMin = (hhmm) => { const [h, m] = hhmm.split(":").map(Number); return h * 60 + m; };
  function nowMin() {
    if (state.simTime !== "now") return state.simTime;
    const d = new Date();
    return d.getHours() * 60 + d.getMinutes();
  }
  function fmtClock(min) {
    const h = Math.floor(min / 60) % 24, m = min % 60;
    const h12 = ((h + 11) % 12) + 1;
    return h12 + ":" + String(m).padStart(2, "0") + " " + (h < 12 ? "AM" : "PM");
  }
  const slotText = (slots) => slots.map(([a, b]) => fmtClock(toMin(a)) + " – " + fmtClock(toMin(b))).join(", ");

  // Returns { code: available|closing|soon|na, label }
  function dishStatus(item, now) {
    let soonest = Infinity;
    for (const [a, b] of item.slots) {
      const s = toMin(a), e = toMin(b);
      if (now >= s && now < e) {
        return e - now <= 30 ? { code: "closing", label: t("closingSoon") } : { code: "available", label: t("available") };
      }
      if (s > now) soonest = Math.min(soonest, s - now);
    }
    if (soonest <= 60) return { code: "soon", label: t("startsIn", { m: soonest }) };
    return { code: "na", label: t("notAvailable") };
  }
  const isAvail = (st) => st.code === "available" || st.code === "closing";
  const availableDishes = (r, now = nowMin()) => r.menu.filter((d) => isAvail(dishStatus(d, now)));

  /* ---------------- i18n ---------------- */
  function applyI18n() {
    document.documentElement.lang = state.lang;
    document.querySelectorAll("[data-i18n]").forEach((el) => (el.textContent = t(el.dataset.i18n)));
    document.querySelectorAll("[data-i18n-ph]").forEach((el) => (el.placeholder = t(el.dataset.i18nPh)));
    $("#flowList").innerHTML = t("flow").map((s) => `<li>${esc(s)}</li>`).join("");
    $("#locText").textContent = t(state.locMsg);
  }

  function renderAll() {
    applyI18n();
    renderDistrictSelect();
    renderChips();
    renderExplore();
    renderTimeSelect();
    renderFood();
    renderSOS();
    updateMapMarkers();
    if (state.dest) drawRoute(state.dest);
  }

  /* ---------------- 1. Explore (location-based guide) ---------------- */
  function renderChips() {
    $("#catChips").innerHTML = CATEGORIES.map(
      (c) => `<button class="chip ${state.cat === c.key ? "active" : ""}" data-cat="${c.key}">${c.icon} ${esc(t(c.label))}</button>`
    ).join("");
  }

  function renderDistrictSelect() {
    const opts = [`<option value="all">🗺️ ${esc(t("allDistricts"))}</option>`].concat(
      DISTRICTS.slice().sort((a, b) => pick(a.name).localeCompare(pick(b.name)))
        .map((d) => `<option value="${d.key}">${esc(pick(d.name))}</option>`)
    );
    const sel = $("#districtSelect");
    sel.innerHTML = opts.join("");
    sel.value = state.district;
  }

  function setDistrict(key) {
    state.district = key;
    renderDistrictSelect();
    renderExplore();
    renderFood();
    renderSOS();
    if (map) { updateMapMarkers(); recenterMap(); }
    if (state.dest && !inDistrict(state.dest)) clearRoute();
    else if (state.dest) drawRoute(state.dest);
  }

  function matchesQuery(item, q) {
    if (!q) return true;
    const names = typeof item.name === "string" ? [item.name] : Object.values(item.name);
    if (item.menu) item.menu.forEach((d) => names.push(...Object.values(d.dish)));
    return names.some((n) => n.toLowerCase().includes(q));
  }

  function renderExplore() {
    const q = state.query.trim().toLowerCase();
    const items = ALL
      .filter(inDistrict)
      .filter((x) => state.cat === "all" || x.type === state.cat)
      .filter((x) => matchesQuery(x, q))
      .map((x) => ({ x, d: distFromMe(x) }))
      .sort((a, b) => {
        // When browsing one district, show tourist attractions first, then by distance
        if (state.district !== "all" && state.cat === "all") {
          const rank = (o) => (o.x.type === "attraction" ? 0 : 1);
          if (rank(a) !== rank(b)) return rank(a) - rank(b);
        }
        return a.d - b.d;
      });

    if (!items.length) {
      $("#placeList").innerHTML = `<li class="muted">${esc(t("nothing"))}</li>`;
      return;
    }
    $("#placeList").innerHTML = items.map(({ x, d }) => {
      const meta = [`📍 ${fmtDist(d)} ${t("away")}`];
      if (x.rating) meta.push(`⭐ ${x.rating}`);
      if (x.type === "attraction") meta.push(`🕒 ${x.timings}`);
      if (x.open24) meta.push(`🕒 ${t("open24")}`);
      let badge = "";
      if (x.type === "restaurant") {
        const n = availableDishes(x).length;
        badge = n
          ? `<span class="badge available">${n} ${esc(t("available"))}</span>`
          : `<span class="badge na">${esc(t("notAvailable"))}</span>`;
      }
      return `<li class="card" data-open="${x.id}">
          <div class="card-icon">${x.icon}</div>
          <div class="card-body">
            <p class="card-title">${esc(pick(x.name))}</p>
            <div class="card-meta">${meta.map((m) => `<span>${esc(m)}</span>`).join("")} ${badge}</div>
          </div>
          <div class="card-actions">
            <button class="mini-btn" data-nav="${x.id}" title="${esc(t("navigate"))}">🧭</button>
          </div>
        </li>`;
    }).join("");
  }

  /* ---------------- 2. Place information (detail sheet) ---------------- */
  function gmapsLink(item) {
    const o = origin();
    return `https://www.google.com/maps/dir/?api=1&origin=${o.lat},${o.lng}&destination=${item.lat},${item.lng}&travelmode=driving`;
  }

  function menuTable(r) {
    const now = nowMin();
    const rows = r.menu.map((d) => {
      const st = dishStatus(d, now);
      return `<tr class="${isAvail(st) ? "" : "dim"}">
          <td><b>${esc(pick(d.dish))}</b></td>
          <td class="time">${esc(slotText(d.slots))}</td>
          <td>₹${d.price}</td>
          <td><span class="badge ${st.code}">${esc(st.label)}</span></td>
        </tr>`;
    }).join("");
    return `<table class="menu-table">
        <thead><tr><th>${esc(t("food"))}</th><th>${esc(t("availableTime"))}</th><th>₹</th><th>${esc(t("status"))}</th></tr></thead>
        <tbody>${rows}</tbody></table>`;
  }

  function openDetail(id) {
    const x = byId(id);
    if (!x) return;
    const d = distFromMe(x);
    let html = `<div class="big-icon">${x.icon}</div><h2>${esc(pick(x.name))}</h2>
      <div class="meta-row"><span>📍 ${esc(fmtDist(d))} ${esc(t("away"))}</span>${x.rating ? `<span>⭐ ${x.rating}</span>` : ""}${x.open24 ? `<span>🕒 ${esc(t("open24"))}</span>` : ""}</div>`;

    const actions = [
      `<button class="pill-btn" data-speak="${x.id}">🔊 ${esc(t("listen"))}</button>`,
      `<button class="pill-btn primary" data-nav="${x.id}">🧭 ${esc(t("navigate"))}</button>`,
      `<a class="pill-btn" href="${gmapsLink(x)}" target="_blank" rel="noopener">🗺️ ${esc(t("openGmaps"))}</a>`
    ];
    if (x.phone) actions.unshift(`<a class="pill-btn" href="tel:${x.phone.replace(/\s/g, "")}">📞 ${esc(t("call"))}</a>`);

    if (x.type === "attraction") {
      html += `<p class="summary">${esc(pick(x.summary))}</p>
        <div class="info-grid">
          <div><small>🕒 ${esc(t("timings"))}</small>${esc(x.timings)}</div>
          <div><small>🎟️ ${esc(t("entry"))}</small>${x.entry ? "₹" + x.entry : esc(t("free"))}</div>
          <div class="wide"><small>🌅 ${esc(t("bestTime"))}</small>${esc(pick(x.bestTime))}</div>
        </div>
        <details ${state.lang === "en" ? "open" : ""}><summary>📖 ${esc(state.lang === "en" ? t("history") : t("moreInfo"))}</summary><p>${esc(x.history)}</p></details>`;
    } else if (x.type === "restaurant") {
      html += `<div class="info-grid">
          <div><small>📞 ${esc(t("contact"))}</small>${esc(x.phone)}</div>
          <div><small>💰 ${esc(t("price"))}</small>₹${Math.min(...x.menu.map((m) => m.price))} – ₹${Math.max(...x.menu.map((m) => m.price))}</div>
        </div>
        <h3>${esc(t("menu"))}</h3>${menuTable(x)}`;
    } else {
      if (x.note) html += `<p class="summary">${esc(pick(x.note))}</p>`;
      if (x.phone) html += `<div class="info-grid"><div class="wide"><small>📞 ${esc(t("contact"))}</small>${esc(x.phone)}</div></div>`;
    }
    html += `<div class="sheet-actions">${actions.join("")}</div>`;

    $("#sheetBody").innerHTML = html;
    $("#sheet").hidden = false;
    $("#sheetBackdrop").hidden = false;
  }
  function closeDetail() {
    $("#sheet").hidden = true;
    $("#sheetBackdrop").hidden = true;
  }

  /* ---------------- 5. Voice output (text-to-speech) ---------------- */
  function speechTextFor(x) {
    const name = pick(x.name);
    if (x.type === "attraction") {
      let s = `${name}. ${pick(x.summary)} ${t("timings")}: ${x.timings}. ${t("entry")}: ${x.entry ? x.entry + " rupees" : t("free")}.`;
      if (state.lang === "en") s += " " + x.history;
      return s;
    }
    if (x.type === "restaurant") {
      const avail = availableDishes(x).map((d) => pick(d.dish));
      return `${name}. ${fmtDist(distFromMe(x))} ${t("away")}. ` +
        (avail.length ? `${t("available")}: ${avail.join(", ")}.` : t("notAvailable") + ".");
    }
    return `${name}. ${fmtDist(distFromMe(x))} ${t("away")}.`;
  }

  function speak(text) {
    if (!("speechSynthesis" in window)) { toast(t("voiceUnsupported")); return; }
    speechSynthesis.cancel();
    const u = new SpeechSynthesisUtterance(text);
    const code = LANGS[state.lang].speech;
    u.lang = code;
    const voice = speechSynthesis.getVoices().find((v) => v.lang.replace("_", "-").toLowerCase().startsWith(code.slice(0, 2)));
    if (voice) u.voice = voice;
    u.rate = 0.95;
    speechSynthesis.speak(u);
  }

  /* ---------------- 3. Smart navigation (map + route) ---------------- */
  let map = null, meMarker = null, markerLayer = null, routeLayer = null;
  const leafletReady = () => typeof window.L !== "undefined" && window.L.map;

  function pinIcon(type, emoji) {
    return window.L.divIcon({ className: "", html: `<div class="pin ${type}">${emoji}</div>`, iconSize: [34, 34], iconAnchor: [17, 17] });
  }

  function initMap() {
    if (map) return;
    if (!leafletReady()) {
      $("#map").innerHTML = `<div class="map-offline">🗺️<br>${esc(t("mapOffline"))}</div>`;
      return;
    }
    map = window.L.map("map", { zoomControl: true }).setView([state.loc.lat, state.loc.lng], 13);
    window.L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
      maxZoom: 19,
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
    }).addTo(map);
    markerLayer = window.L.layerGroup().addTo(map);
    routeLayer = window.L.layerGroup().addTo(map);
    updateMapMarkers();
    if (state.dest) drawRoute(state.dest);
    else recenterMap();
  }

  function updateMapMarkers() {
    if (!map) return;
    markerLayer.clearLayers();
    ALL.filter(inDistrict).forEach((x) => {
      window.L.marker([x.lat, x.lng], { icon: pinIcon(x.type, x.icon), title: pick(x.name) })
        .on("click", () => openDetail(x.id))
        .addTo(markerLayer);
    });
    const o = origin();
    const meIcon = window.L.divIcon({ className: "", html: '<div class="pin me"></div>', iconSize: [20, 20], iconAnchor: [10, 10] });
    meMarker = window.L.marker([o.lat, o.lng], { icon: meIcon, zIndexOffset: 1000 }).addTo(markerLayer);
  }

  // Fit the map to the visible places (whole region when "all", one district otherwise)
  function recenterMap() {
    if (!map) return;
    const pts = ALL.filter(inDistrict).map((x) => [x.lat, x.lng]);
    const o = origin();
    pts.push([o.lat, o.lng]);
    if (pts.length > 1) map.fitBounds(window.L.latLngBounds(pts), { padding: [40, 40], maxZoom: 14 });
    else map.setView([o.lat, o.lng], 13);
  }

  async function fetchRoadRoute(from, to) {
    // Free public OSRM demo server – fine for a hackathon demo, use your own server in production.
    const url = `https://router.project-osrm.org/route/v1/driving/${from.lng},${from.lat};${to.lng},${to.lat}?overview=full&geometries=geojson`;
    const ctrl = new AbortController();
    const timer = setTimeout(() => ctrl.abort(), 7000);
    try {
      const res = await fetch(url, { signal: ctrl.signal });
      const data = await res.json();
      if (!data.routes || !data.routes.length) throw new Error("no route");
      const r = data.routes[0];
      return { km: r.distance / 1000, carMin: r.duration / 60, coords: r.geometry.coordinates.map(([lng, lat]) => [lat, lng]), road: true };
    } finally {
      clearTimeout(timer);
    }
  }

  let routeToken = 0;
  async function drawRoute(x) {
    const token = ++routeToken;
    const panel = $("#routePanel");
    panel.innerHTML = `<p class="muted">⏳ ${esc(t("routing"))}</p>`;

    const o = origin();
    let route;
    try {
      route = await fetchRoadRoute(o, x);
    } catch (e) {
      const straight = distKm(o, x);
      const km = straight * 1.3; // typical road-detour factor
      route = { km, carMin: (km / 30) * 60, coords: [[state.loc.lat, state.loc.lng], [x.lat, x.lng]], road: false };
    }
    if (token !== routeToken) return; // a newer request replaced this one
    const walkMin = (route.km / 4.8) * 60;

    if (map) {
      routeLayer.clearLayers();
      const line = window.L.polyline([[o.lat, o.lng], ...route.coords.slice(1)], {
        color: "#0f8b8d", weight: 5, opacity: 0.85, dashArray: route.road ? null : "8 8"
      }).addTo(routeLayer);
      map.fitBounds(line.getBounds(), { padding: [40, 40] });
    }

    panel.innerHTML = `<h3>${x.icon} ${esc(t("routeTo"))} ${esc(pick(x.name))}</h3>
      <div class="route-stats">
        <div><b>${esc(fmtDist(route.km))}</b><small>${esc(t("distance"))}</small></div>
        <div><b>${esc(fmtDur(route.carMin))}</b><small>🚗 ${esc(t("byCar"))}</small></div>
        <div><b>${esc(fmtDur(walkMin))}</b><small>🚶 ${esc(t("onFoot"))}</small></div>
      </div>
      <p class="route-note">${esc(route.road ? "✅ " + t("routeRoad") : "⚠️ " + t("routeApprox"))}</p>
      <div class="route-actions">
        <a class="pill-btn primary" href="${gmapsLink(x)}" target="_blank" rel="noopener">🗺️ ${esc(t("openGmaps"))}</a>
        <button class="pill-btn" data-open="${x.id}">ℹ️ ${esc(pick(x.name))}</button>
        <button class="pill-btn" id="clearRoute">✕ ${esc(t("clear"))}</button>
      </div>`;
  }

  function navigateTo(id) {
    const x = byId(id);
    if (!x) return;
    closeDetail();
    state.dest = x;
    showView("map");
    drawRoute(x);
  }

  function clearRoute() {
    state.dest = null;
    if (routeLayer) routeLayer.clearLayers();
    $("#routePanel").innerHTML = `<p class="muted">${esc(t("pickDest"))}</p>`;
  }

  /* ---------------- 4. Smart food guide ---------------- */
  const DEMO_TIMES = ["08:00", "10:45", "13:00", "17:00", "20:00", "22:30"];

  function renderTimeSelect() {
    const sel = $("#timeSelect");
    sel.innerHTML = `<option value="now">${esc(t("now"))}</option>` +
      DEMO_TIMES.map((h) => `<option value="${toMin(h)}">${fmtClock(toMin(h))}</option>`).join("");
    sel.value = String(state.simTime);
  }

  function renderFood() {
    const now = nowMin();
    const q = state.dish.trim().toLowerCase();
    let total = 0;

    const cards = RESTAURANTS
      .filter(inDistrict)
      .map((r) => ({ r, d: distFromMe(r) }))
      .sort((a, b) => a.d - b.d)
      .map(({ r, d }) => {
        let rows = r.menu.map((m) => ({ m, st: dishStatus(m, now) }));
        if (q) rows = rows.filter(({ m }) => Object.values(m.dish).some((n) => n.toLowerCase().includes(q)));
        if (state.availOnly) rows = rows.filter(({ st }) => isAvail(st));
        total += rows.filter(({ st }) => isAvail(st)).length;
        if (!rows.length) return "";

        const body = rows.map(({ m, st }) => `<tr class="${isAvail(st) ? "" : "dim"}">
            <td><b>${esc(pick(m.dish))}</b></td>
            <td class="time">${esc(slotText(m.slots))}</td>
            <td>₹${m.price}</td>
            <td><span class="badge ${st.code}">${esc(st.label)}</span></td>
          </tr>`).join("");

        return `<div class="rest-card">
            <div class="rest-head" data-open="${r.id}">
              <div>
                <h3>${r.icon} ${esc(pick(r.name))}</h3>
                <div class="rest-sub">📍 ${esc(fmtDist(d))} ${esc(t("away"))} • ⭐ ${r.rating}${r.veg ? ` • <span class="veg-tag">🌿 ${esc(t("veg"))}</span>` : ""}</div>
              </div>
              <span>›</span>
            </div>
            <table class="menu-table">
              <thead><tr><th>${esc(t("food"))}</th><th>${esc(t("availableTime"))}</th><th>₹</th><th>${esc(t("status"))}</th></tr></thead>
              <tbody>${body}</tbody>
            </table>
            <div class="rest-foot">
              <a class="pill-btn" href="tel:${r.phone.replace(/\s/g, "")}">📞 ${esc(t("call"))}</a>
              <button class="pill-btn primary" data-nav="${r.id}">🧭 ${esc(t("navigate"))}</button>
              <button class="pill-btn" data-speak="${r.id}">🔊 ${esc(t("listen"))}</button>
            </div>
          </div>`;
      }).join("");

    $("#foodSummary").textContent = "🍽️ " + t("availableCount", { n: total, t: fmtClock(now) });
    $("#foodList").innerHTML = cards || `<p class="muted">${esc(t("noFood"))}</p>`;
  }

  /* ---------------- 6. Emergency assistance ---------------- */
  function renderSOS() {
    $("#helplineGrid").innerHTML = HELPLINES.map((h) =>
      `<a class="helpline ${h.big ? "big" : ""}" href="tel:${h.number}">
         <span class="hi">${h.icon}</span><span class="num">${h.number}</span><span class="lbl">${esc(t(h.key))}</span>
       </a>`).join("");

    const help = SERVICES
      .filter(inDistrict)
      .filter((s) => s.type === "hospital" || s.type === "police")
      .map((x) => ({ x, d: distFromMe(x) }))
      .sort((a, b) => a.d - b.d);
    $("#helpList").innerHTML = help.map(({ x, d }) => `<li class="card" data-open="${x.id}">
        <div class="card-icon">${x.icon}</div>
        <div class="card-body">
          <p class="card-title">${esc(pick(x.name))}</p>
          <div class="card-meta"><span>📍 ${esc(fmtDist(d))} ${esc(t("away"))}</span><span>🕒 ${esc(t("open24"))}</span></div>
        </div>
        <div class="card-actions">
          <a class="mini-btn" href="tel:${x.phone.replace(/\s/g, "")}" title="${esc(t("call"))}">📞</a>
          <button class="mini-btn" data-nav="${x.id}" title="${esc(t("navigate"))}">🧭</button>
        </div>
      </li>`).join("");
  }

  async function shareLocation() {
    const url = `https://maps.google.com/?q=${state.loc.lat.toFixed(6)},${state.loc.lng.toFixed(6)}`;
    const text = "I need help. My current location:";
    try {
      if (navigator.share) { await navigator.share({ title: "TripWise – My location", text, url }); return; }
      await navigator.clipboard.writeText(text + " " + url);
      toast(t("copied"));
    } catch (e) {
      if (e && e.name === "AbortError") return;
      window.prompt(t("shareLoc"), url);
    }
  }

  /* ---------------- Location detection ---------------- */
  function setLocation(lat, lng, mode, msgKey) {
    state.loc = { lat, lng };
    state.locMode = mode;
    state.locMsg = msgKey;
    const dot = $("#locDot");
    dot.className = "dot " + (mode === "live" ? "live" : "demo");
    $("#locText").textContent = t(msgKey);
    renderExplore();
    renderFood();
    renderSOS();
    if (map) { updateMapMarkers(); map.setView([lat, lng], 13); }
    if (state.dest) drawRoute(state.dest);
  }

  function useDemoLocation(msgKey = "locDemo") {
    setLocation(DEMO_LOCATION.lat, DEMO_LOCATION.lng, "demo", msgKey);
  }

  function detectLocation() {
    state.locMsg = "locating";
    $("#locText").textContent = t("locating");
    $("#locDot").className = "dot";
    if (!navigator.geolocation) { useDemoLocation(); return; }
    navigator.geolocation.getCurrentPosition(
      (pos) => {
        const here = { lat: pos.coords.latitude, lng: pos.coords.longitude };
        // If the user is far from all four districts, fall back to the demo region
        const nearest = Math.min(...DISTRICTS.map((d) => distKm(here, d)));
        if (nearest > 120) useDemoLocation("locFar");
        else setLocation(here.lat, here.lng, "live", "locReal");
      },
      () => useDemoLocation("locDenied"),
      { enableHighAccuracy: true, timeout: 8000, maximumAge: 60000 }
    );
  }

  /* ---------------- 5. Voice commands (speech-to-text) ---------------- */
  const VOICE_RULES = [
    { view: "sos", re: /help|emergency|hospital|police|ambulance|doctor|உதவி|மருத்துவ|காவல்|அவசர|ஆம்புலன்ஸ்|मदद|अस्पताल|पुलिस|आपात|एम्बुलेंस|डॉक्टर/ },
    { view: "food", re: /food|eat|hungry|restaurant|breakfast|lunch|dinner|சாப்பா|உணவு|பசி|டிபன்|खाना|भूख|भोजन|नाश्ता|रेस्टोरेंट/ },
    { view: "map", re: /map|route|direction|navigat|வழி|வரைபட|रास्ता|नक्शा|मैप/ },
    { cat: "atm", re: /atm|cash|money|ஏடிஎம்|பணம்|एटीएम|पैसे/ },
    { cat: "hotel", re: /hotel|room|stay|lodge|விடுதி|ஹோட்டல்|होटल|कमरा/ }
  ];

  function handleVoice(text) {
    toast(`${t("voiceHeard")}: “${text}”`);
    const q = text.toLowerCase();

    // 1) A dish name → food guide filtered by that dish
    for (const r of RESTAURANTS) {
      for (const m of r.menu) {
        const hit = Object.values(m.dish).find((n) => q.includes(n.toLowerCase()));
        if (hit) {
          state.dish = hit;
          $("#dishSearch").value = hit;
          renderFood();
          showView("food");
          return;
        }
      }
    }
    // 2) Keyword rules
    for (const rule of VOICE_RULES) {
      if (rule.re.test(q)) {
        if (rule.view) { showView(rule.view); return; }
        if (rule.cat) { state.cat = rule.cat; renderChips(); renderExplore(); showView("explore"); return; }
      }
    }
    // 3) Otherwise treat it as a search
    state.query = text;
    $("#searchInput").value = text;
    state.cat = "all";
    renderChips();
    renderExplore();
    showView("explore");
  }

  function startVoice() {
    const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SR) { toast(t("voiceUnsupported")); return; }
    const rec = new SR();
    rec.lang = LANGS[state.lang].speech;
    rec.interimResults = false;
    rec.maxAlternatives = 1;
    const btn = $("#micBtn");
    btn.classList.add("listening");
    toast(t("voiceListening"));
    rec.onresult = (e) => handleVoice(e.results[0][0].transcript);
    rec.onerror = (e) => { if (e.error !== "no-speech" && e.error !== "aborted") toast(t("voiceUnsupported")); };
    rec.onend = () => btn.classList.remove("listening");
    rec.start();
  }

  /* ---------------- Views / tabs ---------------- */
  function showView(name) {
    state.view = name;
    document.querySelectorAll(".view").forEach((v) => v.classList.toggle("active", v.id === "view-" + name));
    document.querySelectorAll("#tabbar button").forEach((b) => b.classList.toggle("active", b.dataset.view === name));
    if (name === "map") {
      initMap();
      if (map) setTimeout(() => map.invalidateSize(), 60);
    }
    if (name === "food") renderFood();
    window.scrollTo({ top: 0 });
  }

  /* ---------------- Events ---------------- */
  function bindEvents() {
    // Language
    const sel = $("#langSelect");
    sel.innerHTML = Object.entries(LANGS).map(([k, v]) => `<option value="${k}">${v.label}</option>`).join("");
    sel.value = state.lang;
    sel.addEventListener("change", () => {
      state.lang = sel.value;
      store.set("tw-lang", state.lang);
      if ("speechSynthesis" in window) speechSynthesis.cancel();
      renderAll();
      if (!$("#sheet").hidden && lastOpened) openDetail(lastOpened);
    });

    $("#micBtn").addEventListener("click", startVoice);
    $("#tabbar").addEventListener("click", (e) => {
      const b = e.target.closest("button[data-view]");
      if (b) showView(b.dataset.view);
    });

    $("#searchInput").addEventListener("input", (e) => { state.query = e.target.value; renderExplore(); });
    $("#catChips").addEventListener("click", (e) => {
      const c = e.target.closest("[data-cat]");
      if (c) { state.cat = c.dataset.cat; renderChips(); renderExplore(); }
    });
    $("#districtSelect").addEventListener("change", (e) => setDistrict(e.target.value));

    $("#btnMyLoc").addEventListener("click", detectLocation);
    $("#btnDemoLoc").addEventListener("click", () => useDemoLocation());

    $("#timeSelect").addEventListener("change", (e) => {
      state.simTime = e.target.value === "now" ? "now" : Number(e.target.value);
      renderFood();
      renderExplore();
    });
    $("#availOnly").addEventListener("change", (e) => { state.availOnly = e.target.checked; renderFood(); });
    $("#dishSearch").addEventListener("input", (e) => { state.dish = e.target.value; renderFood(); });

    $("#shareLocBtn").addEventListener("click", shareLocation);
    $("#sheetClose").addEventListener("click", closeDetail);
    $("#sheetBackdrop").addEventListener("click", closeDetail);
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeDetail(); });

    // Delegated actions: open details / navigate / speak / clear route
    document.addEventListener("click", (e) => {
      const nav = e.target.closest("[data-nav]");
      if (nav) { e.stopPropagation(); navigateTo(nav.dataset.nav); return; }
      const sp = e.target.closest("[data-speak]");
      if (sp) { speak(speechTextFor(byId(sp.dataset.speak))); return; }
      if (e.target.closest("#clearRoute")) { clearRoute(); return; }
      if (e.target.closest("a[href]")) return; // let tel:/maps links work normally
      const op = e.target.closest("[data-open]");
      if (op) { lastOpened = op.dataset.open; openDetail(op.dataset.open); }
    });

    // Some browsers load voices asynchronously
    if ("speechSynthesis" in window) speechSynthesis.onvoiceschanged = () => {};

    // Keep "live" food status fresh
    setInterval(() => {
      if (state.simTime === "now") { renderFood(); renderExplore(); }
    }, 60000);
  }
  let lastOpened = null;

  /* ---------------- Load the JSON database, then start ---------------- */
  function applyDB(db) {
    DISTRICTS = db.districts || [];
    ATTRACTIONS = db.attractions || [];
    RESTAURANTS = db.restaurants || [];
    SERVICES = db.services || [];
    HELPLINES = db.helplines || [];
    if (db.meta && db.meta.demoLocation) DEMO_LOCATION = db.meta.demoLocation;
    ALL = [...ATTRACTIONS, ...RESTAURANTS, ...SERVICES];
    state.loc = { lat: DEMO_LOCATION.lat, lng: DEMO_LOCATION.lng };
  }

  async function loadDB() {
    // single-file build embeds the data on window.TRIPWISE_DB; otherwise fetch the JSON file
    if (window.TRIPWISE_DB) return window.TRIPWISE_DB;
    const res = await fetch("data/places.json", { cache: "no-cache" });
    if (!res.ok) throw new Error("HTTP " + res.status);
    return res.json();
  }

  function showLoadError() {
    const msg = "Couldn't load the place database (data/places.json). " +
      "If you opened index.html directly from disk, run it with the included start script " +
      "(start-windows.bat / start-mac-linux.sh) or use single-file/index.html, " +
      "which has the data built in. On a web host it works normally.";
    const list = document.getElementById("placeList");
    if (list) list.innerHTML = `<li class="muted" style="line-height:1.5">${msg}</li>`;
    try { toast("Database not loaded — see the note on the Explore tab."); } catch (e) {}
  }

  (async function boot() {
    try {
      applyDB(await loadDB());
    } catch (e) {
      console.error("TripWise: failed to load database", e);
      bindEvents();
      showLoadError();
      return;
    }
    bindEvents();
    renderAll();
    detectLocation();
  })();
})();
