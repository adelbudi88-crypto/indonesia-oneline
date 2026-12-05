import os

# Indonesia in One Line (make.fun, program/v1).
# Dossier: ~/workspace/makefun/dossier-indonesia-oneline-2026-12-05.md §7.
# Resep B (UTAMA, 131 karakter / 133 byte): satu momen fajar di Yogyakarta —
# azan 5 a.m. (dengar) + asap kretek (cium) + street stalls (pijak),
# ditutup SATU belokan di kata terakhir: "wake up inside it".
# Sensus field 1.357 teks (6 Des 00:58 WIB): kombinasi penuh 0x; re-sensus
# cepat 6 Des ~01:20 WIB (1.391 submission): kretek tetap 2x,
# "wake up inside it" 0x, prayer+kretek 0x, teks B eksak 0x.
# Resep A GUGUR (warung 179x + tetangga nyaris-identik); resep C cadangan.
# Pelajaran yang diterapkan: #68.1 (SATU twist di kata terakhir),
# #82.1 (kriteria 1 eksplisit di kata pertama: "In Indonesia"),
# #83.1/#83.3, #84.1 (angle menang, bukan format),
# #79.2 (WTA = harus berani menang), #78.1 (struktur ditargetkan
# ke kriteria judge berurutan).

LINE = "In Indonesia, the 5 a.m. call to prayer drifts over Yogyakarta as kretek smoke curls through the street stalls — wake up inside it."

# Gate: 1-280 karakter, SATU baris (tanpa newline di dalam teks).
assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
assert "\n" not in LINE, "entry must be a single line"
# Pembeda B wajib ada: kretek + "5 a.m." + "wake up inside it".
# Menghapus salah satunya = membunuh diferensiator (dossier §7).
for marker in ("kretek", "5 a.m.", "wake up inside it", "Yogyakarta"):
    assert marker in LINE, f"differentiator missing: {marker}"
# Kriteria 1 eksplisit di kata pertama.
assert LINE.startswith("In Indonesia"), "must open with 'In Indonesia'"
# Yang JANGAN dipakai (klaster jenuh sensus): Bromo/sunrise/rendang/
# Bali/paradise/17.000 islands.
for banned in ("Bromo", "sunrise", "rendang", "Bali", "paradise", "17,000"):
    assert banned not in LINE, f"saturated cluster word found: {banned}"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
