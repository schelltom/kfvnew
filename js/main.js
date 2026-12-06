const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];

/* Navigation */
const burger = $('.burger'), nav = $('nav.main');
if (burger) burger.addEventListener('click', () => burger.setAttribute('aria-expanded', nav.classList.toggle('open')));

/* Reveal mit Stagger */
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .12, rootMargin: '0px 0px -40px 0px' });
$$('.rv').forEach(el => {
  const sibs = [...el.parentElement.children].filter(c => c.classList.contains('rv'));
  el.style.setProperty('--d', Math.min(sibs.indexOf(el) * 50, 250) + 'ms');
  io.observe(el);
});

/* Zahlen hochzählen */
$$('[data-count]').forEach(el => {
  const target = +el.dataset.count;
  const o = new IntersectionObserver(([e]) => {
    if (!e.isIntersecting) return; o.disconnect();
    const t0 = performance.now(), dur = 900;
    const tick = t => {
      const p = Math.min((t - t0) / dur, 1);
      el.textContent = Math.round(target * (p === 1 ? 1 : 1 - Math.pow(2, -10 * p))).toLocaleString('de-DE');
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  });
  o.observe(el);
});
$$('.stat').forEach(el => {
  const o = new IntersectionObserver(([e]) => { if (e.isIntersecting) { el.classList.add('in'); o.disconnect(); } }, { threshold: .3 });
  o.observe(el);
});

/* Eyebrow-Linien */
const eb = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); eb.unobserve(e.target); } }), { threshold: 1 });
$$('.eyebrow').forEach(el => eb.observe(el));

/* Header: Schatten + Schlauch-Fortschritt */
const hd = $('header.site'), hose = $('.hose i'), tip = $('.hose b');
let ticking = false;
const onScroll = () => {
  hd.classList.toggle('scrolled', scrollY > 8);
  const max = document.documentElement.scrollHeight - innerHeight;
  const p = max > 0 ? Math.min(scrollY / max, 1) : 0;
  hose.style.transform = `scaleX(${p})`;
  tip.style.transform = `translateX(${p * (innerWidth - 40)}px)`;
  tip.style.setProperty('--r', (scrollY * 0.6) + 'deg');
  ticking = false;
};
addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
addEventListener('resize', onScroll); onScroll();

/* Filter (Verbandsausschuss) */
$$('.chips[data-filter]').forEach(box => {
  const items = $$(box.dataset.filter);
  $$('.chip', box).forEach(c => c.addEventListener('click', () => {
    $$('.chip', box).forEach(x => x.classList.remove('on')); c.classList.add('on');
    items.forEach(li => li.hidden = !(c.dataset.k === 'all' || li.dataset.g === c.dataset.k));
  }));
});

/* Kontakt: Tabs */
const tabs = $$('.tab');
const showTab = k => {
  tabs.forEach(t => { const on = t.dataset.t === k; t.classList.toggle('on', on); t.setAttribute('aria-selected', on); });
  $$('form.f').forEach(f => f.hidden = f.id !== 'p-' + k);
};
tabs.forEach(t => t.addEventListener('click', () => { showTab(t.dataset.t); history.replaceState(null, '', '#' + t.dataset.t); }));
if (tabs.length && $('#p-' + location.hash.slice(1))) showTab(location.hash.slice(1));

/* Formulare: Validierung (Prototyp, kein Versand) */
$$('form.f').forEach(f => {
  const original = f.innerHTML;
  f.addEventListener('submit', e => {
    e.preventDefault();
    if (f.elements.website && f.elements.website.value) return; // Honeypot
    let bad = null;
    $$('input,textarea,select', f).forEach(el => {
      const wrap = el.closest('label'); const err = wrap && $('.err', wrap);
      let msg = '';
      if (el.required && !(el.type === 'checkbox' ? el.checked : el.value.trim())) msg = el.type === 'checkbox' ? 'Bitte stimme zu.' : 'Bitte ausfüllen.';
      else if (el.type === 'email' && el.value && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(el.value)) msg = 'Bitte eine gültige E-Mail eingeben.';
      if (wrap) wrap.classList.toggle('bad', !!msg);
      if (err) err.textContent = msg;
      if (msg && !bad) bad = el;
    });
    if (bad) { bad.focus(); return; }
    const name = (f.elements.name && f.elements.name.value.trim().split(' ')[0]) || '';
    f.innerHTML = `<div class="ok"><h3>Danke${name ? ', ' + name.replace(/[<>&]/g, '') : ''}!</h3><p>Das ist ein Prototyp – deine Nachricht wurde nicht versendet.</p><button type="button">Weiteres Anliegen</button></div>`;
    $('.ok button', f).addEventListener('click', () => { f.innerHTML = original; });
  });
  f.addEventListener('input', e => { const w = e.target.closest('label'); if (w) { w.classList.remove('bad'); const r = $('.err', w); if (r) r.textContent = ''; } });
});

/* Notruf-Dialog */
const dlg = $('#notruf'), sos = $('.sos');
if (dlg && sos) {
  sos.addEventListener('click', () => dlg.showModal());
  $('.x', dlg).addEventListener('click', () => dlg.close());
  dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
}

/* Easter Egg: „112“ tippen = Blaulicht-Alarm */
let buf = '';
const alarm = $('.alarm'), toast = $('.toast');
addEventListener('keydown', e => {
  if (/input|textarea|select/i.test(e.target.tagName)) return;
  buf = (buf + e.key).slice(-3);
  if (buf === '112' && alarm) {
    alarm.classList.remove('on'); void alarm.offsetWidth; alarm.classList.add('on');
    toast.textContent = 'Alarm! Alle Kräfte alarmiert (nur ein Scherz)'; toast.classList.add('on');
    setTimeout(() => { toast.classList.remove('on'); alarm.classList.remove('on'); }, 3000);
    buf = '';
  }
});

/* Lightbox für Berichtsbilder */
const gis = $$('.gi');
if (gis.length) {
  const lb = document.createElement('dialog'); lb.id = 'lb';
  lb.innerHTML = '<button class="x" type="button" aria-label="Schließen">×</button><img alt="">';
  document.body.appendChild(lb);
  gis.forEach(b => b.addEventListener('click', () => { $('img', lb).src = b.dataset.full; $('img', lb).alt = $('img', b).alt; lb.showModal(); }));
  lb.addEventListener('click', () => lb.close());
}

/* Terminkalender */
const calEl = $('#cal');
if (calEl && window.EVENTS) {
  const CATS = { Ausbildung: 'Ausbildung', Verband: 'Verband', Versammlungen: 'Versammlungen', Feste: 'Feste &amp; Jubiläen', Löschwand: 'Löschwand' };
  const MON = ['Januar','Februar','März','April','Mai','Juni','Juli','August','September','Oktober','November','Dezember'];
  const WD = ['Mo','Di','Mi','Do','Fr','Sa','So'], WDL = ['Sonntag','Montag','Dienstag','Mittwoch','Donnerstag','Freitag','Samstag'];
  const iso = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  const parse = s => new Date(+s.slice(0, 4), +s.slice(5, 7) - 1, +s.slice(8, 10));
  const el = (tag, cls, txt) => { const n = document.createElement(tag); if (cls) n.className = cls; if (txt != null) n.textContent = txt; return n; };
  const today = new Date(), todayIso = iso(today);
  const off = new Set(); let y = today.getFullYear(), m = today.getMonth(), sel = null;
  // Mehrtägige Termine auf Tage verteilen
  const byDay = {};
  EVENTS.forEach(e => {
    let d = parse(e.d); const end = e.e ? parse(e.e) : d;
    for (let n = 0; d <= end && n < 40; n++, d = new Date(d.getFullYear(), d.getMonth(), d.getDate() + 1)) (byDay[iso(d)] ||= []).push(e);
  });
  const vis = list => (list || []).filter(e => !off.has(e.c));
  const nextEvent = () => EVENTS.find(e => e.d >= todayIso && !off.has(e.c));

  const render = () => {
    calEl.replaceChildren();
    // Kopf
    const top = el('div', 'cal-top'), nav = el('div', 'cal-nav');
    const prev = el('button', 'ib', '‹'); prev.setAttribute('aria-label', 'Vorheriger Monat');
    const next = el('button', 'ib', '›'); next.setAttribute('aria-label', 'Nächster Monat');
    const h = el('h2', '', MON[m] + ' ' + y); h.setAttribute('aria-live', 'polite');
    const now = el('button', 'ib t', 'Heute');
    prev.onclick = () => { m--; if (m < 0) { m = 11; y--; } sel = null; render(); };
    next.onclick = () => { m++; if (m > 11) { m = 0; y++; } sel = null; render(); };
    now.onclick = () => { y = today.getFullYear(); m = today.getMonth(); sel = todayIso; render(); };
    nav.append(prev, h, next); top.append(nav, now); calEl.append(top);
    // Filter
    const fl = el('div', 'cal-filter');
    Object.entries(CATS).forEach(([k, lab]) => {
      const b = el('button', 'cf c-' + k + (off.has(k) ? ' off' : '')); b.type = 'button';
      b.setAttribute('aria-pressed', !off.has(k));
      b.append(el('i'), document.createTextNode(lab.replace('&amp;', '&')));
      b.onclick = () => { off.has(k) ? off.delete(k) : off.add(k); render(); };
      fl.append(b);
    });
    calEl.append(fl);
    // Raster
    const g = el('div', 'cal-grid'); g.setAttribute('role', 'grid');
    WD.forEach(w => g.append(el('div', 'wd', w)));
    const first = new Date(y, m, 1), lead = (first.getDay() + 6) % 7, start = new Date(y, m, 1 - lead);
    const weeks = Math.ceil((lead + new Date(y, m + 1, 0).getDate()) / 7);
    for (let i = 0; i < weeks * 7; i++) {
      const d = new Date(start.getFullYear(), start.getMonth(), start.getDate() + i), k = iso(d), evs = vis(byDay[k]);
      const c = el('button', 'day' + (d.getMonth() !== m ? ' out' : '') + (k === todayIso ? ' today' : '') + (k === sel ? ' sel' : ''));
      c.type = 'button'; c.dataset.d = k;
      c.setAttribute('aria-label', d.getDate() + '. ' + MON[d.getMonth()] + (evs.length ? ', ' + evs.length + ' Termine' : ''));
      c.append(el('span', 'dn', d.getDate()));
      evs.slice(0, 2).forEach(e => { const s = el('span', 'ev c-' + e.c); if (e.t) s.append(el('b', '', e.t + ' ')); s.append(document.createTextNode(e.s)); c.append(s); });
      if (evs.length > 2) c.append(el('span', 'more', '+' + (evs.length - 2) + ' weitere'));
      if (evs.length) { const dots = el('span', 'dots'); evs.slice(0, 4).forEach(e => dots.append(el('i', 'c-' + e.c))); c.append(dots); }
      c.onclick = () => { sel = sel === k ? null : k; render(); const L = $('.cal-list'); if (sel && L && innerWidth < 760) L.scrollIntoView({ behavior: 'smooth', block: 'start' }); };
      g.append(c);
    }
    calEl.append(g);
    // Liste
    const L = el('div', 'cal-list'); L.setAttribute('aria-live', 'polite');
    let rows = [];
    if (sel) { rows = vis(byDay[sel]).map(e => [sel, e]); }
    else for (let d = 1; d <= new Date(y, m + 1, 0).getDate(); d++) { const k = iso(new Date(y, m, d)); vis(byDay[k]).forEach(e => rows.push([k, e])); }
    const sd = sel && parse(sel);
    L.append(el('h3', '', sel ? WDL[sd.getDay()] + ', ' + sd.getDate() + '. ' + MON[sd.getMonth()] : 'Termine im ' + MON[m]));
    const sub = el('div', 'sub', rows.length + (rows.length === 1 ? ' Termin' : ' Termine'));
    if (sel) { const r = el('button', '', 'Ganzen Monat anzeigen'); r.type = 'button'; r.onclick = () => { sel = null; render(); }; sub.append(r); }
    L.append(sub);
    if (!rows.length) {
      const em = el('p', 'empty', 'Keine Termine in dieser Auswahl.'); const ne = nextEvent();
      if (ne) { const b = el('button', '', 'Zum nächsten Termin (' + parse(ne.d).getDate() + '. ' + MON[parse(ne.d).getMonth()] + ')'); b.type = 'button'; b.onclick = () => { const d = parse(ne.d); y = d.getFullYear(); m = d.getMonth(); sel = ne.d; render(); }; em.append(b); }
      L.append(em);
    }
    rows.forEach(([k, e]) => {
      const d = parse(k), r = el('div', 'erow');
      const dt = el('div', 'date'); dt.append(el('b', '', d.getDate()), el('span', '', WDL[d.getDay()].slice(0, 2)));
      const tx = el('div'); tx.append(el('h4', '', e.s));
      const meta = [e.t ? e.t + ' Uhr' : (e.e ? 'mehrtägig bis ' + parse(e.e).getDate() + '.' + (parse(e.e).getMonth() + 1) + '.' : 'ganztägig'), e.l].filter(Boolean).join(' · ');
      tx.append(el('p', '', meta));
      const bd = el('span', 'badge c-' + e.c); bd.append(el('i'), document.createTextNode(CATS[e.c].replace('&amp;', '&')));
      r.append(dt, tx, bd); L.append(r);
    });
    calEl.append(L);
  };
  render();
}
