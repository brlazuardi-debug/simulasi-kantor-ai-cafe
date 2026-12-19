import 'dotenv/config';
import express from 'express';
import Anthropic from '@anthropic-ai/sdk';
import { timingSafeEqual } from 'node:crypto';
import { existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { agentById } from '../shared/roster.js';
import { buildSystemPrompt } from './prompts.js';
import { isLocal, streamLocal, localBase } from './local.js';
import { delegate, wantsDelegation } from './delegate.js';
import { getCafeMetrics, simulateOrder, resetCafeState } from './cafeState.js';

// ---------- Konfigurasi (lihat .env.example) ----------
const PORT = Number(process.env.PORT || 3001);
const API_KEY = process.env.ANTHROPIC_API_KEY || '';
const ACCESS_CODE = process.env.ACCESS_CODE || '';
const MODEL_LEADER = process.env.MODEL_LEADER || 'claude-sonnet-4-5';
const MODEL_TEAM = process.env.MODEL_TEAM || 'claude-haiku-4-5-20251001';
const MAX_TOKENS = Number(process.env.MAX_TOKENS || 1500);
const RATE_PER_MINUTE = Number(process.env.RATE_PER_MINUTE || 30);
const DAILY_MAX_REQUESTS = Number(process.env.DAILY_MAX_REQUESTS || 500);
const MAX_HISTORY = 20;
const MAX_CHARS = 4000;

const USES_LOCAL = isLocal(MODEL_LEADER) || isLocal(MODEL_TEAM);
const DEMO = !API_KEY && !USES_LOCAL;
const client = API_KEY ? new Anthropic({ apiKey: API_KEY }) : null;

const app = express();
app.set('trust proxy', 1);
app.use(express.json({ limit: '100kb' }));

// ---------- Pembatas: akses, rate limit per IP, batas harian ----------
function safeEqual(a, b) {
  const x = Buffer.from(String(a));
  const y = Buffer.from(String(b));
  return x.length === y.length && timingSafeEqual(x, y);
}

function requireAccess(req, res, next) {
  if (!ACCESS_CODE) return next();
  if (safeEqual(req.get('x-access-code') || '', ACCESS_CODE)) return next();
  res.status(401).json({ error: 'Kode akses salah atau belum diisi.' });
}

const hits = new Map(); // ip -> [timestamp]
function rateLimit(req, res, next) {
  const now = Date.now();
  const list = (hits.get(req.ip) || []).filter((t) => now - t < 60_000);
  if (list.length >= RATE_PER_MINUTE) {
    return res.status(429).json({ error: 'Terlalu cepat. Tunggu sebentar lalu coba lagi.' });
  }
  list.push(now);
  hits.set(req.ip, list);
  next();
}
setInterval(() => {
  const now = Date.now();
  for (const [ip, list] of hits) {
    if (!list.some((t) => now - t < 60_000)) hits.delete(ip);
  }
}, 5 * 60_000).unref();

const today = () => new Date().toLocaleDateString('en-CA', { timeZone: 'Asia/Jakarta' });
let daily = { day: today(), count: 0 };
function dailyCap(req, res, next) {
  if (daily.day !== today()) daily = { day: today(), count: 0 };
  if (daily.count >= DAILY_MAX_REQUESTS) {
    return res.status(429).json({ error: 'Batas pemakaian harian tercapai. Coba lagi besok.' });
  }
  daily.count += 1;
  next();
}

// ---------- Util ----------
function cleanMessages(raw) {
  if (!Array.isArray(raw)) return [];
  const out = raw
    .filter((m) => m && (m.role === 'user' || m.role === 'assistant') && typeof m.content === 'string')
    .map((m) => ({ role: m.role, content: m.content.trim().slice(0, MAX_CHARS) }))
    .filter((m) => m.content)
    .slice(-MAX_HISTORY);
  while (out.length && out[0].role !== 'user') out.shift();
  return out;
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const rp = (n) => `Rp${Math.round(n).toLocaleString('id-ID')}`;

function demoReply(agent, lastUser, metrics) {
  const { totals: t, liveShift: ls, baseline: b, stockOpname } = metrics;
  const milk = stockOpname.find((s) => s.code === 'BHN-02');
  const first = agent.name.split(' ')[0];

  const byDivision = {
    coo: [
      `- **Akumulasi Omzet Live**: ${rp(t.omzet)} (${t.cups.toLocaleString('id-ID')} cup + ${t.snack.toLocaleString('id-ID')} snack)`,
      `- **Laba Bersih / EBITDA**: ${rp(t.netProfit)} (${t.netMarginPct}%) / ${rp(t.ebitda)}`,
      `- **Sisa Modal CAPEX**: ${rp(t.paybackRemaining)} dari Rp100.000.000 (Payback ${t.paybackMonths} bulan)`,
      `- **Benchmark Bulan-1**: Teramai Hari-${b.maxDay.day} (${b.maxDay.cups} cup, ${rp(b.maxDay.omzet)}) vs Tersepi Hari-${b.minDay.day} (${b.minDay.cups} cup, ${rp(b.minDay.omzet)})`,
    ],
    bar_ops: [
      `- **Volume Hari-${ls.day} (Live POS)**: ${ls.cups} cup (T1:${ls.tier1}, T2:${ls.tier2}, T3:${ls.tier3}) + ${ls.snack} snack`,
      `- **SOP Peak Hour**: Pre-batch milk base jug 2L (08.30 & 15.30), target 35 detik/cup`,
      `- **Standar Rasio**: 70% Dine-in gelas kaca / 30% Takeaway cup + 25% konversi snack dapur`,
    ],
    supply_chain: [
      `- **Alert Utama (${milk.code} ${milk.name})**: Variance **${milk.variancePct}%** (${milk.varianceQty} ${milk.unit}) -> **${milk.status}**`,
      `- **Estimasi Kerugian Susu**: ${rp(milk.lossRp)} | Total susut 5 bahan kritis: ${rp(metrics.totalStockLossRp)}`,
      `- **Aturan Ketat**: Toleransi maks ±3%; wajib cek keranjang Cup Rusak vs struk POS takeaway`,
    ],
    finance: [
      `- **Omzet Akumulasi**: ${rp(t.omzet)} | **Total HPP**: ${rp(t.hppTotal)} | **Laba Kotor**: ${rp(t.grossProfit)} (${t.grossMarginPct}%)`,
      `- **Sistem 3 Rekening**: Rek 1 Operasional | Rek 2 Sinking Fund ${rp(t.sinkingFund)}/bln | Rek 3 Laba Bersih ${rp(t.netProfit)}`,
      `- **Live POS Hari-${ls.day}**: ${rp(ls.omzet)} (QRIS ${rp(ls.qris)} / Tunai ${rp(ls.tunai)}) | BEP Tunai 47 cup / BEP Penuh 63 cup`,
    ],
    data_eng: [
      `- **Sumber Sinkron**: \`${metrics.source}\` + snapshot live (${ls.ordersCount} batch simulasi POS Hari-${ls.day})`,
      `- **Integritas 6 Sheet**: \`01_CAPEX\` s/d \`06_LABA_RUGI\` aktif dengan rumus VLOOKUP, SUMIF, dan deteksi >3%`,
      `- **Status Live**: ${t.cups.toLocaleString('id-ID')} cup terjual | Margin kotor ${t.grossMarginPct}%`,
    ],
  };

  return (
    `Halo, saya **${first}** (${agent.role}).\n\n` +
    `**Mode Demo (Data Live Aktif)** — belum tersambung ke LLM, tetapi angka di bawah ini diambil real-time dari \`${metrics.source}\` & state POS:\n\n` +
    `Pertanyaan Anda: _"${lastUser.slice(0, 140)}"_\n\n` +
    (byDivision[agent.division] || []).join('\n')
  );
}

function friendlyError(err) {
  if (err?.local) return err.message;
  const status = err?.status;
  if (status === 401) return 'API key Anthropic ditolak. Cek ANTHROPIC_API_KEY di server.';
  if (status === 402 || status === 403) return 'Akun API tidak punya akses atau saldo. Cek Console Anthropic.';
  if (status === 429) return 'Kena rate limit dari Anthropic. Coba lagi sebentar lagi.';
  if (status === 529 || status >= 500) return 'Server Claude lagi sibuk. Coba lagi sebentar lagi.';
  return 'Terjadi kesalahan di server. Coba lagi.';
}

// ---------- API ----------
app.get('/api/config', (req, res) => {
  res.json({ demo: DEMO, needsCode: Boolean(ACCESS_CODE) });
});

app.get('/api/verify', requireAccess, (req, res) => res.json({ ok: true }));

app.get('/api/cafe/metrics', requireAccess, (req, res) => {
  res.json(getCafeMetrics());
});

app.post('/api/cafe/simulate', requireAccess, rateLimit, (req, res) => {
  try {
    const action = req.body?.action || 'order';
    if (action === 'reset') {
      return res.json(resetCafeState());
    }
    if (action !== 'order') {
      return res.status(400).json({ error: 'Action tidak dikenal. Gunakan "order" atau "reset".' });
    }
    return res.json(simulateOrder(req.body || {}));
  } catch (err) {
    return res.status(err?.status || 400).json({ error: err?.message || 'Gagal memproses simulasi.' });
  }
});

app.post('/api/chat', requireAccess, rateLimit, dailyCap, async (req, res) => {
  const agent = agentById(req.body?.agentId);
  if (!agent) return res.status(400).json({ error: 'Karyawan tidak ditemukan.' });

  const messages = cleanMessages(req.body?.messages);
  if (!messages.length || messages[messages.length - 1].role !== 'user') {
    return res.status(400).json({ error: 'Pesan kosong.' });
  }

  res.writeHead(200, {
    'Content-Type': 'text/event-stream; charset=utf-8',
    'Cache-Control': 'no-cache, no-transform',
    Connection: 'keep-alive',
    'X-Accel-Buffering': 'no',
  });
  const send = (obj) => res.write(`data: ${JSON.stringify(obj)}\n\n`);

  let closed = false;
  let stream = null;
  const ac = new AbortController();
  res.on('close', () => {
    closed = true;
    if (!res.writableFinished) {
      ac.abort();
      if (stream) stream.abort();
    }
  });

  try {
    if (DEMO) {
      const metrics = getCafeMetrics();
      const words = demoReply(agent, messages[messages.length - 1].content, metrics).split(/(\s+)/);
      for (const w of words) {
        if (closed) return;
        send({ t: w });
        await sleep(18);
      }
    } else {
      const modelFor = (a) => (a.leader ? MODEL_LEADER : MODEL_TEAM);

      // Satu pintu untuk semua pemanggilan model (lokal atau Claude)
      const run = async ({ model, system, messages: msgs, maxTokens, onText }) => {
        if (isLocal(model)) {
          const u = await streamLocal({ model, system, messages: msgs, maxTokens, signal: ac.signal, onText });
          console.log(`[chat] ${agent.id} model=${model} in=${u.input} out=${u.output}`);
          return;
        }
        if (!client) throw Object.assign(new Error('Model ini memakai Claude tapi ANTHROPIC_API_KEY belum diisi. Isi key, atau ubah MODEL_LEADER/MODEL_TEAM ke local:...'), { local: true });
        stream = client.messages.stream({ model, max_tokens: maxTokens, system, messages: msgs }, { signal: ac.signal });
        stream.on('text', (t) => onText(t));
        const final = await stream.finalMessage();
        const u = final.usage || {};
        console.log(`[chat] ${agent.id} model=${final.model} in=${u.input_tokens} out=${u.output_tokens}`);
      };

      const last = messages[messages.length - 1].content;
      if (agent.leader && wantsDelegation(last)) {
        await delegate({ leader: agent, messages, run, modelFor, maxTokens: MAX_TOKENS, send: (o) => { if (!closed) send(o); }, isClosed: () => closed });
      } else {
        await run({ model: modelFor(agent), system: buildSystemPrompt(agent), messages, maxTokens: MAX_TOKENS, onText: (t) => { if (!closed) send({ t }); } });
      }
    }
    if (!closed) send({ done: true });
  } catch (err) {
    if (!closed) {
      console.error('[chat error]', err?.status || '', err?.message || err);
      send({ error: friendlyError(err) });
    }
  } finally {
    res.end();
  }
});

// ---------- Frontend hasil build (produksi) ----------
const dist = fileURLToPath(new URL('../dist', import.meta.url));
if (existsSync(dist)) {
  app.use(express.static(dist, { maxAge: '1h' }));
  app.use((req, res, next) => {
    if (req.method !== 'GET' || req.path.startsWith('/api/')) return next();
    res.sendFile(`${dist}/index.html`);
  });
}

app.listen(PORT, '127.0.0.1', () => {
  console.log(`Kantor AI API jalan di http://127.0.0.1:${PORT} (lokal saja)`);
  console.log(DEMO ? 'Mode: DEMO (tanpa ANTHROPIC_API_KEY, data live Excel aktif)' : `Mode: LIVE  leader=${MODEL_LEADER}  tim=${MODEL_TEAM}${USES_LOCAL ? `  (model lokal: ${localBase()})` : ''}`);
  console.log(ACCESS_CODE ? 'Kode akses: aktif' : 'Kode akses: TIDAK aktif (isi ACCESS_CODE sebelum dipublikasi)');
});
