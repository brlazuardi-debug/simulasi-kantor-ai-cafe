import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const SNAPSHOT_PATH = fileURLToPath(new URL('../data/cafe_snapshot.json', import.meta.url));

const UNIT_PRICE = { tier1: 12000, tier2: 14000, tier3: 10000, snack: 12000 };
const UNIT_HPP = { tier1: 5500, tier2: 5700, tier3: 2500, snack: 5400 };

function loadSnapshot() {
  return JSON.parse(readFileSync(SNAPSHOT_PATH, 'utf8'));
}

function clampInt(val, min, max, fallback = 0) {
  const n = Number(val);
  if (!Number.isFinite(n)) return fallback;
  return Math.max(min, Math.min(max, Math.round(n)));
}

function jakartaTime() {
  return new Date().toLocaleTimeString('id-ID', {
    timeZone: 'Asia/Jakarta',
    hour: '2-digit',
    minute: '2-digit',
    second: '2-digit',
    hour12: false,
  });
}

function createInitialState() {
  const snap = loadSnapshot();
  const baseTotals = snap.daily.reduce(
    (acc, d) => {
      acc.tier1 += d.tier1;
      acc.tier2 += d.tier2;
      acc.tier3 += d.tier3;
      acc.cups += d.cups;
      acc.snack += d.snack;
      acc.omzet += d.omzet;
      acc.qris += d.qris;
      acc.tunai += d.tunai;
      acc.hppResep += d.hppResep;
      return acc;
    },
    { tier1: 0, tier2: 0, tier3: 0, cups: 0, snack: 0, omzet: 0, qris: 0, tunai: 0, hppResep: 0 },
  );

  const minDay = snap.daily.reduce((m, d) => (d.cups < m.cups ? d : m), snap.daily[0]);
  const maxDay = snap.daily.reduce((m, d) => (d.cups > m.cups ? d : m), snap.daily[0]);

  return {
    snap,
    baseTotals,
    minDay,
    maxDay,
    liveShift: {
      day: snap.daily.length + 1,
      tier1: 0,
      tier2: 0,
      tier3: 0,
      cups: 0,
      snack: 0,
      omzet: 0,
      qris: 0,
      tunai: 0,
      hppResep: 0,
      ordersCount: 0,
    },
    stock: snap.stockOpname.map((s) => ({ ...s })),
    events: [
      {
        time: '23:15:00',
        type: 'audit',
        text: 'Penutupan Bulan-1 sinkron dari Excel (3.000 cup, Rp45.600.000). Alert: BHN-02 Susu UHT -4,50%.',
      },
    ],
    updatedAt: new Date().toISOString(),
  };
}

let state = createInitialState();

export function resetCafeState() {
  state = createInitialState();
  return getCafeMetrics();
}

export function simulateOrder(input = {}) {
  const randomBatch =
    input.tier1 === undefined && input.tier2 === undefined && input.tier3 === undefined && input.snack === undefined;

  const t1 = randomBatch ? 8 + Math.floor(Math.random() * 6) : clampInt(input.tier1, 0, 300, 0);
  const t2 = randomBatch ? 5 + Math.floor(Math.random() * 4) : clampInt(input.tier2, 0, 300, 0);
  const t3 = randomBatch ? 3 + Math.floor(Math.random() * 3) : clampInt(input.tier3, 0, 300, 0);
  const cups = t1 + t2 + t3;
  const snack = randomBatch ? Math.max(1, Math.round(cups * 0.25)) : clampInt(input.snack, 0, 300, 0);
  const milkWasteMl = clampInt(input.milkWasteMl, 0, 20000, 0);

  if (cups === 0 && snack === 0 && milkWasteMl === 0) {
    throw Object.assign(new Error('Minimal 1 cup minuman, 1 snack, atau waste untuk disimulasikan.'), { status: 400 });
  }

  const omzet =
    t1 * UNIT_PRICE.tier1 +
    t2 * UNIT_PRICE.tier2 +
    t3 * UNIT_PRICE.tier3 +
    snack * UNIT_PRICE.snack;
  const hppResep =
    t1 * UNIT_HPP.tier1 +
    t2 * UNIT_HPP.tier2 +
    t3 * UNIT_HPP.tier3 +
    snack * UNIT_HPP.snack;
  const qris = Math.round((omzet * 0.65) / 1000) * 1000;
  const tunai = omzet - qris;

  const ls = state.liveShift;
  ls.tier1 += t1;
  ls.tier2 += t2;
  ls.tier3 += t3;
  ls.cups += cups;
  ls.snack += snack;
  ls.omzet += omzet;
  ls.qris += qris;
  ls.tunai += tunai;
  ls.hppResep += hppResep;
  ls.ordersCount += 1;

  // Update stok 5 bahan kritis sesuai takaran resep standar
  const takeawayCups = Math.round(cups * 0.3);
  const usageDelta = {
    'BHN-01': t1 * 15 + t2 * 9 + t3 * 12,
    'BHN-02': t1 * 110 + t2 * 90,
    'BHN-04': t1 * 25,
    'BHN-07': t2 * 18,
    'BHN-10': takeawayCups,
  };

  for (const item of state.stock) {
    const used = usageDelta[item.code] || 0;
    const extraWaste = item.code === 'BHN-02' ? milkWasteMl : 0;
    item.theoreticalUsage += used;
    item.bookStock -= used;
    item.actualStock -= used + extraWaste;
    item.varianceQty = item.actualStock - item.bookStock;
    item.variancePct = Number(((item.varianceQty / item.theoreticalUsage) * 100).toFixed(2));
    item.lossRp = item.varianceQty < 0 ? Math.round(Math.abs(item.varianceQty) * item.unitPrice) : 0;
    item.status = Math.abs(item.varianceQty / item.theoreticalUsage) > 0.03 ? 'AUDIT BARISTA (>3%)' : 'AMAN';
  }

  const time = jakartaTime();
  const wasteNote = milkWasteMl > 0 ? ` + susut susu ${milkWasteMl}ml` : '';
  state.events.unshift({
    time,
    type: milkWasteMl > 0 ? 'alert' : 'pos',
    text: `POS #${ls.ordersCount}: +${cups} cup (T1:${t1}, T2:${t2}, T3:${t3}) & +${snack} snack = Rp${omzet.toLocaleString('id-ID')}${wasteNote}`,
  });
  state.events = state.events.slice(0, 10);
  state.updatedAt = new Date().toISOString();

  return getCafeMetrics();
}

export function getCafeMetrics() {
  const { snap, baseTotals, minDay, maxDay, liveShift, stock, events, updatedAt } = state;
  const { locked } = snap;

  const totalOmzet = baseTotals.omzet + liveShift.omzet;
  const totalHppResep = baseTotals.hppResep + liveShift.hppResep;
  const totalHpp = totalHppResep + locked.wasteAllowance;
  const grossProfit = totalOmzet - totalHpp;
  const ebitda = grossProfit - locked.opexCash;
  const netProfit = ebitda - locked.sinkingFund;
  const paybackRemaining = Math.max(0, locked.capex - ebitda);
  const paybackMonths = ebitda > 0 ? Number((locked.capex / ebitda).toFixed(2)) : null;

  const alerts = stock.filter((s) => s.status !== 'AMAN');
  const totalStockLossRp = stock.reduce((sum, s) => sum + s.lossRp, 0);

  return {
    source: snap.source,
    updatedAt,
    unit: snap.unit,
    locked,
    baseline: {
      days: snap.daily.length,
      ...baseTotals,
      minDay,
      maxDay,
    },
    liveShift: { ...liveShift },
    totals: {
      cups: baseTotals.cups + liveShift.cups,
      snack: baseTotals.snack + liveShift.snack,
      omzet: totalOmzet,
      hppResep: totalHppResep,
      hppTotal: totalHpp,
      grossProfit,
      grossMarginPct: Number(((grossProfit / totalOmzet) * 100).toFixed(2)),
      opexCash: locked.opexCash,
      ebitda,
      sinkingFund: locked.sinkingFund,
      netProfit,
      netMarginPct: Number(((netProfit / totalOmzet) * 100).toFixed(2)),
      paybackRemaining,
      paybackMonths,
    },
    stockOpname: stock,
    stockAlertsCount: alerts.length,
    totalStockLossRp,
    events,
  };
}

const rp = (n) => `Rp${Math.round(n).toLocaleString('id-ID')}`;

export function formatLiveContext() {
  const m = getCafeMetrics();
  const { baseline: b, liveShift: ls, totals: t, stockOpname, events } = m;
  const alerts = stockOpname
    .map((s) => `  - ${s.code} ${s.name}: variance ${s.variancePct > 0 ? '+' : ''}${s.variancePct}% (${s.varianceQty} ${s.unit}), rugi ${rp(s.lossRp)}, status=${s.status}`)
    .join('\n');
  const recent = events
    .slice(0, 3)
    .map((e) => `  - [${e.time}] ${e.text}`)
    .join('\n');

  return [
    `[DATA REAL-TIME OPERASIONAL | Sumber: ${m.source} | Update: ${m.updatedAt}]`,
    `- Baseline Bulan-1 (30 hari): ${b.cups} cup, ${b.snack} snack, Omzet ${rp(b.omzet)}, Hari teramai Hari-${b.maxDay.day} (${b.maxDay.cups} cup, ${rp(b.maxDay.omzet)}), Hari tersepi Hari-${b.minDay.day} (${b.minDay.cups} cup, ${rp(b.minDay.omzet)}).`,
    `- Simulasi Hari Berjalan (Hari-${ls.day}): ${ls.ordersCount} batch POS, ${ls.cups} cup (T1:${ls.tier1}, T2:${ls.tier2}, T3:${ls.tier3}), ${ls.snack} snack, Omzet ${rp(ls.omzet)} (QRIS ${rp(ls.qris)} | Tunai ${rp(ls.tunai)}).`,
    `- Akumulasi Live Saat Ini: ${t.cups} cup + ${t.snack} snack | Total Omzet ${rp(t.omzet)} | Total HPP ${rp(t.hppTotal)} | Laba Kotor ${rp(t.grossProfit)} (${t.grossMarginPct}%) | EBITDA ${rp(t.ebitda)} | Laba Bersih ${rp(t.netProfit)} (${t.netMarginPct}%) | Sisa CAPEX Belum Kembali ${rp(t.paybackRemaining)} (Payback ${t.paybackMonths} bln).`,
    `- Status Stock Opname 5 Bahan Kritis (Ambang batas 3%):`,
    alerts,
    `- Log Aktivitas Terbaru:`,
    recent,
  ].join('\n');
}
