import './style.css';
import { DIVISIONS, agentById, divisionById } from '../shared/roster.js';
import { createStage } from './stage.js';
import { createTags } from './tags.js';
import { createPanel } from './panel.js';
import { fetchConfig, fetchCafeMetrics, simulateCafe, getCode, setCode } from './chat.js';
import { PANTRY_POS } from './office.js';

const $ = (id) => document.getElementById(id);
const mobile = matchMedia('(max-width: 760px)');

const config = { demo: false, needsCode: false, offline: false };

// ---------- scene ----------
const stage = createStage($('scene'));
const tags = createTags(stage, $('tags'));
const { byId, rooms } = stage.office;

// ---------- state tampilan ----------
let selectedId = null;
let view = { kind: 'overview', id: null };
const doneTimers = new Map();

// ---------- chips divisi ----------
const chipsEl = $('chips');
const chipDefs = [
  { id: 'overview', label: 'Seluruh kantor', color: '#1d2433' },
  ...DIVISIONS.map((d) => ({ id: d.id, label: d.name, color: d.color })),
  { id: 'pantry', label: 'Pantry', color: '#e08e5a' },
];
for (const c of chipDefs) {
  const b = document.createElement('button');
  b.type = 'button';
  b.className = 'chip';
  b.dataset.id = c.id;
  b.style.setProperty('--c', c.color);
  b.innerHTML = c.id === 'overview' ? '' : '<span class="dot"></span>';
  b.append(c.label);
  b.addEventListener('click', () => goTo(c.id));
  chipsEl.appendChild(b);
}

function markChip(id) {
  for (const b of chipsEl.children) b.setAttribute('aria-pressed', String(b.dataset.id === id));
  const active = chipsEl.querySelector(`[aria-pressed="true"]`);
  active?.scrollIntoView({ block: 'nearest', inline: 'center', behavior: 'smooth' });
}

function goTo(id) {
  if (selectedId) closeChat(false);
  if (id === 'overview') {
    stage.focus('overview');
    view = { kind: 'overview', id: null };
  } else if (id === 'pantry') {
    stage.focus('room', PANTRY_POS.x, PANTRY_POS.z);
    view = { kind: 'pantry', id };
  } else {
    const r = rooms.get(id);
    stage.focus('room', r.center.x, r.center.z);
    view = { kind: 'room', id };
  }
  markChip(id);
  history.replaceState(null, '', location.pathname + location.search);
}

// ---------- panel chat ----------
function setInset() {
  if (!selectedId) return stage.setInset(0, 0);
  const el = $('panel');
  if (mobile.matches) stage.setInset(0, el.offsetHeight);
  else stage.setInset(el.offsetWidth + 24, 0);
}

function setStatus(id, status) {
  const c = byId.get(id);
  if (!c) return;
  clearTimeout(doneTimers.get(id));
  c.status = status;
  if (status === 'done') {
    doneTimers.set(id, setTimeout(() => { if (c.status === 'done') c.status = 'idle'; }, 5000));
  }
}

const panel = createPanel({
  onSelect: (id) => selectAgent(id),
  onClose: () => closeChat(true),
  onStatus: setStatus,
  onNeedCode: () => showGate('Kode akses salah atau belum diisi.'),
  isDemo: () => config.demo,
});

function selectAgent(id) {
  const agent = agentById(id);
  const c = byId.get(id);
  if (!agent || !c) return;
  if (mobile.matches && simOpen) toggleSim(false);
  if (selectedId && selectedId !== id) byId.get(selectedId).selected = false;

  selectedId = id;
  c.selected = true;
  c.wave();
  const div = divisionById(agent.division);

  document.body.classList.add('chatting');
  $('panel').setAttribute('aria-hidden', 'false');
  panel.open(id);
  const room = rooms.get(agent.division).center;
  stage.focus('agent', room.x + c.home.x, room.z + c.home.z + 0.9);
  stage.setRing(c, div.color);
  tags.setSelected(id);
  view = { kind: 'room', id: agent.division };
  markChip(agent.division);
  requestAnimationFrame(setInset);
  history.replaceState(null, '', `#${id}`);
}

function closeChat(refocus) {
  if (!selectedId) return;
  const c = byId.get(selectedId);
  const div = divisionById(c.agent.division);
  c.selected = false;
  selectedId = null;
  panel.close();
  document.body.classList.remove('chatting');
  $('panel').setAttribute('aria-hidden', 'true');
  $('banner').hidden = true;
  stage.setRing(null);
  tags.setSelected(null);
  stage.setInset(0, 0);
  if (refocus) {
    const r = rooms.get(div.id);
    stage.focus('room', r.center.x, r.center.z);
    history.replaceState(null, '', location.pathname + location.search);
  }
}

// ---------- input scene ----------
stage.onClick((id) => {
  if (id) selectAgent(id);
  else if (selectedId && mobile.matches) closeChat(true);
});
stage.onHover((id) => tags.setHovered(id));
addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && selectedId) closeChat(true);
});
addEventListener('resize', () => requestAnimationFrame(setInset));
mobile.addEventListener?.('change', () => requestAnimationFrame(setInset));

// ---------- simulator kafe live ----------
const rp = (n) => `Rp${Math.round(n).toLocaleString('id-ID')}`;
const simBtn = $('btn-sim');
const simDrawer = $('sim-drawer');
const simBadge = $('sim-badge');
let simOpen = false;
let simBusy = false;

function renderCafeMetrics(m) {
  const { totals: t, liveShift: ls, stockAlertsCount, stockOpname, events } = m;
  $('sim-sub').textContent = `${m.source} · Hari-${ls.day} (${ls.ordersCount} batch POS)`;
  if (stockAlertsCount > 0) {
    simBadge.hidden = false;
    simBadge.textContent = `${stockAlertsCount} Audit`;
  } else {
    simBadge.hidden = true;
  }

  $('sim-kpis').innerHTML = [
    ['Omzet Live', rp(t.omzet), `+${rp(ls.omzet)} hari ini`],
    ['Laba Bersih', rp(t.netProfit), `Margin ${t.netMarginPct}% · EBITDA ${rp(t.ebitda)}`],
    ['Volume Cup', `${t.cups.toLocaleString('id-ID')} cup`, `${t.snack.toLocaleString('id-ID')} snack · BEP 63/hari`],
    ['Payback CAPEX', `${t.paybackMonths ?? '-'} bln`, `Sisa modal ${rp(t.paybackRemaining)}`],
  ].map(([k, v, s]) => `<div class="sim-kpi"><span>${k}</span><strong>${v}</strong><small>${s}</small></div>`).join('');

  const milk = stockOpname.find((s) => s.code === 'BHN-02');
  const alertEl = $('sim-alert');
  alertEl.classList.toggle('danger', stockAlertsCount > 0);
  if (milk) {
    alertEl.textContent = `${milk.code} Susu UHT: variance ${milk.variancePct > 0 ? '+' : ''}${milk.variancePct}% (rugi ${rp(milk.lossRp)}) · Status: ${milk.status}`;
  }

  const evEl = $('sim-events');
  evEl.innerHTML = '';
  for (const e of events.slice(0, 3)) {
    const li = document.createElement('li');
    li.textContent = `[${e.time}] ${e.text}`;
    evEl.appendChild(li);
  }
}

async function refreshMetrics() {
  if (config.offline) {
    $('sim-sub').textContent = 'Backend offline — jalankan npm run dev / npm start';
    $('sim-alert').textContent = 'Simulator butuh server backend aktif di port 3001.';
    return;
  }
  try {
    renderCafeMetrics(await fetchCafeMetrics());
  } catch (err) {
    if (err.code === 401) showGate('Kode akses salah atau belum diisi.');
  }
}

function toggleSim(force) {
  simOpen = typeof force === 'boolean' ? force : !simOpen;
  simDrawer.hidden = !simOpen;
  simBtn.setAttribute('aria-expanded', String(simOpen));
  if (simOpen) refreshMetrics();
}

simBtn.addEventListener('click', () => toggleSim());
$('btn-sim-close').addEventListener('click', () => toggleSim(false));

simDrawer.addEventListener('click', async (e) => {
  const btn = e.target.closest('[data-sim]');
  if (!btn || simBusy || config.offline) return;
  const kind = btn.dataset.sim;
  const payloads = {
    random: { action: 'order' },
    rush: { action: 'order', tier1: 12, tier2: 8, tier3: 5, snack: 7 },
    waste: { action: 'order', tier1: 0, tier2: 0, tier3: 0, snack: 0, milkWasteMl: 500 },
    reset: { action: 'reset' },
  };
  simBusy = true;
  for (const b of simDrawer.querySelectorAll('[data-sim]')) b.disabled = true;
  try {
    const m = await simulateCafe(payloads[kind]);
    renderCafeMetrics(m);
  } catch (err) {
    if (err.code === 401) showGate('Kode akses salah atau belum diisi.');
    else $('sim-alert').textContent = err.message;
  } finally {
    simBusy = false;
    for (const b of simDrawer.querySelectorAll('[data-sim]')) b.disabled = false;
  }
});

// ---------- gate kode akses ----------
function showGate(msg) {
  $('gate').hidden = false;
  const err = $('gate-error');
  err.hidden = !msg;
  err.textContent = msg || '';
  setTimeout(() => $('gate-input').focus(), 50);
}

$('gate-form').addEventListener('submit', async (e) => {
  e.preventDefault();
  const code = $('gate-input').value.trim();
  if (!code) return;
  try {
    const r = await fetch('/api/verify', { headers: { 'x-access-code': code } });
    if (r.ok) {
      setCode(code);
      $('gate').hidden = true;
      $('gate-input').value = '';
      refreshMetrics();
      return;
    }
    showGate(r.status === 401 ? 'Kode salah.' : 'Server menolak. Coba lagi.');
  } catch {
    showGate('Tidak bisa menghubungi server.');
  }
});

// ---------- start ----------
(async function start() {
  const cfg = await fetchConfig();
  Object.assign(config, cfg);

  const banner = $('banner');
  if (config.offline) {
    banner.hidden = false;
    banner.textContent = 'Backend belum jalan. Jalankan "npm run dev" atau "npm start" agar chat & simulator bisa dipakai.';
  } else if (config.demo) {
    banner.textContent = 'Mode demo: berjalan dengan data simulasi kafe live (tanpa koneksi LLM).';
  }
  banner.hidden = !(config.offline || (config.demo && selectedId));
  if (config.needsCode && !getCode()) showGate('');
  else if (!config.offline) refreshMetrics();

  // buka karyawan dari URL, mis. #coo
  const hash = decodeURIComponent(location.hash.slice(1));
  if (hash && byId.has(hash)) selectAgent(hash);
  else goTo('overview');

  const hide = () => {
    if (stage.frames < 3) return requestAnimationFrame(hide);
    $('loading').classList.add('gone');
    setTimeout(() => $('loading').remove(), 900);
  };
  hide();
})();

window.__kantor = { stage, selectAgent, goTo };
