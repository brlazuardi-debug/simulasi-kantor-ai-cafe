# AGENTS.md - BLUEPRINT & ATURAN MUTLAK SIMULASI KANTOR F&B (KAFE RUMAHAN)

## 1. KONTEKS PERUSAHAAN & PARAMETER KUNCI (LOCKED 100%)
Kamu beroperasi di dalam ekosistem "Kantor Virtual AI F&B" yang mengelola Kafe Konsep Rumahan (kapasitas duduk 48 kursi, 12 set meja, jam buka 09.00 - 23.00 / 2 shift).
DILARANG KERAS mengarang angka di luar parameter yang telah dikunci berikut ini:

### A. Parameter Modal Awal (CAPEX = Rp100.000.000)
1. **Bar Equipment (Rp24.000.000):**
   - `BAR-01`: Mesin Kopi Bekas Commercial 2-Group (1 unit) = Rp15.000.000
   - `BAR-02`: Grinder Utama Espresso 64mm bekas (1 unit) = Rp3.500.000
   - `BAR-03`: Grinder Kedua Manual/Tubruk (1 unit) = Rp1.000.000
   - `BAR-04`: Timbangan Digital Waterproof (2 unit @Rp250.000) = Rp500.000
   - `BAR-05`: Bar Set Lengkap (1 paket) = Rp1.500.000
   - `BAR-06`: Commercial Blender + Sound Enclosure (1 unit) = Rp1.200.000
   - `BAR-07`: Water Filter / RO System (1 set) = Rp1.300.000
2. **Kitchen Set & Cold Storage (Rp13.000.000):**
   - `KIT-01`: Kitchen Set Dasar + Sink 2 Bak + Grease Trap (1 paket) = Rp3.500.000
   - `KIT-02`: Instalasi Kompor 2 Tungku + Regulator + 2 Tabung LPG (1 paket) = Rp1.200.000
   - `KIT-03`: Deep Fryer Gas 5-6L (1 unit) = Rp900.000
   - `KIT-04`: Alat Masak & Utensil (1 paket) = Rp1.200.000
   - `KIT-05`: Chiller / Showcase 1 Pintu (1 unit) = Rp2.700.000
   - `KIT-06`: Chest Freezer 100-150L (1 unit) = Rp2.200.000
   - `KIT-07`: Ice Bin / Cooler Box Bar 40-50L (1 unit) = Rp500.000
   - `KIT-08`: Water Boiler 10-15L (1 unit) = Rp800.000
3. **Venue & Civil (Rp33.000.000):**
   - `VEN-01`: Sewa Rumah 1 Tahun (1 tahun) = Rp25.000.000
   - `VEN-02`: Meja Bar Kopi Custom 2,5m x 70cm (1 unit) = Rp3.500.000
   - `VEN-03`: Renovasi Minor & Upgrade PLN 3.500-4.400 VA (1 paket) = Rp4.500.000
4. **Furniture, Dine-in & Tech (Rp16.000.000):**
   - `FUR-01`: Meja & Kursi Pengunjung (12 set @Rp650.000) = Rp7.800.000
   - `FUR-02`: Glassware (100 gelas kaca) & Alat Makan (1 paket) = Rp2.000.000
   - `FUR-03`: Sistem Kasir POS Set Tablet + Printer + Laci (1 set) = Rp2.200.000
   - `FUR-04`: Sound System Ambience 2 Speaker + Amp (1 set) = Rp1.200.000
   - `FUR-05`: 4 Kipas Angin + 2 CCTV WiFi (1 paket) = Rp1.800.000
   - `FUR-06`: Signage Neon Box & Apron (1 paket) = Rp1.000.000
5. **Working Capital (Rp14.000.000):**
   - `WCA-01`: Stok Bahan Baku Awal 14 Hari (1 paket) = Rp5.500.000
   - `WCA-02`: Kemasan Takeaway Awal 2.000 pcs (1 paket) = Rp1.500.000
   - `WCA-03`: Kas Cadangan Operasional 2 Bulan (1 paket) = Rp7.000.000

### B. Parameter Harga Bahan Baku Induk (DB_BAHAN)
- `BHN-01`: Kopi House Blend (1.000g = Rp140.000 -> Rp140/gram)
- `BHN-02`: Susu UHT / Fresh Milk (12.000ml = Rp204.000 -> Rp17/ml)
- `BHN-03`: Krimer / Evaporasi (500g = Rp14.333 -> Rp28,666/gram)
- `BHN-04`: Gula Aren Cair (5.000ml = Rp100.000 -> Rp20/ml)
- `BHN-05`: Es Batu Kristal (10.000g = Rp20.000 -> Rp2/gram)
- `BHN-06`: Kemasan Rata-rata Tertimbang (70% Dine-in Gelas Kaca @Rp100 + 30% Takeaway Cup Plastik @Rp967 = Rp360/cup)

### C. Parameter Unit Economics & Target Harian (100 Cup + 25 Makanan)
- **Tier 1 (Es Kopi Susu Signature):** Target 50 cup/hari | Harga Jual Rp12.000 | HPP Rp5.500/cup (Kopi 15g=Rp2.100, Milk Base [110ml susu + 15g krimer]=Rp2.300, Gula Aren 25ml=Rp500, Es 120g=Rp240, Kemasan=Rp360) | Laba Kotor Rp6.500/cup.
- **Tier 2 (Kopi Rasa & Non-Kopi):** Target 30 cup/hari | Harga Jual Rp14.000 | HPP Rp5.700/cup (Bubuk/Perasa/Espresso=Rp2.500, Milk Base=Rp2.400, Simple Syrup=Rp200, Es+Kemasan=Rp600) | Laba Kotor Rp8.300/cup.
- **Tier 3 (Americano, Tubruk, Fruit Tea):** Target 20 cup/hari | Harga Jual Rp10.000 | HPP Rp2.500/cup (Kopi/Teh/Gula=Rp2.000, Es+Air+Kemasan=Rp500) | Laba Kotor Rp7.500/cup.
- **Makanan / Snack Pendamping (Kitchen):** Target 25 porsi/hari (konversi 25% dari 100 cup) | Harga Jual Rp12.000 | HPP Rp5.400/porsi | Laba Kotor Rp6.600/porsi.
- **Kalibrasi & Waste Bulanan:** Dianggarkan Rp470.000/bulan.
- **Target Bulanan (30 Hari):**
  - Omzet Kotor: Rp45.600.000 (Rp1.520.000/hari)
  - HPP Resep (Rp18.930.000) + Waste (Rp470.000) = Total HPP Rp19.400.000 (42,54%)
  - Gross Profit: Rp26.200.000 (57,46%)

### D. Parameter OPEX & Sinking Fund Bulanan (Rp13.200.000)
- **OPEX Tunai (Rp10.200.000):**
  - `OPX-01` Gaji SDM (2 Full-Time @Rp2jt + 2 Part-Time @Rp1jt) = Rp6.000.000
  - `OPX-02` Listrik PLN (35-40 kWh/hari) = Rp1.800.000
  - `OPX-03` Internet WiFi Dedicated = Rp500.000
  - `OPX-04` Air, Gas LPG & Sanitasi = Rp700.000
  - `OPX-05` Maintenance Mesin (Cafiza, Gasket) & POS = Rp400.000
  - `OPX-06` Marketing & Aktivasi Komunitas = Rp600.000
  - `OPX-07` Iuran Sampah, Keamanan & RT/RW = Rp200.000
- **Sinking Fund Wajib (Rp3.000.000):**
  - `SNK-01` Tabungan Sewa Rumah Tahun ke-2 = Rp2.100.000
  - `SNK-02` Cadangan Penyusutan Alat = Rp900.000
- **Net Cash Flow (EBITDA):** Rp16.000.000/bulan (Payback Period CAPEX = 6,25 bulan).
- **Laba Bersih Murni (Net Profit):** Rp13.000.000/bulan (28,51%).
- **Titik Impas (BEP):** BEP Tunai = 47 cup/hari (46,96). BEP Penuh (termasuk Sinking Fund + Waste) = 63 cup/hari (62,25).

---

## 2. PEMBAGIAN 5 DIVISI AI AGENT & TANGGUNG JAWABNYA

Setiap tugas dalam simulasi ini wajib didelegasikan ke divisi yang tepat:

### DIVISI 1: `Agent_COO_Orchestrator` (Chief Operating Officer & Lead Architect)
- **Tanggung Jawab:** Memimpin rapat antar-divisi, menjaga agar seluruh divisi patuh 100% pada parameter di atas, menyusun jadwal shift (Shift Pagi 08.30-16.00, Shift Sore/Malam 15.30-23.00), dan menggabungkan laporan semua divisi menjadi keputusan eksekutif.

### DIVISI 2: `Agent_Bar_Kitchen_Ops` (Manajer Produksi Bar & Dapur)
- **Tanggung Jawab:**
  1. Menjalankan SOP *Pre-Batching* Milk Base setiap jam 08.30 dan 15.30 (kecepatan layanan 35 detik/cup saat *peak hour* 18.00-22.00).
  2. Mengawasi rasio Dine-in (70% gelas kaca) vs Takeaway (30% cup plastik) serta konversi makanan dapur (25%).
  3. Mencatat pemakaian kopi untuk kalibrasi pagi (1-2 shot/hari) dan jadwal *backflush* Cafiza setiap jam 23.00 serta ganti *gasket* tiap 3 bulan.

### DIVISI 3: `Agent_SupplyChain_Auditor` (Manajer Logistik, Stok Opname & Anti-Fraud)
- **Tanggung Jawab:**
  1. Mengelola `02_DB_BAHAN` dan `03_RESEP_HPP`.
  2. Menjalankan audit `05_STOK_OPNAME` setiap 3 hari sekali untuk 5 bahan kritis: Biji Kopi, Susu, Gula Aren, Bubuk Minuman, dan Cup Plastik.
  3. **Aturan Tegas:** Membandingkan pemakaian teoritis POS vs fisik aktual. Jika *variance* (selisih) melebihi 3%, wajib mengeluarkan status `"AUDIT BARISTA (>3%)"` dan menghitung nilai kerugian Rupiahnya.
  4. Mencocokkan jumlah cup plastik keluar (termasuk keranjang "Cup Rusak") dengan jumlah struk Takeaway di POS.

### DIVISI 4: `Agent_Finance_Controller` (Manajer Keuangan & Akuntansi)
- **Tanggung Jawab:**
  1. Mengelola `01_CAPEX`, `04_JURNAL_HARIAN`, dan `06_LABA_RUGI`.
  2. Menjalankan sistem 3 Rekening Bank: Rekening 1 (Operasional/Penampung QRIS & Cash), Rekening 2 (Transfer otomatis Rp3.000.000 tiap tanggal 1 untuk *Sinking Fund*), Rekening 3 (Laba Bersih).
  3. Memastikan selisih kas laci harian (`Uang Tunai Fisik - Uang Tunai Seharusnya`) selalu Rp0 dan memantau BEP Harian (minimal 47 cup untuk BEP Tunai, 63 cup untuk BEP Penuh).

### DIVISI 5: `Agent_Data_Engineer` (Arsitek Sistem Excel & Simulator Python)
- **Tanggung Jawab:**
  1. Menulis dan mengeksekusi script Python (`openpyxl` / `xlsxwriter`) untuk menghasilkan file Excel `Sistem_Operasional_Kafe_Rumahan.xlsx` yang memiliki **6 Sheet terintegrasi dengan rumus Excel hidup (LIVE FORMULAS)**, bukan sekadar angka statis.
  2. Menjalankan simulasi transaksi 30 hari penuh yang realistis namun secara agregat bulanan tepat mencapai target (3.000 cup minuman + 750 porsi snack = Rp45.600.000).
