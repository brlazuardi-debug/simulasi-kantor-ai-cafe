# Kantor AI: 3D Virtual F&B Office & Operational Simulation Engine

Simulasi ekosistem **"Kantor Virtual AI F&B"** yang menggabungkan kantor isometrik 3D interaktif (Three.js), orkestrasi 11 agen AI dalam 5 divisi, simulator transaksi POS & stok opname real-time, serta generator sistem akuntansi Excel 6-sheet ber-rumus hidup.

> **Catatan Transparansi Data & Atribusi**
> - **Arsitektur Dasar Web 3D & Streaming Chat:** Diadaptasi dari proyek sumber terbuka [`Devanrifan/kantor-ai-agent-local`](https://github.com/Devanrifan/kantor-ai-agent-local) (scene Three.js isometrik, SSE chat streaming, access gate, dan adapter model lokal OpenAI-compatible).
> - **Pengembangan Simulasi Kafe & Keuangan F&B:** Seluruh parameter kafe rumahan (`AGENTS.md`), 5 divisi & 11 agen F&B (`shared/roster.js`, `server/prompts.js`), engine state POS & audit anti-fraud (`server/cafeState.js`, Live Simulator HUD), generator & verifikator Excel Python (`generate_cafe_system.py`, `verify_cafe_system.py`), dokumen SOP (`docs/`), dan laporan eksekutif (`LAPORAN_BULAN_1_EKSEKUTIF.md`) dibangun khusus untuk simulasi operasional ini.
> - **Sifat Data:** Angka keuangan 30 hari bersumber dari baseline simulasi terkunci yang tersinkron di `Sistem_Operasional_Kafe_Rumahan.xlsx` dan `data/cafe_snapshot.json`, serta dapat disimulasikan secara dinamis di memori server via panel **Simulasi POS** (bukan integrasi ke mesin kasir eksternal).

---

## Arsitektur 5 Divisi & 11 AI Agent

| Divisi | Leader | Anggota Tim | Fokus Utama |
|---|---|---|---|
| **COO & Lead Orchestrator** | Bima Arya (`#coo`) | Nadia Safitri (`#coo_asst`) | Evaluasi 30 hari, jadwal 2 shift (`08.30–23.00`), payback CAPEX Rp100jt |
| **Bar & Kitchen Ops** | Rian Pratama (`#bar_ops`) | Dimas Aryanto (`#barista`), Citra Lestari (`#kitchen`) | *Pre-batching* milk base jug 2L, SLA 35 detik/cup, kalibrasi & Cafiza, konversi snack 25% |
| **Supply Chain & Auditor** | Sari Melati (`#supply_chain`) | Bagas Prasetyo (`#stock_auditor`) | Stock opname 3 harian 5 bahan kritis, aturan susut `>3%` (`AUDIT BARISTA`), rekonsiliasi cup |
| **Finance Controller** | Hendra Wijaya (`#finance`) | Melati Handayani (`#cashier`) | Sistem 3 rekening bank, sinking fund Rp3jt/bln, tutup kasir selisih Rp0, BEP 47 / 63 cup |
| **Data Engineer & Simulator** | Fahmi Rasyid (`#data_eng`) | Kirana Dewanti (`#bi_analyst`) | Workbook Excel 6 sheet live formula, sinkronisasi `data/cafe_snapshot.json`, validasi rumus |

---

## Fitur Utama

1. **Kantor Isometrik 3D Interaktif (Three.js):** 5 ruang divisi + Pantry dengan navigasi klik, pan, zoom, status pengetikan real-time, dan deep-link ke agen (mis. `/#coo`, `/#supply_chain`).
2. **Live Simulator POS & Audit Stok (`/api/cafe/metrics`, `/api/cafe/simulate`):**
   - Klik tombol **Simulasi POS** di bar atas untuk memicu batch order acak, skenario *Rush Hour* (+25 cup), atau simulasi kebocoran susu (+500 ml susut) dan melihat dampaknya langsung pada Omzet, Laba Bersih, Payback CAPEX, serta status `AUDIT BARISTA (>3%)`.
   - Seluruh perubahan state langsung terbaca oleh agen AI di percakapan berikutnya (baik di Mode Demo maupun Mode Live LLM).
3. **Mode Demo & Mode Live (Claude API / Model Lokal):**
   - **Mode Demo (Default):** Berjalan tanpa API key dengan jawaban terstruktur yang membaca data live dari `cafeState`.
   - **Mode Live Claude:** Memakai `@anthropic-ai/sdk` (streaming SSE).
   - **Mode Live Lokal:** Mendukung `llama.cpp`, LM Studio, atau Ollama (`MODEL_LEADER=local:...`) dengan filter `<think>...</think>` untuk Qwen3.
4. **Delegasi Tugas Leader ke Tim:** Sertakan kata `/tim` atau `delegasikan` saat mengobrol dengan leader (`Bima`, `Rian`, `Sari`, `Hendra`, `Fahmi`) untuk memecah tugas ke anggota divisinya lalu menggabungkan hasil review akhir.
5. **Sistem Excel 6-Sheet + Verifikasi Otomatis:**
   - `01_CAPEX` (27 item modal Rp100.000.000 + penyusutan)
   - `02_DB_BAHAN` (10 bahan baku induk + satuan)
   - `03_RESEP_HPP` (`VLOOKUP` otomatis ke `02_DB_BAHAN`)
   - `04_JURNAL_HARIAN` (simulasi 30 hari: 3.000 cup + 750 snack = Rp45.600.000)
   - `05_STOK_OPNAME` (deteksi otomatis `>3%` & nilai kerugian Rupiah)
   - `06_LABA_RUGI` (EBITDA Rp16.000.000, Net Profit Rp13.000.000, Payback 6,25 bulan)

---

## Cara Menjalankan (Quickstart)

### 1. Prasyarat
- **Node.js 20+**
- **Python 3.10+** dengan `openpyxl` (hanya jika ingin meng-generate ulang file Excel & snapshot JSON)

### 2. Menjalankan Aplikasi Web (Mode Demo Siap Pakai)

```bash
git clone https://github.com/brlazuardi-debug/simulasi-kantor-ai-cafe.git
cd simulasi-kantor-ai-cafe
npm install
cp env.example .env
npm run dev
```

Lalu buka browser ke `http://localhost:5173` (atau `npm run build && npm start` untuk menjalankan mode produksi di `http://127.0.0.1:3001`).

### 3. Mengaktifkan Live AI (Opsional)

- **Via Claude API:** isi `ANTHROPIC_API_KEY` di `.env` dan pastikan baris `MODEL_LEADER=local:...` tetap dikomentari (default memakai `claude-sonnet-4-5` untuk leader & `claude-haiku-4-5-20251001` untuk tim).
- **Via Model Lokal (`llama.cpp` / LM Studio / Ollama):** jalankan server model lokal (mis. port `8080`), lalu aktifkan di `.env`:

```dotenv
MODEL_LEADER=local:qwen3-4b
MODEL_TEAM=local:qwen3-4b
LOCAL_LLM_URL=http://127.0.0.1:8080/v1
LOCAL_NO_THINK=1
MAX_TOKENS=700
```

> Jika memublikasikan aplikasi ke jaringan/internet, **wajib** isi `ACCESS_CODE` di `.env` dan jalankan di balik reverse proxy HTTPS. Jangan pernah meng-commit `.env`.

### 4. Generate & Verifikasi Ulang Workbook Excel

File `Sistem_Operasional_Kafe_Rumahan.xlsx` dan `data/cafe_snapshot.json` sudah tersedia di repo. Untuk meng-generate dan memverifikasi ulang:

```bash
pip install -r requirements.txt
python3 generate_cafe_system.py
python3 verify_cafe_system.py
```

Atau menggunakan `uv`:

```bash
uv run --with openpyxl python3 generate_cafe_system.py
uv run --with openpyxl python3 verify_cafe_system.py
```

---

## Struktur Proyek

```text
AGENTS.md                        Blueprint & parameter terkunci kafe rumahan
LAPORAN_BULAN_1_EKSEKUTIF.md     Ringkasan eksekutif performa 30 hari & temuan audit
Sistem_Operasional_Kafe_Rumahan.xlsx  Workbook Excel 6-sheet dengan live formulas
generate_cafe_system.py          Generator workbook Excel & snapshot JSON
verify_cafe_system.py            Script verifikasi integritas formula & angka
data/cafe_snapshot.json          Snapshot data terkalibrasi untuk backend Node.js
docs/                            SOP Bar & Dapur, Audit Stok Anti-Fraud, Keuangan 3 Rekening
shared/roster.js                 Definisi 5 divisi & 11 AI agent (frontend + backend)
server/
  index.js                       Express API, SSE /api/chat, /api/cafe/metrics & /simulate
  cafeState.js                   State simulator POS & stock opname real-time
  prompts.js                     System prompt terkalibrasi parameter terkunci & live context
  delegate.js                    Orkestrator delegasi tugas leader ke tim
  local.js                       Adapter streaming OpenAI-compatible (model lokal)
src/
  main.js                        Entrypoint UI, navigasi ruangan, gate, & Live Simulator HUD
  office.js, stage.js            Scene Three.js isometrik & kontrol kamera
  character.js, furniture.js     Model 3D karakter & properti ruangan
  panel.js, chat.js, tags.js     Panel chat streaming SSE & tag nama 3D
```
