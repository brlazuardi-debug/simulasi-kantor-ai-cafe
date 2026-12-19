# STANDAR OPERASIONAL PROSEDUR (SOP) AUDIT STOK & ANTI-FRAUD
**Kode Dokumen:** `SOP-SCM-02`  
**Penanggung Jawab:** `Agent_SupplyChain_Auditor` (Manajer Logistik, Stok Opname & Anti-Fraud)  
**Tujuan:** Mencegah kebocoran bahan baku, transaksi tidak tercatat (*unregistered sales*), dan memvalidasi keakuratan HPP harian.

---

## 1. PENGAWASAN 5 BAHAN KRITIS (*HIGH-RISK INGREDIENTS*)
Audit stok berfokus ketat pada 5 komoditas bahan baku bernilai tinggi yang rentan terhadap penyusutan, salah takar, atau penggelapan:

1. **Biji Kopi House Blend (`BHN-01`):** Rp140/gram (Standar dose espresso 15g/cup).
2. **Susu UHT / Fresh Milk (`BHN-02`):** Rp17/ml (Standar 110ml/cup Tier 1).
3. **Gula Aren Cair (`BHN-04`):** Rp20/ml (Standar 25ml/cup Tier 1).
4. **Bubuk Minuman & Flavoring:** Rp100 - Rp250/gram (Bahan baku utama Tier 2).
5. **Cup Plastik Takeaway 16oz (`BHN-10`):** Rp967/pcs (Komponen takeaway murni 30% dari rata-rata kemasan `BHN-06`; indikator utama jumlah cup terjual).

---

## 2. JADWAL & PROTOKOL STOCK OPNAME 3 HARIAN
Stock Opname (SO) wajib dilaksanakan setiap **3 hari sekali** pada pukul 23.15 WIB (setelah closing kasir dan mesin kopi selesai dibackflush) oleh Barista Penanggung Jawab Shift bersama Auditor.

### Alur Rekonsiliasi Sistem:
1. **Tarik Laporan POS:** Unduh rekap penjualan agregat 3 hari dari Sistem Kasir POS (`FUR-03`).
2. **Hitung Konsumsi Teoritis (System Usage):**
   $$\text{Konsumsi Teoritis} = \sum (\text{Qty Item Terjual} \times \text{Gramasi Resep Induk})$$
3. **Hitung Stok Akhir Teoritis:**
   $$\text{Stok Akhir Buku} = \text{Stok Awal} + \text{Penerimaan Barang (Inbound)} - \text{Konsumsi Teoritis} - \text{Kalibrasi Tercatat}$$
4. **Penimbangan Fisik Aktual (Actual Physical Count):**
   - Biji kopi, bubuk, dan gula cair ditimbang menggunakan timbangan digital presisi (`BAR-04`).
   - Susu UHT dihitung jumlah pack utuh (1.000 ml) ditambah sisa di jug ukur mililiter.
   - Cup plastik takeaway dihitung per slop (50 pcs) dan lembaran lepas.

---

## 3. ATURAN TOLERANSI SUSUT & AMBANG BATAS AUDIT BARISTA (>3%)

### Rumus Selisih (Variance):
$$\text{Variance \%} = \frac{\text{Stok Fisik Aktual} - \text{Stok Akhir Buku}}{\text{Konsumsi Teoritis}} \times 100\%$$

### Matriks Keputusan Audit:
| Rentang Variance | Status Audit | Tindakan Operasional |
|---|---|---|
| **-1.0\% s/d +1.0\%** | `EXCELLENT` | Operasional bar sangat presisi. Bonus apresiasi shift. |
| **-3.0\% s/d -1.1\%** | `AMAN / WAJAR` | Susut wajar akibat sisa tetesan jug, *cling* grinder, atau uap. Evaluasi minor. |
| **< -3.0\% (Minus > 3\%)** | **`AUDIT BARISTA (>3%)`** | **STATUS MERAH:** Investigasi mendalam, hitung nilai kerugian Rupiah, dan buat Berita Acara Pemeriksaan (BAP). |

### Sanksi & Kompensasi Kerugian:
Jika ditemukan status **`AUDIT BARISTA (>3%)`**:
1. Selisih fisik dikalikan harga satuan induk (`02_DB_BAHAN`).
2. Barista on-duty wajib memberikan klarifikasi tertulis dalam 1x24 jam.
3. Bila selisih terbukti akibat kelalaian takar atau minuman gratis tanpa struk (*unauthorized free drinks*), nilai kerugian dipotong dari tunjangan operasional shift terkait.

---

## 4. AUDIT FISIK CUP PLASTIK VS LAPORAN POS TAKEAWAY (30%)
Cup plastik merupakan instrumen anti-fraud paling efektif karena tidak dapat didaur ulang dan memiliki nomor seri/kemasan fisik yang pasti.

1. **Rasio Penjualan Standar:**
   - 70% Pelanggan Dine-in: Wajib menggunakan Gelas Kaca (`FUR-02`). Biaya pemakaian Rp100/serve (penyusutan/cuci).
   - 30% Pelanggan Takeaway: Menggunakan Cup Plastik 16oz + Sealer/Lid (`BHN-10`).
2. **Kotak Sampah Akrilik Transparan "Cup Rusak":**
   - Barista dilarang membuang cup plastik salah cetak, bocor, atau gagal seal ke tempat sampah umum.
   - Seluruh cup reject wajib dimasukkan ke kotak transparan khusus berlabel *"CUP RUSAK"*.
3. **Formula Rekonsiliasi Harian:**
   $$\text{Cup Keluar Fisik} = \text{Struk Takeaway di POS} + \text{Jumlah Fisik di Kotak Cup Rusak}$$
4. **Indikator Pelanggaran Berat:**
   Jika `Stok Fisik Cup Berkurang > (Struk POS Takeaway + Cup Rusak)`, maka dapat dipastikan terjadi transaksi tunai yang tidak diinput ke kasir (*pocketing cash*). Kasus ini langsung diteruskan ke `Agent_COO_Orchestrator` untuk tindakan disipliner.
