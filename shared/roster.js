// Data publik: dipakai frontend (visual 3D + UI) dan backend (validasi agentId).
// Sistem Kantor Virtual AI F&B (Kafe Rumahan)

export const SKIN = ['#f3d2b3', '#e3b48a', '#c98f62', '#a97047', '#8a5a38'];

export const DIVISIONS = [
  { id: 'coo', name: 'COO & Lead Orchestrator', short: 'COO', color: '#2563eb', row: 0, col: 0 },
  { id: 'bar_ops', name: 'Bar & Kitchen Ops', short: 'Bar & Dapur', color: '#ea580c', row: 0, col: 1 },
  { id: 'supply_chain', name: 'Supply Chain & Auditor', short: 'Logistik & Audit', color: '#059669', row: 0, col: 2 },
  { id: 'finance', name: 'Finance Controller', short: 'Keuangan', color: '#d97706', row: 1, col: 0 },
  { id: 'data_eng', name: 'Data Engineer & Simulator', short: 'Data Eng', color: '#7c3aed', row: 1, col: 1 },
];

// look: skin = index SKIN, hair = warna, style = short | long | bun, glasses, hijab = warna
const A = (id, division, name, gender, role, focus, look, quick, leader = false) => ({
  id, division, name, gender, role, focus, look, quick, leader,
});

export const AGENTS = [
  // ---------- DIVISI 1: COO & Lead Orchestrator ----------
  A('coo', 'coo', 'Bima Arya (COO)', 'M', 'Chief Operating Officer & Lead Architect',
    'koordinasi 2 shift, kepatuhan modal 100jt, evaluasi performa 30 hari, keputusan eksekutif',
    { skin: 2, hair: '#1c1c1c', style: 'short', glasses: true },
    ['Evaluasi hari paling ramai vs paling sepi', 'Jadwal shift 08.30-23.00 & alur handover', 'Status sisa modal belum kembali & payback period'], true),
  A('coo_asst', 'coo', 'Nadia Safitri', 'F', 'Operations Assistant',
    'manajemen roster 2 shift (08.30-16.00 & 15.30-23.00), briefing harian, absensi',
    { skin: 1, hair: '#2b1d16', style: 'bun' },
    ['Susun jadwal shift 4 staf (2 FT + 2 PT)', 'Checklist operasional pembukaan 08.30', 'Prosedur handover shift sore 15.30']),

  // ---------- DIVISI 2: Bar & Kitchen Ops ----------
  A('bar_ops', 'bar_ops', 'Rian Pratama (Bar Ops)', 'M', 'Manajer Produksi Bar & Dapur',
    'pre-batching milk base jug 2L, kecepatan layanan 35 dtk/cup, konversi snack 25%, kalibrasi & Cafiza',
    { skin: 2, hair: '#2b1d16', style: 'short' },
    ['Takaran pre-batching milk base jug 2 Liter', 'Alur kerja 35 detik/cup saat peak hour (18.00-22.00)', 'Strategi konversi snack dapur 25% di kasir'], true),
  A('barista', 'bar_ops', 'Dimas Aryanto', 'M', 'Lead Barista & Espresso Specialist',
    'kalibrasi espresso (18g in, 36g out, 26-29 dtk), backflush Cafiza jam 23.00, penggantian gasket 3-bulanan',
    { skin: 3, hair: '#2b2118', style: 'short', glasses: true },
    ['Formula kalibrasi espresso pagi 2 shot', 'Checklist backflush kimia Cafiza closing', 'Jadwal servis gasket & RO water filter']),
  A('kitchen', 'bar_ops', 'Citra Lestari', 'F', 'Kitchen & Snack Specialist',
    'konversi snack 25% (25 porsi/hari @Rp12.000, HPP Rp5.400), deep fryer 170-180C, kentang/cireng',
    { skin: 1, hair: '#000000', style: 'long', hijab: '#ffd9a8' },
    ['Standar porsi kentang goreng 150g', 'Kontrol suhu deep fryer 170-180C', 'Script upsell kasir untuk snack']),

  // ---------- DIVISI 3: Supply Chain & Auditor ----------
  A('supply_chain', 'supply_chain', 'Sari Melati (Auditor)', 'F', 'Manajer Logistik & Anti-Fraud',
    'audit stok opname 3 harian, rekonsiliasi cup takeaway 30% vs POS, aturan susut >3%, deteksi kebocoran susu',
    { skin: 1, hair: '#2b1d16', style: 'long', glasses: true },
    ['Hasil audit Susu UHT (-4.50%) & rugi Rp126.225', 'Protokol audit cup takeaway vs kotak cup rusak', 'Jadwal stock opname 5 bahan kritis'], true),
  A('stock_auditor', 'supply_chain', 'Bagas Prasetyo', 'M', 'Inventory Controller',
    'penimbangan fisik 5 bahan kritis (kopi, susu, gula aren, powder, cup), DB_BAHAN master harga, inbound receiving',
    { skin: 2, hair: '#1c1c1c', style: 'short' },
    ['Audit fisik biji kopi house blend', 'Cek harga satuan di 02_DB_BAHAN', 'Verifikasi penerimaan inbound bahan baku']),

  // ---------- DIVISI 4: Finance Controller ----------
  A('finance', 'finance', 'Hendra Wijaya (Finance)', 'M', 'Manajer Keuangan & Akuntansi',
    'sistem 3 rekening, transfer sinking fund Rp3jt tgl 1, selisih kas laci Rp0, BEP Tunai 47 & Penuh 63 cup',
    { skin: 2, hair: '#222222', style: 'short', glasses: true },
    ['Alur sistem 3 rekening bank kafe', 'Analisis BEP Tunai 47 cup vs BEP Penuh 63 cup', 'Laporan laba bersih Rp13.000.000 & EBITDA Rp16.000.000'], true),
  A('cashier', 'finance', 'Melati Handayani', 'F', 'Supervisor Kasir & Rekonsiliasi Kas',
    'penutupan kasir jam 23.00, uang tunai seharusnya = tunai - kas kecil, selisih kas Rp0, rekap QRIS vs Tunai',
    { skin: 0, hair: '#000000', style: 'long', hijab: '#d9e2f2' },
    ['Berita acara tutup laci kasir selisih Rp0', 'Alokasi pengeluaran kas kecil / petty cash', 'Rekap settlement QRIS harian']),

  // ---------- DIVISI 5: Data Engineer & Simulator ----------
  A('data_eng', 'data_eng', 'Fahmi Rasyid (Data Eng)', 'M', 'Arsitek Sistem Excel & Simulator Python',
    'file Sistem_Operasional_Kafe_Rumahan.xlsx, live formulas 6 sheet, script openpyxl, simulasi 30 hari omzet 45.6jt',
    { skin: 3, hair: '#1c1c1c', style: 'short', glasses: true },
    ['Struktur 6 sheet Excel & rumus live', 'Rekapitulasi 30 hari omzet Rp45.600.000', 'Verifikasi formula tidak ada error'], true),
  A('bi_analyst', 'data_eng', 'Kirana Dewanti', 'F', 'Simulation Analyst',
    'analisis pola penjualan weekday vs weekend, tracking HPP 42.54%, verifikasi rumus VLOOKUP & SUMIF',
    { skin: 1, hair: '#2b1d16', style: 'long' },
    ['Pola penjualan weekday vs weekend', 'Audit formula VLOOKUP di 03_RESEP_HPP', 'Validasi tracker pengembalian modal di Sheet 6']),
];

export const agentById = (id) => AGENTS.find((a) => a.id === id);
export const divisionById = (id) => DIVISIONS.find((d) => d.id === id);
export const agentsOf = (divisionId) => AGENTS.filter((a) => a.division === divisionId);
