# STANDAR OPERASIONAL PROSEDUR (SOP) KEUANGAN & MANAJEMEN 3 REKENING
**Kode Dokumen:** `SOP-FIN-03`  
**Penanggung Jawab:** `Agent_Finance_Controller` (Manajer Keuangan & Akuntansi)  
**Tujuan:** Menjamin integritas arus kas, kepatuhan alokasi sinking fund, penutupan risiko modal kerja, dan ketercapaian target laba bersih.

---

## 1. SISTEM ARSITEKTUR 3 REKENING BANK
Untuk mencegah tercampurnya uang operasional, cadangan modal, dan laba pemilik, kafe wajib memisahkan likuiditas ke dalam **3 rekening terpisah**:

```
[Transaksi Konsumen (QRIS + Tunai)]
             │
             ▼
┌──────────────────────────────────────────────┐
│        REKENING 1: OPERASIONAL UTAMA         │
│  - Penampung settlement QRIS harian          │
│  - Penampung setoran tunai laci kasir        │
│  - Pembayaran belanja bahan & OPEX tunai     │
└──────┬────────────────────────────────┬──────┘
       │ (Setiap tgl 1: Rp3.000.000)    │ (Akhir bulan: Net Profit)
       ▼                                ▼
┌──────────────────────────────┐ ┌──────────────────────────────┐
│  REKENING 2: SINKING FUND    │ │  REKENING 3: LABA BERSIH     │
│ - Tabungan Sewa: Rp2.100.000 │ │ - Dividen Pemilik Kafe       │
│ - Cadangan Alat: Rp900.000   │ │ - Akumulasi Retained Earning │
│ (DILARANG DIAMBIL UTK OPEX)  │ │ (Net Profit: ~Rp13.000.000)  │
└──────────────────────────────┘ └──────────────────────────────┘
```

1. **Rekening 1 - Operasional / Cash Pool:**
   - Menampung seluruh settlement QRIS (H+1 pagi) dan setoran tunai harian.
   - Digunakan untuk membayar belanja repeat order bahan baku mingguan dan pembayaran OPEX tunai bulanan (`OPX-01` s/d `OPX-07` = Rp10.200.000).
2. **Rekening 2 - Sinking Fund & Cadangan Aset (Terkunci):**
   - **Wajib ditransfer setiap tanggal 1 sebesar Rp3.000.000 flat.**
   - Alokasi: Rp2.100.000 (`SNK-01` tabungan sewa tempat tahun ke-2 agar tidak pusing saat perpanjangan Rp25jt) dan Rp900.000 (`SNK-02` cadangan penggantian/servis besar alat).
   - *Status rekening: Tidak boleh memiliki kartu debit operasional atau akses belanja harian.*
3. **Rekening 3 - Laba Bersih / Dividen:**
   - Ditransfer setelah penutupan buku akhir bulan setelah EBITDA dipotong Sinking Fund.
   - Estimasi laba bersih bulanan target: Rp13.000.000 (28,51% margin bersih).

---

## 2. REKONSILIASI KAS LACI HARIAN (DAILY CASH COUNT)
Setiap malam pada pukul 23.00 WIB, kasir dan supervisor shift malam wajib menjalankan formulir berita acara tutup laci kasir (`04_JURNAL_HARIAN`).

### Rumus Perhitungan Kasir:
$$\text{Uang Tunai Seharusnya} = \text{Penjualan Kasir Tunai (Cash)} - \text{Pengeluaran Kas Kecil (Petty Cash)}$$
$$\text{Selisih Kas} = \text{Uang Tunai Fisik di Laci} - \text{Uang Tunai Seharusnya}$$

### Aturan Ketat Selisih Kas:
- **Toleransi:** **Rp0 (Nol Rupiah)**.
- **Shortage (Kurang):** Jika `Selisih Kas < 0`, kasir on-duty wajib mengganti kekurangan tunai secara tunai malam itu juga sebelum meninggalkan kafe.
- **Overage (Lebih):** Jika `Selisih Kas > 0`, uang lebih wajib disetor ke kas kafe dan dibukukan sebagai Pendapatan Lain-lain (bukan milik kasir).
- **Setoran Bersih:** Seluruh uang fisik setelah dikurangi modal kas awal laci (Rp200.000) wajib dimasukkan ke dalam amplop setoran bersegel untuk disetorkan ke bank via ATM CRM keesokan harinya.

---

## 3. TABEL SKENARIO BREAK-EVEN POINT (BEP) VS TARGET 100 CUP

Berikut adalah batas titik impas kafe berdasarkan struktur biaya tetap (Fixed OPEX) dan margin kontribusi rata-rata:

| Parameter | Skenario A: BEP Tunai | Skenario B: BEP Penuh | Skenario C: Target Operasional |
|---|---|---|---|
| **Komponen Biaya Bulanan** | Hanya OPEX Tunai (Rp10.200.000) | OPEX Tunai + Sinking Fund + Waste (Rp13.670.000) | OPEX Tunai + Sinking Fund + Waste + Net Profit Target |
| **Beban Harian yang Harus Ditutup** | Rp340.000 / hari | Rp455.667 / hari | Rp1.520.000 / hari (Omzet) |
| **Rata-rata Margin per Minuman** | ~Rp7.240 / cup | ~Rp7.320 / cup (Weighted) | Multi-tier mix + Snack |
| **Target Volume Minuman** | **47 cup / hari** (46,96) | **63 cup / hari** (62,25) | **100 cup / hari** |
| **Target Volume Snack** | 0 porsi | 0 porsi | **25 porsi / hari** |
| **Omzet Kotor Bulanan** | Rp16.920.000 | Rp22.680.000 | **Rp45.600.000** |
| **EBITDA Bulanan** | Rp0 (Pas-pasan kas) | Rp3.470.000 | **Rp16.000.000** |
| **Sinking Fund Terpenuhi?** | TIDAK (Rawan bangkrut thn ke-2) | YA (Rp3.000.000 penuh) | **YA (Rp3.000.000 penuh)** |
| **Laba Bersih Pemilik** | Rp0 | Rp0 | **Rp13.000.000 / bulan** |
| **Status Kafe** | Zona Bahaya Minimal | Zona Bertahan Aman | **ZONA SEHAT TUMBUH & INVESTASI** |

### Evaluasi Kinerja Harian:
- Jika penjualan harian di bawah **47 cup**, Manajer Shift wajib menyalakan alarm waspada dan mengevaluasi promosi komunitas lokal.
- Ketercapaian **100 cup minuman + 25 porsi snack** menjamin pengembalian seluruh modal awal (CAPEX Rp100.000.000) dalam waktu **6,25 bulan**.
