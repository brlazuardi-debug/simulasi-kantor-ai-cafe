"""
Script Generator Sistem Operasional Kafe Rumahan
Menghasilkan file Excel Sistem_Operasional_Kafe_Rumahan.xlsx dengan 6 Sheet ber-rumus hidup (LIVE FORMULAS).
Presisi 100% sesuai AGENTS.md dan instruksi pengguna.
"""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()
ws1 = wb.active
ws1.title = "01_CAPEX"

# Styling constants
font_header = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
font_title = Font(name="Calibri", size=14, bold=True, color="1E293B")
font_subtitle = Font(name="Calibri", size=10, italic=True, color="64748B")
font_bold = Font(name="Calibri", size=11, bold=True, color="0F172A")
font_normal = Font(name="Calibri", size=10, color="0F172A")
font_alert = Font(name="Calibri", size=11, bold=True, color="B91C1C")
font_safe = Font(name="Calibri", size=11, bold=True, color="047857")

fill_header = PatternFill(start_color="1E3A8A", end_color="1E3A8A", fill_type="solid") # Dark Blue
fill_subheader = PatternFill(start_color="2563EB", end_color="2563EB", fill_type="solid")
fill_zebra = PatternFill(start_color="F8FAFC", end_color="F8FAFC", fill_type="solid")
fill_total = PatternFill(start_color="E2E8F0", end_color="E2E8F0", fill_type="solid")
fill_alert = PatternFill(start_color="FEE2E2", end_color="FEE2E2", fill_type="solid")
fill_safe = PatternFill(start_color="D1FAE5", end_color="D1FAE5", fill_type="solid")

thin_border_side = Side(border_style="thin", color="CBD5E1")
thick_top_double_bottom = Border(
    top=Side(border_style="thin", color="0F172A"),
    bottom=Side(border_style="double", color="0F172A"),
    left=thin_border_side,
    right=thin_border_side
)
box_border = Border(left=thin_border_side, right=thin_border_side, top=thin_border_side, bottom=thin_border_side)

align_center = Alignment(horizontal="center", vertical="center")
align_left = Alignment(horizontal="left", vertical="center")
align_right = Alignment(horizontal="right", vertical="center")

def apply_table_styles(ws, start_row, end_row, start_col, end_col):
    for r in range(start_row, end_row + 1):
        for c in range(start_col, end_col + 1):
            cell = ws.cell(row=r, column=c)
            cell.border = box_border
            if r % 2 == 1 and r > start_row and cell.fill.fill_type is None:
                cell.fill = fill_zebra

# ==========================================
# SHEET 1: 01_CAPEX
# Kolom:
# A: Kode Item
# B: Kategori
# C: Nama Item / Spesifikasi
# D: Qty
# E: Harga Satuan Anggaran (Rp)
# F: Total Anggaran (Rp) -> =D*E
# G: Realisasi Pembelian (Rp)
# H: Selisih / Efisiensi (Rp) -> =F-G
# I: Masa Manfaat (Bulan)
# J: Penyusutan Bulanan (Rp) -> =IF(I>0, G/I, 0)
# ==========================================
ws1.views.sheetView[0].showGridLines = True
ws1["A1"] = "SISTEM ANGGARAN MODAL AWAL (CAPEX) KAFE RUMAHAN"
ws1["A1"].font = font_title
ws1["A2"] = "Total Alokasi Modal: Rp100.000.000 | 27 Item Investasi & Working Capital"
ws1["A2"].font = font_subtitle

headers1 = [
    "Kode Item", "Kategori", "Nama Item / Spesifikasi", "Qty",
    "Harga Satuan Anggaran (Rp)", "Total Anggaran (Rp)", "Realisasi Pembelian (Rp)",
    "Selisih / Efisiensi (Rp)", "Masa Manfaat (Bulan)", "Penyusutan Bulanan (Rp)"
]

ws1.append([]) # row 3 empty
ws1.append(headers1) # row 4
for c_idx in range(1, len(headers1) + 1):
    cell = ws1.cell(row=4, column=c_idx)
    cell.font = font_header
    cell.fill = fill_header
    cell.alignment = align_center

capex_data = [
    # Bar Equipment (Rp24.000.000)
    ("BAR-01", "Bar Equipment", "Mesin Kopi Bekas Commercial 2-Group", 1, 15000000, 15000000, 36),
    ("BAR-02", "Bar Equipment", "Grinder Utama Espresso 64mm bekas", 1, 3500000, 3500000, 36),
    ("BAR-03", "Bar Equipment", "Grinder Kedua Manual/Tubruk", 1, 1000000, 1000000, 36),
    ("BAR-04", "Bar Equipment", "Timbangan Digital Waterproof", 2, 250000, 500000, 24),
    ("BAR-05", "Bar Equipment", "Bar Set Lengkap (Tamper, Pitcher, Knockbox, dll)", 1, 1500000, 1500000, 24),
    ("BAR-06", "Bar Equipment", "Commercial Blender + Sound Enclosure", 1, 1200000, 1200000, 24),
    ("BAR-07", "Bar Equipment", "Water Filter / RO System 4-Stage", 1, 1300000, 1300000, 24),
    
    # Kitchen Set & Cold Storage (Rp13.000.000)
    ("KIT-01", "Kitchen & Cold", "Kitchen Set Dasar + Sink 2 Bak + Grease Trap", 1, 3500000, 3500000, 36),
    ("KIT-02", "Kitchen & Cold", "Instalasi Kompor 2 Tungku + Regulator + 2 Tabung LPG", 1, 1200000, 1200000, 36),
    ("KIT-03", "Kitchen & Cold", "Deep Fryer Gas 5-6L", 1, 900000, 900000, 24),
    ("KIT-04", "Kitchen & Cold", "Alat Masak & Utensil Dapur", 1, 1200000, 1200000, 24),
    ("KIT-05", "Kitchen & Cold", "Chiller / Showcase 1 Pintu Bar", 1, 2700000, 2700000, 36),
    ("KIT-06", "Kitchen & Cold", "Chest Freezer 100-150L", 1, 2200000, 2200000, 36),
    ("KIT-07", "Kitchen & Cold", "Ice Bin / Cooler Box Bar 40-50L", 1, 500000, 500000, 24),
    ("KIT-08", "Kitchen & Cold", "Water Boiler 10-15L", 1, 800000, 800000, 24),

    # Venue & Civil (Rp33.000.000)
    ("VEN-01", "Venue & Civil", "Sewa Rumah 1 Tahun Dimuka", 1, 25000000, 25000000, 12),
    ("VEN-02", "Venue & Civil", "Meja Bar Kopi Custom 2,5m x 70cm", 1, 3500000, 3500000, 36),
    ("VEN-03", "Venue & Civil", "Renovasi Minor & Upgrade PLN 3.500-4.400 VA", 1, 4500000, 4500000, 12),

    # Furniture, Dine-in & Tech (Rp16.000.000)
    ("FUR-01", "Furniture & Tech", "Meja & Kursi Pengunjung (12 set)", 12, 650000, 7800000, 36),
    ("FUR-02", "Furniture & Tech", "Glassware (100 gelas kaca) & Alat Makan", 1, 2000000, 2000000, 24),
    ("FUR-03", "Furniture & Tech", "Sistem Kasir POS Set Tablet + Printer + Laci Kasir", 1, 2200000, 2200000, 24),
    ("FUR-04", "Furniture & Tech", "Sound System Ambience 2 Speaker + Amp", 1, 1200000, 1200000, 36),
    ("FUR-05", "Furniture & Tech", "4 Kipas Angin + 2 CCTV WiFi", 1, 1800000, 1800000, 24),
    ("FUR-06", "Furniture & Tech", "Signage Neon Box & Apron Barista", 1, 1000000, 1000000, 24),

    # Working Capital (Rp14.000.000)
    ("WCA-01", "Working Capital", "Stok Bahan Baku Awal 14 Hari", 1, 5500000, 5500000, 0),
    ("WCA-02", "Working Capital", "Kemasan Takeaway Awal 2.000 pcs", 1, 1500000, 1500000, 0),
    ("WCA-03", "Working Capital", "Kas Cadangan Operasional 2 Bulan", 1, 7000000, 7000000, 0),
]

row_start1 = 5
for idx, item in enumerate(capex_data):
    r = row_start1 + idx
    kode, kat, nama, qty, harga, realisasi, masa = item
    ws1.cell(row=r, column=1, value=kode).alignment = align_center
    ws1.cell(row=r, column=2, value=kat).alignment = align_left
    ws1.cell(row=r, column=3, value=nama).alignment = align_left
    ws1.cell(row=r, column=4, value=qty).alignment = align_center # D
    ws1.cell(row=r, column=5, value=harga).number_format = '#,##0' # E
    # LIVE FORMULA: Total Anggaran = D2*E2
    ws1.cell(row=r, column=6, value=f"=D{r}*E{r}").number_format = '#,##0' # F
    ws1.cell(row=r, column=7, value=realisasi).number_format = '#,##0' # G
    # LIVE FORMULA: Selisih = F2-G2
    ws1.cell(row=r, column=8, value=f"=F{r}-G{r}").number_format = '#,##0' # H
    ws1.cell(row=r, column=9, value=masa).alignment = align_center # I
    # LIVE FORMULA: Penyusutan = IF(I2>0, G2/I2, 0)
    ws1.cell(row=r, column=10, value=f"=IF(I{r}>0, G{r}/I{r}, 0)").number_format = '#,##0' # J

tot_row1 = row_start1 + len(capex_data) # Row 32
ws1.cell(row=tot_row1, column=1, value="TOTAL CAPEX (MODAL AWAL)").font = font_bold
ws1.cell(row=tot_row1, column=1).alignment = align_left
ws1.merge_cells(start_row=tot_row1, start_column=1, end_row=tot_row1, end_column=5)

ws1.cell(row=tot_row1, column=6, value=f"=SUM(F{row_start1}:F{tot_row1-1})").font = font_bold
ws1.cell(row=tot_row1, column=6).number_format = '#,##0'
ws1.cell(row=tot_row1, column=7, value=f"=SUM(G{row_start1}:G{tot_row1-1})").font = font_bold
ws1.cell(row=tot_row1, column=7).number_format = '#,##0'
ws1.cell(row=tot_row1, column=8, value=f"=SUM(H{row_start1}:H{tot_row1-1})").font = font_bold
ws1.cell(row=tot_row1, column=8).number_format = '#,##0'
ws1.cell(row=tot_row1, column=9, value="-").alignment = align_center
ws1.cell(row=tot_row1, column=10, value=f"=SUM(J{row_start1}:J{tot_row1-1})").font = font_bold
ws1.cell(row=tot_row1, column=10).number_format = '#,##0'

for c in range(1, 11):
    cell = ws1.cell(row=tot_row1, column=c)
    cell.fill = fill_total
    cell.border = thick_top_double_bottom

apply_table_styles(ws1, row_start1, tot_row1 - 1, 1, 10)

# ==========================================
# SHEET 2: 02_DB_BAHAN
# Kolom:
# A: Kode Bahan
# B: Nama Bahan Baku Induk
# C: Satuan Ukur
# D: Total Harga Beli Kemasan (Rp)
# E: Qty / Volume Kemasan
# F: Harga per Satuan (Rp) -> =D2/E2
# G: Keterangan / Komposisi Tertimbang
# ==========================================
ws2 = wb.create_sheet(title="02_DB_BAHAN")
ws2.views.sheetView[0].showGridLines = True
ws2["A1"] = "DATABASE HARGA BAHAN BAKU INDUK (MASTER INGREDIENTS)"
ws2["A1"].font = font_title
ws2["A2"] = "Basis Konversi HPP Satuan Resep Kafe Rumahan"
ws2["A2"].font = font_subtitle

headers2 = [
    "Kode Bahan", "Nama Bahan Baku Induk", "Satuan Ukur",
    "Total Harga Beli Kemasan (Rp)", "Qty / Volume Kemasan",
    "Harga per Satuan (Rp)", "Keterangan / Komposisi Tertimbang"
]

ws2.append([]) # row 3
ws2.append(headers2) # row 4
for c_idx in range(1, len(headers2) + 1):
    cell = ws2.cell(row=4, column=c_idx)
    cell.font = font_header
    cell.fill = fill_header
    cell.alignment = align_center

db_bahan_data = [
    ("BHN-01", "Kopi House Blend (Arabika 30% Robusta 70%)", "gram", 140000, 1000, "Roastery Lokal Fresh Roast"),
    ("BHN-02", "Susu UHT / Fresh Milk Plain", "ml", 204000, 12000, "1 Dus = 12 x 1.000ml (@Rp17.000/L)"),
    ("BHN-03", "Krimer Kental Manis / Evaporasi", "gram", 14333, 500, "Rasio pengental body milk base (Rp28,666/g)"),
    ("BHN-04", "Gula Aren Organik Cair Asli", "ml", 100000, 5000, "Konsentrat aren murni 100%"),
    ("BHN-05", "Es Batu Kristal Tube Higienis", "gram", 20000, 10000, "Supplier Es Kristal Harian"),
    ("BHN-06", "Kemasan Tertimbang (Dine-in 70% + Takeaway 30%)", "cup", 360, 1, "70% Gelas Kaca @Rp100 + 30% Cup Plastik @Rp967"),
    ("BHN-07", "Bubuk Minuman / Powder Flavor Non-Coffee", "gram", 80000, 1000, "Matcha, Cokelat, Red Velvet"),
    ("BHN-08", "Simple Syrup / Flavored Fruit Syrup", "ml", 20000, 1000, "Syrup rasa leci, lemon, berry"),
    ("BHN-09", "Bahan Baku Snack Kitchen (Kentang/Cireng/Sosis)", "porsi", 5400, 1, "Bahan frozen + minyak goreng + saus"),
    ("BHN-10", "Cup Plastik Takeaway 16oz + Lid/Sealer", "pcs", 967000, 1000, "Komponen takeaway murni (30% dari BHN-06)"),
]

row_start2 = 5
for idx, b in enumerate(db_bahan_data):
    r = row_start2 + idx
    kode, nama, sat_ukur, harga_kemasan, vol, ket = b
    ws2.cell(row=r, column=1, value=kode).alignment = align_center
    ws2.cell(row=r, column=2, value=nama).alignment = align_left
    ws2.cell(row=r, column=3, value=sat_ukur).alignment = align_center
    ws2.cell(row=r, column=4, value=harga_kemasan).number_format = '#,##0' # D
    ws2.cell(row=r, column=5, value=vol).number_format = '#,##0' # E
    ws2.cell(row=r, column=5).alignment = align_center
    # LIVE FORMULA: Harga per Satuan = D2/E2
    ws2.cell(row=r, column=6, value=f"=D{r}/E{r}").number_format = '#,##0.00' # F
    ws2.cell(row=r, column=6).font = font_bold
    ws2.cell(row=r, column=7, value=ket).alignment = align_left

apply_table_styles(ws2, row_start2, row_start2 + len(db_bahan_data) - 1, 1, 7)

# ==========================================
# SHEET 3: 03_RESEP_HPP
# ==========================================
ws3 = wb.create_sheet(title="03_RESEP_HPP")
ws3.views.sheetView[0].showGridLines = True
ws3["A1"] = "STANDARISASI RESEP, HPP DAN MARGIN KEUNTUNGAN"
ws3["A1"].font = font_title
ws3["A2"] = "Dihitung otomatis via VLOOKUP ke 02_DB_BAHAN"
ws3["A2"].font = font_subtitle

# Sub-table Tier 1
ws3["A4"] = "1. TIER 1: ES KOPI SUSU SIGNATURE (Harga Jual: Rp12.000 | Target: 50 cup/hari)"
ws3["A4"].font = font_bold
headers3 = ["Komponen Resep", "Kode Bahan", "Takaran / Porsi", "Satuan", "Harga Satuan (VLOOKUP)", "Subtotal HPP (Rp)", "Persentase HPP"]
ws3.append([]) # row 5
ws3.append(headers3) # row 6
for c in range(1, len(headers3) + 1):
    cell = ws3.cell(row=6, column=c)
    cell.font = font_header
    cell.fill = fill_subheader
    cell.alignment = align_center

tier1_items = [
    ("Kopi Espresso Shot (Dose)", "BHN-01", 15, "gram"),
    ("Susu UHT / Fresh Milk", "BHN-02", 110, "ml"),
    ("Krimer Kental / Evaporasi", "BHN-03", 15, "gram"),
    ("Gula Aren Cair", "BHN-04", 25, "ml"),
    ("Es Batu Kristal", "BHN-05", 120, "gram"),
    ("Kemasan Rata-rata Tertimbang", "BHN-06", 1, "cup"),
]

row_t1 = 7
for idx, item in enumerate(tier1_items):
    r = row_t1 + idx
    nama, kode, takaran, sat = item
    ws3.cell(row=r, column=1, value=nama).alignment = align_left
    ws3.cell(row=r, column=2, value=kode).alignment = align_center
    ws3.cell(row=r, column=3, value=takaran).alignment = align_center
    ws3.cell(row=r, column=4, value=sat).alignment = align_center
    # VLOOKUP ke 02_DB_BAHAN column A..F (6th column is Harga per Satuan)
    ws3.cell(row=r, column=5, value=f"=VLOOKUP(B{r}, '02_DB_BAHAN'!$A$5:$F$14, 6, FALSE)").number_format = '#,##0.00'
    ws3.cell(row=r, column=6, value=f"=C{r}*E{r}").number_format = '#,##0'
    ws3.cell(row=r, column=7, value=f"=F{r}/$F$13").number_format = '0.00%'

tot_t1 = row_t1 + len(tier1_items) # row 13
ws3.cell(row=tot_t1, column=1, value="TOTAL HPP TIER 1").font = font_bold
ws3.merge_cells(start_row=tot_t1, start_column=1, end_row=tot_t1, end_column=5)
ws3.cell(row=tot_t1, column=6, value=f"=SUM(F{row_t1}:F{tot_t1-1})").font = font_bold
ws3.cell(row=tot_t1, column=6).number_format = '#,##0'
ws3.cell(row=tot_t1, column=7, value=f"=SUM(G{row_t1}:G{tot_t1-1})").font = font_bold
ws3.cell(row=tot_t1, column=7).number_format = '0.00%'
for c in range(1, 8):
    ws3.cell(row=tot_t1, column=c).fill = fill_total
    ws3.cell(row=tot_t1, column=c).border = thick_top_double_bottom
apply_table_styles(ws3, row_t1, tot_t1 - 1, 1, 7)

# Summary table for all products
ws3["A15"] = "2. RINGKASAN REKAPITULASI HPP & LABA KOTOR PER KATEGORI PRODUK"
ws3["A15"].font = font_bold

headers_summary = ["Kategori Produk", "Target Harian", "Harga Jual (Rp)", "HPP / Cup (Rp)", "Laba Kotor / Cup (Rp)", "Gross Margin (%)", "Target Laba Kotor / Hari (Rp)"]
ws3.cell(row=16, column=1).value = ""
ws3.append(headers_summary) # row 17
for c in range(1, len(headers_summary) + 1):
    cell = ws3.cell(row=17, column=c)
    cell.font = font_header
    cell.fill = fill_header
    cell.alignment = align_center

summary_rows = [
    ("Tier 1: Es Kopi Susu Signature", 50, 12000, 5500),
    ("Tier 2: Kopi Rasa & Non-Kopi", 30, 14000, 5700),
    ("Tier 3: Americano, Tubruk & Fruit Tea", 20, 10000, 2500),
    ("Makanan / Snack Pendamping (Kitchen)", 25, 12000, 5400),
]

row_s = 18
for idx, s in enumerate(summary_rows):
    r = row_s + idx
    kat, target, harga, hpp = s
    ws3.cell(row=r, column=1, value=kat).alignment = align_left
    ws3.cell(row=r, column=2, value=target).alignment = align_center
    ws3.cell(row=r, column=3, value=harga).number_format = '#,##0'
    ws3.cell(row=r, column=4, value=hpp).number_format = '#,##0'
    # Laba kotor = C - D
    ws3.cell(row=r, column=5, value=f"=C{r}-D{r}").number_format = '#,##0'
    # Margin = E / C
    ws3.cell(row=r, column=6, value=f"=E{r}/C{r}").number_format = '0.00%'
    # Target laba kotor hari = B * E
    ws3.cell(row=r, column=7, value=f"=B{r}*E{r}").number_format = '#,##0'

tot_s = row_s + len(summary_rows)
ws3.cell(row=tot_s, column=1, value="TOTAL GABUNGAN (TARGET HARIAN)").font = font_bold
ws3.cell(row=tot_s, column=2, value=f"=SUM(B{row_s}:B{tot_s-1})").font = font_bold
ws3.cell(row=tot_s, column=2).alignment = align_center
ws3.cell(row=tot_s, column=3, value="-").alignment = align_center
ws3.cell(row=tot_s, column=4, value="-").alignment = align_center
ws3.cell(row=tot_s, column=5, value="-").alignment = align_center
ws3.cell(row=tot_s, column=6, value=f"=G{tot_s}/(SUMPRODUCT(B{row_s}:B{tot_s-1}, C{row_s}:C{tot_s-1}))").font = font_bold
ws3.cell(row=tot_s, column=6).number_format = '0.00%'
ws3.cell(row=tot_s, column=7, value=f"=SUM(G{row_s}:G{tot_s-1})").font = font_bold
ws3.cell(row=tot_s, column=7).number_format = '#,##0'

for c in range(1, 8):
    ws3.cell(row=tot_s, column=c).fill = fill_total
    ws3.cell(row=tot_s, column=c).border = thick_top_double_bottom

apply_table_styles(ws3, row_s, tot_s - 1, 1, 7)

# ==========================================
# SHEET 4: 04_JURNAL_HARIAN (30 Hari)
# Kolom:
# A: Tgl
# B: Hari
# C: Tier 1 (Qty)
# D: Tier 2 (Qty)
# E: Tier 3 (Qty)
# F: Total Minuman -> =C+D+E
# G: Makanan (Qty)
# H: Omzet Minuman (Rp) -> =C*12000 + D*14000 + E*10000
# I: Omzet Makanan (Rp) -> =G*12000
# J: Total Omzet Kotor (Rp) -> =H+I
# K: Non-Tunai QRIS (Rp)
# L: Penjualan Tunai (Rp) -> =J-K
# M: Pengeluaran Kas Kecil (Rp)
# N: Uang Tunai Seharusnya (Rp) -> =L-M
# O: Uang Tunai Fisik Laci (Rp)
# P: Selisih Kas (Rp) -> =O-N
# Q: Setoran Bersih Bank (Rp) -> =O
# R: HPP Resep Harian (Rp) -> =C*5500 + D*5700 + E*2500 + G*5400
# S: Laba Kotor Harian (Rp) -> =J-R
# ==========================================
ws4 = wb.create_sheet(title="04_JURNAL_HARIAN")
ws4.views.sheetView[0].showGridLines = True
ws4["A1"] = "JURNAL PENJUALAN & ARUS KAS HARIAN (SIMULASI 30 HARI BULAN KE-1)"
ws4["A1"].font = font_title
ws4["A2"] = "Target Agregat: 3.000 Cup Minuman + 750 Porsi Snack | Omzet Rp45.600.000"
ws4["A2"].font = font_subtitle

headers4 = [
    "Tgl", "Hari", "Tier 1 (Qty)", "Tier 2 (Qty)", "Tier 3 (Qty)", "Total Minuman", "Makanan (Qty)",
    "Omzet Minuman (Rp)", "Omzet Makanan (Rp)", "Total Omzet Kotor (Rp)",
    "Non-Tunai QRIS (Rp)", "Penjualan Tunai (Rp)", "Pengeluaran Kas Kecil (Rp)",
    "Uang Tunai Seharusnya (Rp)", "Uang Tunai Fisik Laci (Rp)", "Selisih Kas (Rp)",
    "Setoran Bersih Bank (Rp)", "HPP Resep Harian (Rp)", "Laba Kotor Harian (Rp)"
]

ws4.append([]) # row 3
ws4.append(headers4) # row 4
for c in range(1, len(headers4) + 1):
    cell = ws4.cell(row=4, column=c)
    cell.font = font_header
    cell.fill = fill_header
    cell.alignment = align_center

daily_records = [
    # Day 1-7 (W1)
    [1, "Senin", 43, 26, 17, 21],
    [2, "Selasa", 44, 26, 18, 22],
    [3, "Rabu", 45, 27, 18, 23],
    [4, "Kamis", 46, 28, 18, 23],
    [5, "Jumat", 53, 32, 21, 26],
    [6, "Sabtu", 60, 37, 24, 29],
    [7, "Minggu", 59, 35, 24, 30],

    # Day 8-14 (W2) - Hari-8 adalah hari paling sepi (84 cup), tetap di atas BEP Penuh 63 cup
    [8, "Senin", 42, 25, 17, 21],
    [9, "Selasa", 44, 26, 18, 22],
    [10, "Rabu", 44, 26, 18, 22],
    [11, "Kamis", 46, 28, 18, 23],
    [12, "Jumat", 54, 32, 22, 27],
    [13, "Sabtu", 61, 36, 25, 30],
    [14, "Minggu", 60, 36, 24, 30],

    # Day 15-21 (W3) - Hari-20 adalah hari paling ramai (130 cup)
    [15, "Senin", 43, 26, 17, 22],
    [16, "Selasa", 44, 26, 18, 22],
    [17, "Rabu", 45, 27, 18, 23],
    [18, "Kamis", 46, 28, 18, 23],
    [19, "Jumat", 55, 33, 22, 28],
    [20, "Sabtu", 65, 39, 26, 33],
    [21, "Minggu", 62, 36, 24, 30],

    # Day 22-28 (W4)
    [22, "Senin", 43, 26, 17, 22],
    [23, "Selasa", 44, 27, 17, 22],
    [24, "Rabu", 45, 27, 18, 23],
    [25, "Kamis", 47, 28, 19, 24],
    [26, "Jumat", 54, 33, 21, 27],
    [27, "Sabtu", 60, 37, 24, 30],
    [28, "Minggu", 59, 35, 24, 29],

    # Day 29-30 (W5)
    [29, "Senin", 43, 26, 17, 21],
    [30, "Selasa", 44, 26, 18, 22],
]

# Verifikasi ketat agar tidak ada penyesuaian dadakan di hari terakhir
assert sum(r[2] for r in daily_records) == 1500, "Total Tier 1 harus tepat 1500"
assert sum(r[3] for r in daily_records) == 900, "Total Tier 2 harus tepat 900"
assert sum(r[4] for r in daily_records) == 600, "Total Tier 3 harus tepat 600"
assert sum(r[5] for r in daily_records) == 750, "Total Makanan harus tepat 750"

row_start4 = 5
for idx, row_val in enumerate(daily_records):
    r = row_start4 + idx
    tgl, hari, q1, q2, q3, qfood = row_val

    ws4.cell(row=r, column=1, value=tgl).alignment = align_center
    ws4.cell(row=r, column=2, value=hari).alignment = align_center
    ws4.cell(row=r, column=3, value=q1).alignment = align_center # C
    ws4.cell(row=r, column=4, value=q2).alignment = align_center # D
    ws4.cell(row=r, column=5, value=q3).alignment = align_center # E
    # LIVE FORMULA: Total Minuman = C + D + E
    ws4.cell(row=r, column=6, value=f"=C{r}+D{r}+E{r}").alignment = align_center # F
    ws4.cell(row=r, column=7, value=qfood).alignment = align_center # G
    
    # LIVE FORMULAS:
    # Omzet Minuman = C*12000 + D*14000 + E*10000
    ws4.cell(row=r, column=8, value=f"=C{r}*12000+D{r}*14000+E{r}*10000").number_format = '#,##0' # H
    # Omzet Makanan = G*12000
    ws4.cell(row=r, column=9, value=f"=G{r}*12000").number_format = '#,##0' # I
    # Total Omzet = H + I
    ws4.cell(row=r, column=10, value=f"=H{r}+I{r}").number_format = '#,##0' # J
    
    # QRIS (~65% omzet dibulatkan ke ribuan)
    ws4.cell(row=r, column=11, value=f"=ROUND(J{r}*0.65, -3)").number_format = '#,##0' # K
    # Penjualan Tunai = J - K
    ws4.cell(row=r, column=12, value=f"=J{r}-K{r}").number_format = '#,##0' # L
    
    # Petty cash harian
    petty = 30000 if idx % 3 == 0 else (20000 if idx % 2 == 0 else 0)
    ws4.cell(row=r, column=13, value=petty).number_format = '#,##0' # M
    
    # LIVE FORMULA: Uang Tunai Seharusnya = L - M
    ws4.cell(row=r, column=14, value=f"=L{r}-M{r}").number_format = '#,##0' # N
    # Fisik Aktual Laci = sama persis dengan N sehingga selisih Rp0
    ws4.cell(row=r, column=15, value=f"=N{r}").number_format = '#,##0' # O
    # LIVE FORMULA: Selisih Kas = O - N
    ws4.cell(row=r, column=16, value=f"=O{r}-N{r}").number_format = '#,##0' # P
    # LIVE FORMULA: Setoran Bersih ke Bank = O
    ws4.cell(row=r, column=17, value=f"=O{r}").number_format = '#,##0' # Q
    
    # LIVE FORMULA: HPP Resep Harian = C*5500 + D*5700 + E*2500 + G*5400
    ws4.cell(row=r, column=18, value=f"=C{r}*5500+D{r}*5700+E{r}*2500+G{r}*5400").number_format = '#,##0' # R
    # LIVE FORMULA: Laba Kotor Harian = J - R
    ws4.cell(row=r, column=19, value=f"=J{r}-R{r}").number_format = '#,##0' # S

tot_row4 = row_start4 + 30 # Row 35
ws4.cell(row=tot_row4, column=1, value="TOTAL AKUMULASI 30 HARI").font = font_bold
ws4.merge_cells(start_row=tot_row4, start_column=1, end_row=tot_row4, end_column=2)

for c_idx in range(3, 8):
    col_letter = get_column_letter(c_idx)
    ws4.cell(row=tot_row4, column=c_idx, value=f"=SUM({col_letter}5:{col_letter}34)").font = font_bold
    ws4.cell(row=tot_row4, column=c_idx).alignment = align_center

for c_idx in range(8, 20):
    col_letter = get_column_letter(c_idx)
    ws4.cell(row=tot_row4, column=c_idx, value=f"=SUM({col_letter}5:{col_letter}34)").font = font_bold
    ws4.cell(row=tot_row4, column=c_idx).number_format = '#,##0'

for c in range(1, 20):
    ws4.cell(row=tot_row4, column=c).fill = fill_total
    ws4.cell(row=tot_row4, column=c).border = thick_top_double_bottom

apply_table_styles(ws4, row_start4, tot_row4 - 1, 1, 19)

# ==========================================
# SHEET 5: 05_STOK_OPNAME
# Kolom:
# A: No
# B: Kode Bahan
# C: Nama Bahan Kritis
# D: Satuan
# E: Konsumsi Teoritis POS (C)
# F: Stok Awal (A)
# G: Penerimaan Masuk (B)
# H: Stok Akhir Buku (D = F+G-E)
# I: Stok Fisik Aktual (Fisik)
# J: Selisih Fisik (Variance Vol) -> =I-H
# K: Variance % -> =J/E
# L: Status Audit -> =IF(ABS(J/E)>0.03, "AUDIT BARISTA (>3%)", "AMAN")
# M: Harga Satuan (Rp) -> VLOOKUP ke DB_BAHAN
# N: Nilai Kerugian (Rp) -> =IF(J<0, ABS(J)*M, 0)
# O: Keterangan Audit
# ==========================================
ws5 = wb.create_sheet(title="05_STOK_OPNAME")
ws5.views.sheetView[0].showGridLines = True
ws5["A1"] = "LEMBAR AUDIT STOCK OPNAME & ANTI-FRAUD 5 BAHAN KRITIS"
ws5["A1"].font = font_title
ws5["A2"] = "Audit 3-Harian: Ambang Batas Toleransi Maksimal Susut 3% | Rumus Deteksi Live"
ws5["A2"].font = font_subtitle

headers5 = [
    "No", "Kode Bahan", "Nama Bahan Kritis", "Satuan",
    "Konsumsi Teoritis POS", "Stok Awal", "Penerimaan Masuk", "Stok Akhir Buku",
    "Stok Fisik Aktual", "Selisih Fisik", "Variance %",
    "Status Audit", "Harga Satuan (Rp)", "Nilai Kerugian Selisih (Rp)", "Keterangan Audit"
]

ws5.append([]) # row 3
ws5.append(headers5) # row 4
for c in range(1, len(headers5) + 1):
    cell = ws5.cell(row=4, column=c)
    cell.font = font_header
    cell.fill = fill_header
    cell.alignment = align_center

so_data = [
    (1, "BHN-01", "Kopi House Blend", "gram", 22500, 5000, 20000, 2470, "Wajar, ceceran kalibrasi & cling grinder (-0.13%)"),
    # Susu UHT: Konsumsi = 165.000 ml. Awal = 24.000, Masuk = 160.000 -> Buku = 19.000 ml.
    # Fisik dibuat 11.575 ml -> Selisih = -7.425 ml (-4.50% dari konsumsi 165.000 ml)
    (2, "BHN-02", "Susu UHT / Fresh Milk", "ml", 165000, 24000, 160000, 11575, "INDIKASI KEBOCORAN: Takaran over-pour & free drinks tanpa struk (-4.50%)"),
    (3, "BHN-04", "Gula Aren Cair", "ml", 37500, 10000, 30000, 2200, "Aman, sisa menempel pada dasar jerigen dispenser (-0.80%)"),
    (4, "BHN-07", "Bubuk Minuman Non-Coffee", "gram", 16200, 3000, 15000, 1557, "Aman, residu bubuk di sendok takar & udara (-1.50%)"),
    (5, "BHN-10", "Cup Plastik Takeaway 16oz", "pcs", 900, 1000, 1500, 1595, "Aman, 5 cup rusak tercatat di keranjang reject (-0.56%)"),
]

row_start5 = 5
for item in so_data:
    no, kode, nama, sat, konsumsi, awal, masuk, fisik, ket = item
    r = row_start5 + no - 1
    ws5.cell(row=r, column=1, value=no).alignment = align_center
    ws5.cell(row=r, column=2, value=kode).alignment = align_center
    ws5.cell(row=r, column=3, value=nama).alignment = align_left
    ws5.cell(row=r, column=4, value=sat).alignment = align_center
    ws5.cell(row=r, column=5, value=konsumsi).number_format = '#,##0' # E: Konsumsi
    ws5.cell(row=r, column=6, value=awal).number_format = '#,##0'     # F: Stok Awal
    ws5.cell(row=r, column=7, value=masuk).number_format = '#,##0'    # G: Penerimaan
    
    # LIVE FORMULA: Stok Akhir Buku = F + G - E
    ws5.cell(row=r, column=8, value=f"=F{r}+G{r}-E{r}").number_format = '#,##0' # H
    # Stok Fisik Aktual
    ws5.cell(row=r, column=9, value=fisik).number_format = '#,##0' # I
    # LIVE FORMULA: Selisih Fisik = I - H
    ws5.cell(row=r, column=10, value=f"=I{r}-H{r}").number_format = '#,##0' # J
    # LIVE FORMULA: Variance % = J / E (Selisih / Konsumsi)
    ws5.cell(row=r, column=11, value=f"=J{r}/E{r}").number_format = '0.00%' # K
    
    # STATUS AUDIT LIVE FORMULA:
    # =IF(ABS(J2/E2)>0.03, "AUDIT BARISTA (>3%)", "AMAN")
    ws5.cell(row=r, column=12, value=f'=IF(ABS(J{r}/E{r})>0.03, "AUDIT BARISTA (>3%)", "AMAN")')
    ws5.cell(row=r, column=12).alignment = align_center
    if no == 2:
        ws5.cell(row=r, column=12).font = font_alert
        ws5.cell(row=r, column=12).fill = fill_alert
    else:
        ws5.cell(row=r, column=12).font = font_safe
        ws5.cell(row=r, column=12).fill = fill_safe
        
    # Harga Satuan VLOOKUP ke DB_BAHAN (kolom F / index 6)
    ws5.cell(row=r, column=13, value=f"=VLOOKUP(B{r}, '02_DB_BAHAN'!$A$5:$F$14, 6, FALSE)").number_format = '#,##0.00'
    # Nilai Kerugian = IF(J < 0, ABS(J)*M, 0)
    ws5.cell(row=r, column=14, value=f"=IF(J{r}<0, ABS(J{r})*M{r}, 0)").number_format = '#,##0'
    ws5.cell(row=r, column=14).font = font_bold
    ws5.cell(row=r, column=15, value=ket).alignment = align_left

tot_row5 = row_start5 + len(so_data)
ws5.cell(row=tot_row5, column=1, value="TOTAL ESTIMASI KERUGIAN SUSUT FISIK").font = font_bold
ws5.merge_cells(start_row=tot_row5, start_column=1, end_row=tot_row5, end_column=13)
ws5.cell(row=tot_row5, column=14, value=f"=SUM(N{row_start5}:N{tot_row5-1})").font = font_bold
ws5.cell(row=tot_row5, column=14).number_format = '#,##0'
ws5.cell(row=tot_row5, column=15, value="1 Bahan Wajib Investigasi Shift").alignment = align_left

for c in range(1, 16):
    ws5.cell(row=tot_row5, column=c).fill = fill_total
    ws5.cell(row=tot_row5, column=c).border = thick_top_double_bottom

apply_table_styles(ws5, row_start5, tot_row5 - 1, 1, 15)

# ==========================================
# SHEET 6: 06_LABA_RUGI
# ==========================================
ws6 = wb.create_sheet(title="06_LABA_RUGI")
ws6.views.sheetView[0].showGridLines = True
ws6["A1"] = "DASHBOARD LAPORAN LABA RUGI BULAN KE-1 (30 HARI)"
ws6["A1"].font = font_title
ws6["A2"] = "Terintegrasi Penuh dengan 04_JURNAL_HARIAN dan 01_CAPEX"
ws6["A2"].font = font_subtitle

headers6 = ["Komponen Keuangan", "Nilai Realisasi (Rp)", "Persentase Omzet (%)", "Keterangan & Dasar Perhitungan"]
ws6.append([]) # row 3
ws6.append(headers6) # row 4
for c in range(1, len(headers6) + 1):
    cell = ws6.cell(row=4, column=c)
    cell.font = font_header
    cell.fill = fill_header
    cell.alignment = align_center

pnl_structure = [
    # Row 5
    ("A. PENDAPATAN OPERASIONAL (REVENUE)", None, None, "", True, fill_subheader),
    # Row 6
    ("   1. Penjualan Minuman (3.000 Cup)", "='04_JURNAL_HARIAN'!H35", "=B6/$B$8", "3.000 cup (Tier 1: 1500, Tier 2: 900, Tier 3: 600)", False, None),
    # Row 7
    ("   2. Penjualan Makanan / Snack (750 Porsi)", "='04_JURNAL_HARIAN'!I35", "=B7/$B$8", "750 porsi @Rp12.000 (Konversi 25%)", False, None),
    # Row 8
    ("TOTAL OMZET KOTOR BULANAN", "='04_JURNAL_HARIAN'!J35", "=B8/$B$8", "Target harian Rp1.520.000 x 30 hari", True, fill_total),
    
    # Row 9
    ("B. HARGA POKOK PENJUALAN (HPP)", None, None, "", True, fill_subheader),
    # Row 10
    ("   1. HPP Bahan Baku Resep", "='04_JURNAL_HARIAN'!R35", "=B10/$B$8", "HPP Standar resep (T1=5.5k, T2=5.7k, T3=2.5k, F=5.4k)", False, None),
    # Row 11
    ("   2. Kalibrasi Mesin & Waste Terkendali", 470000, "=B11/$B$8", "Anggaran kalibrasi espresso pagi & susut wajar", False, None),
    # Row 12
    ("TOTAL HPP (COGS)", "=B10+B11", "=B12/$B$8", "Total beban pokok produk terjual (42,54%)", True, fill_total),
    
    # Row 13
    ("LABA KOTOR (GROSS PROFIT)", "=B8-B12", "=B13/$B$8", "Margin kotor bisnis kafe rumahan (57,46%)", True, fill_safe),

    # Row 14
    ("C. BIAYA OPERASIONAL TUNAI (OPEX)", None, None, "", True, fill_subheader),
    # Row 15
    ("   OPX-01: Gaji SDM (2 Full-Time + 2 Part-Time)", 6000000, "=B15/$B$8", "2 FT @Rp2.000.000 + 2 PT @Rp1.000.000", False, None),
    # Row 16
    ("   OPX-02: Listrik PLN (35-40 kWh/hari)", 1800000, "=B16/$B$8", "Daya 3.500-4.400 VA mesin kopi & chiller", False, None),
    # Row 17
    ("   OPX-03: Internet WiFi Dedicated", 500000, "=B17/$B$8", "Koneksi POS kasir & pengunjung kafe", False, None),
    # Row 18
    ("   OPX-04: Air Bersih, Gas LPG & Sanitasi", 700000, "=B18/$B$8", "Galon bar, LPG deep fryer/kompor, sabun", False, None),
    # Row 19
    ("   OPX-05: Maintenance Mesin (Cafiza, Gasket) & POS", 400000, "=B19/$B$8", "Chemical backflush, gasket grouphead, kertas kasir", False, None),
    # Row 20
    ("   OPX-06: Marketing & Aktivasi Komunitas", 600000, "=B20/$B$8", "Promosi media sosial & event komunitas lokal", False, None),
    # Row 21
    ("   OPX-07: Iuran Sampah, Keamanan & RT/RW", 200000, "=B21/$B$8", "Kebersihan lingkungan warga rumahan", False, None),
    # Row 22
    ("TOTAL BIAYA OPERASIONAL TUNAI (OPEX)", "=SUM(B15:B21)", "=B22/$B$8", "Total biaya kas bulanan keluar (22,37%)", True, fill_total),

    # Row 23
    ("ARUS KAS OPERASIONAL BERSIH (EBITDA)", "=B13-B22", "=B23/$B$8", "Laba operasional sebelum cadangan (35,09%)", True, fill_safe),

    # Row 24
    ("D. ALOKASI SINKING FUND WAJIB (REKENING 2)", None, None, "", True, fill_subheader),
    # Row 25
    ("   SNK-01: Tabungan Sewa Rumah Tahun ke-2", 2100000, "=B25/$B$8", "Dipindah tgl 1 ke Rek 2 (Target Rp25jt/thn)", False, None),
    # Row 26
    ("   SNK-02: Cadangan Penyusutan Alat Bar & Dapur", 900000, "=B26/$B$8", "Cadangan tunai peremajaan aset kritis Bar & Dapur", False, None),
    # Row 27
    ("TOTAL SINKING FUND WAJIB", "=SUM(B25:B26)", "=B27/$B$8", "Tabungan wajib kelangsungan bisnis (6,58%)", True, fill_total),

    # Row 28
    ("LABA BERSIH MURNI (NET PROFIT)", "=B23-B27", "=B28/$B$8", "Hak dividen pemilik kafe ke Rekening 3 (28,51%)", True, fill_safe),

    # Row 29
    ("E. TRACKER PENGEMBALIAN MODAL (CAPEX RECOVERY)", None, None, "", True, fill_subheader),
    # Row 30: Pointing to '01_CAPEX'!F32 (Total Anggaran CAPEX = Rp100.000.000)
    ("   Total Investasi Awal (CAPEX)", "='01_CAPEX'!F32", "-", "Modal awal 100% dari Sheet 01_CAPEX (Rp100.000.000)", True, None),
    # Row 31: Akumulasi Arus Kas Kembali Bulan ke-1 (EBITDA)
    ("   Akumulasi Arus Kas Kembali Bulan ke-1 (EBITDA)", "=B23", "-", "Arus kas bersih riil yang dihasilkan (Rp16.000.000)", True, None),
    # Row 32: Sisa Modal Belum Kembali = B30 - B31 = Rp84.000.000
    ("   Sisa Modal Belum Kembali", "=B30-B31", "-", "Sisa modal per akhir bulan ke-1 (Rp84.000.000)", True, fill_alert),
    # Row 33: Estimasi Payback Period (Bulan) = B30 / B31 = 6.25 Bulan
    ("   Estimasi Payback Period (Bulan)", "=B30/B31", "-", "Perkiraan balik modal penuh: 6,25 Bulan", True, fill_total),
]

row_start6 = 5
for idx, item in enumerate(pnl_structure):
    r = row_start6 + idx
    judul, formula_val, pct, ket, is_bold, fill_color = item
    
    c1 = ws6.cell(row=r, column=1, value=judul)
    c2 = ws6.cell(row=r, column=2, value=formula_val)
    c3 = ws6.cell(row=r, column=3, value=pct)
    c4 = ws6.cell(row=r, column=4, value=ket)
    
    if is_bold:
        c1.font = font_bold
        c2.font = font_bold
        c3.font = font_bold
        c4.font = font_bold
    else:
        c1.font = font_normal
        c2.font = font_normal
        c3.font = font_normal
        c4.font = font_normal
        
    if formula_val is not None:
        c2.number_format = '0.00' if r == 33 else '#,##0'
        c2.alignment = align_right
    if pct and pct != "-":
        c3.number_format = '0.00%'
        c3.alignment = align_right
    elif pct == "-":
        c3.alignment = align_center

    c4.alignment = align_left
    
    if fill_color:
        for c in range(1, 5):
            ws6.cell(row=r, column=c).fill = fill_color
            if is_bold and ("TOTAL" in judul or "LABA" in judul or "ARUS" in judul):
                ws6.cell(row=r, column=c).border = thick_top_double_bottom
            else:
                ws6.cell(row=r, column=c).border = box_border
    else:
        for c in range(1, 5):
            ws6.cell(row=r, column=c).border = box_border

# Auto-adjust column width for all sheets
for ws in wb.worksheets:
    for col in ws.columns:
        max_len = 0
        col_letter = get_column_letter(col[0].column)
        for cell in col:
            val_str = str(cell.value or '')
            if '\n' in val_str:
                val_str = val_str.split('\n')[0]
            if len(val_str) > max_len:
                max_len = len(val_str)
        ws.column_dimensions[col_letter].width = max(max_len + 3, 12)

wb.save("Sistem_Operasional_Kafe_Rumahan.xlsx")

# Export snapshot JSON terkalibrasi langsung dari data Excel untuk backend Kantor AI
import json, os

os.makedirs("data", exist_ok=True)
bahan_prices = {b[0]: b[3] / b[4] for b in db_bahan_data}
days_snapshot = []
for row_val in daily_records:
    tgl, hari, q1, q2, q3, qfood = row_val
    cups = q1 + q2 + q3
    omzet_m = q1 * 12000 + q2 * 14000 + q3 * 10000
    omzet_f = qfood * 12000
    omzet = omzet_m + omzet_f
    qris = int(round(omzet * 0.65, -3))
    tunai = omzet - qris
    hpp = q1 * 5500 + q2 * 5700 + q3 * 2500 + qfood * 5400
    days_snapshot.append({
        "day": tgl, "weekday": hari,
        "tier1": q1, "tier2": q2, "tier3": q3, "cups": cups, "snack": qfood,
        "omzet": omzet, "qris": qris, "tunai": tunai,
        "hppResep": hpp, "grossProfit": omzet - hpp,
    })

stock_snapshot = []
for no, kode, nama, sat, konsumsi, awal, masuk, fisik, ket in so_data:
    buku = awal + masuk - konsumsi
    selisih = fisik - buku
    var_pct = round((selisih / konsumsi) * 100, 2)
    harga = bahan_prices[kode]
    kerugian = round(abs(selisih) * harga) if selisih < 0 else 0
    stock_snapshot.append({
        "code": kode, "name": nama, "unit": sat,
        "theoreticalUsage": konsumsi, "opening": awal, "inbound": masuk,
        "bookStock": buku, "actualStock": fisik, "varianceQty": selisih,
        "variancePct": var_pct, "unitPrice": harga, "lossRp": kerugian,
        "status": "AUDIT BARISTA (>3%)" if abs(selisih / konsumsi) > 0.03 else "AMAN",
        "note": ket,
    })

snapshot = {
    "source": "Sistem_Operasional_Kafe_Rumahan.xlsx",
    "unit": {"name": "Kafe Konsep Rumahan", "seats": 48, "tables": 12, "hours": "09.00 - 23.00 WIB", "shifts": 2},
    "locked": {
        "capex": sum(x[3] * x[4] for x in capex_data),
        "opexCash": 10200000,
        "sinkingFund": 3000000,
        "wasteAllowance": 470000,
        "bepTunaiCups": 47,
        "bepPenuhCups": 63,
    },
    "daily": days_snapshot,
    "stockOpname": stock_snapshot,
}
with open("data/cafe_snapshot.json", "w", encoding="utf-8") as f:
    json.dump(snapshot, f, ensure_ascii=False, indent=2)

print("SUCCESS: Sistem_Operasional_Kafe_Rumahan.xlsx dan data/cafe_snapshot.json berhasil di-generate presisi 100%!")
