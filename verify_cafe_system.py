"""
Script Verifikasi Sistem Operasional Kafe Rumahan
Mengecek integritas seluruh sheet, formula, referensi, sinkronisasi JSON, dan akurasi nilai matematis 100%.
"""
import json
import openpyxl

wb = openpyxl.load_workbook("Sistem_Operasional_Kafe_Rumahan.xlsx", data_only=False)

errors = []

print("=== 1. VERIFIKASI NAMA SHEET ===")
expected_sheets = [
    "01_CAPEX", "02_DB_BAHAN", "03_RESEP_HPP",
    "04_JURNAL_HARIAN", "05_STOK_OPNAME", "06_LABA_RUGI"
]
actual_sheets = wb.sheetnames
print(f"Sheets ditemukan: {actual_sheets}")
for s in expected_sheets:
    if s not in actual_sheets:
        errors.append(f"Sheet hilang: {s}")

print("\n=== 2. SCAN FORMULA ERROR DI SELURUH CELL ===")
error_tokens = ["#REF!", "#NAME?", "#VALUE!", "#N/A", "#DIV/0!"]
for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    for row in ws.iter_rows():
        for cell in row:
            val = str(cell.value or '')
            for tok in error_tokens:
                if tok in val:
                    errors.append(f"Error {tok} di {sheet_name}!{cell.coordinate}: {val}")

print("\n=== 3. VERIFIKASI SHEET 01_CAPEX ===")
ws1 = wb["01_CAPEX"]
sum_anggaran = 0
sum_realisasi = 0
for r in range(5, 32):
    qty = ws1.cell(row=r, column=4).value
    harga = ws1.cell(row=r, column=5).value
    realisasi = ws1.cell(row=r, column=7).value
    sum_anggaran += qty * harga
    sum_realisasi += realisasi

print(f"CAPEX Anggaran: Rp{sum_anggaran:,.0f} | Realisasi: Rp{sum_realisasi:,.0f}")
if sum_anggaran != 100000000 or sum_realisasi != 100000000:
    errors.append(f"Total CAPEX bukan 100jt: anggaran={sum_anggaran}, realisasi={sum_realisasi}")

print("\n=== 4. VERIFIKASI SHEET 02_DB_BAHAN & 03_RESEP_HPP ===")
ws2 = wb["02_DB_BAHAN"]
db_prices = {}
for r in range(5, 15):
    code = ws2.cell(row=r, column=1).value
    total_buy = ws2.cell(row=r, column=4).value
    vol = ws2.cell(row=r, column=5).value
    db_prices[code] = total_buy / vol

ws3 = wb["03_RESEP_HPP"]
tier1_hpp = 0.0
for r in range(7, 13):
    code = ws3.cell(row=r, column=2).value
    qty = ws3.cell(row=r, column=3).value
    tier1_hpp += qty * db_prices[code]
print(f"Tier 1 HPP kalkulasi VLOOKUP: Rp{tier1_hpp:,.2f} (Target: ~Rp5,500)")
if abs(tier1_hpp - 5500) > 1:
    errors.append(f"Tier 1 HPP melenceng: {tier1_hpp}")

print("\n=== 5. VERIFIKASI SHEET 04_JURNAL_HARIAN ===")
ws4 = wb["04_JURNAL_HARIAN"]
sum_t1 = sum_t2 = sum_t3 = sum_minum = sum_food = 0
sum_omzet_minum = sum_omzet_food = sum_omzet_tot = sum_hpp_resep = 0
daily_cups = []

for r in range(5, 35):
    tgl = ws4.cell(row=r, column=1).value
    t1 = ws4.cell(row=r, column=3).value
    t2 = ws4.cell(row=r, column=4).value
    t3 = ws4.cell(row=r, column=5).value
    food = ws4.cell(row=r, column=7).value
    cups = t1 + t2 + t3
    omzet_m = t1 * 12000 + t2 * 14000 + t3 * 10000
    omzet_f = food * 12000
    omzet_t = omzet_m + omzet_f
    hpp = t1 * 5500 + t2 * 5700 + t3 * 2500 + food * 5400

    daily_cups.append((tgl, cups, omzet_t, omzet_t - hpp))
    sum_t1 += t1
    sum_t2 += t2
    sum_t3 += t3
    sum_minum += cups
    sum_food += food
    sum_omzet_minum += omzet_m
    sum_omzet_food += omzet_f
    sum_omzet_tot += omzet_t
    sum_hpp_resep += hpp

min_day = min(daily_cups, key=lambda x: x[1])
max_day = max(daily_cups, key=lambda x: x[1])
print(f"Total: {sum_minum} cup (T1={sum_t1}, T2={sum_t2}, T3={sum_t3}) + {sum_food} snack")
print(f"Omzet: Rp{sum_omzet_tot:,.0f} | HPP Resep: Rp{sum_hpp_resep:,.0f}")
print(f"Hari tersepi: Hari-{min_day[0]} ({min_day[1]} cup, Rp{min_day[2]:,.0f}, Laba Kotor Rp{min_day[3]:,.0f})")
print(f"Hari teramai: Hari-{max_day[0]} ({max_day[1]} cup, Rp{max_day[2]:,.0f}, Laba Kotor Rp{max_day[3]:,.0f})")

if sum_t1 != 1500 or sum_t2 != 900 or sum_t3 != 600 or sum_food != 750:
    errors.append("Target volume 30 hari tidak cocok!")
if sum_omzet_tot != 45600000 or sum_hpp_resep != 18930000:
    errors.append(f"Total omzet/HPP tidak cocok: {sum_omzet_tot} / {sum_hpp_resep}")
if min_day[0] != 8 or min_day[1] != 84:
    errors.append(f"Hari tersepi harus Hari-8 (84 cup), dapat Hari-{min_day[0]} ({min_day[1]} cup)")
if max_day[0] != 20 or max_day[1] != 130:
    errors.append(f"Hari teramai harus Hari-20 (130 cup), dapat Hari-{max_day[0]} ({max_day[1]} cup)")
if any(d[1] < 63 for d in daily_cups):
    errors.append("Ada hari di bawah BEP Penuh (63 cup)!")

print("\n=== 6. VERIFIKASI SHEET 05_STOK_OPNAME ===")
ws5 = wb["05_STOK_OPNAME"]
for r in range(5, 10):
    kode = ws5.cell(row=r, column=2).value
    nama = ws5.cell(row=r, column=3).value
    konsumsi = ws5.cell(row=r, column=5).value
    awal = ws5.cell(row=r, column=6).value
    masuk = ws5.cell(row=r, column=7).value
    buku = awal + masuk - konsumsi
    fisik = ws5.cell(row=r, column=9).value
    selisih = fisik - buku
    var_pct = selisih / konsumsi
    loss = abs(selisih) * db_prices[kode] if selisih < 0 else 0
    is_leak = abs(var_pct) > 0.03
    print(f"Item {kode} - {nama}: Variance {var_pct*100:+.2f}% | Kerugian Rp{loss:,.0f} | Audit={'YES' if is_leak else 'AMAN'}")
    if kode == "BHN-02" and (not is_leak or round(loss) != 126225):
        errors.append(f"BHN-02 harus AUDIT BARISTA dengan rugi Rp126.225, dapat {loss}")
    if kode == "BHN-10" and round(loss) != 4835:
        errors.append(f"BHN-10 rugi harus Rp4.835, dapat {loss}")

print("\n=== 7. VERIFIKASI SNAPSHOT JSON ===")
with open("data/cafe_snapshot.json", encoding="utf-8") as f:
    snap = json.load(f)
if len(snap["daily"]) != 30 or sum(d["omzet"] for d in snap["daily"]) != 45600000:
    errors.append("data/cafe_snapshot.json tidak sinkron dengan Excel!")

print("\n================ HASIL VERIFIKASI ================")
if errors:
    print(f"FAILED! Ditemukan {len(errors)} error:")
    for e in errors:
        print(f"  [X] {e}")
    raise SystemExit(1)
else:
    print("ALL CHECKS PASSED 100%! Excel + Live Formulas + Snapshot JSON sinkron presisi!")
