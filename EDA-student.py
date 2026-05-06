# ============================================================
# PROJECT: Analisis Data Eksplorasi (EDA)
# Dataset : Students Performance
# Kriteria: head() | info() | describe()
# ============================================================

import pandas as pd
import numpy as np

# ------------------------------------------------------------
# 1. MEMBUAT DATASET
# ------------------------------------------------------------
np.random.seed(42)
n = 200

nama_list = [
    "Andi", "Budi", "Citra", "Dian", "Eko", "Fajar", "Gita", "Hana",
    "Ilham", "Joko", "Kiki", "Lina", "Miko", "Nina", "Omar", "Putri",
    "Rafi", "Sari", "Toni", "Umar", "Vina", "Wati", "Xander", "Yuni", "Zaki"
]

data = {
    "nama"       : np.random.choice(nama_list, n),
    "gender"     : np.random.choice(["L", "P"], n),
    "jurusan"    : np.random.choice(["IPA", "IPS", "Bahasa"], n),
    "nilai_akhir": np.random.randint(45, 101, n),
    "jam_belajar": np.round(np.random.uniform(1.2, 8.0, n), 1),
    "kehadiran_%" : np.random.randint(60, 101, n),
}

df = pd.DataFrame(data)

# Simpan ke CSV (opsional)
df.to_csv("students_performance.csv", index=False)
print("Dataset berhasil dibuat dan disimpan ke 'students_performance.csv'\n")

# ============================================================
# KRITERIA 1A — head()
# Menampilkan 5 baris pertama dataset
# ============================================================
print("=" * 55)
print("  KRITERIA 1A: df.head()")
print("=" * 55)
print(df.head())
print()

# ============================================================
# KRITERIA 1B — info()
# Menampilkan informasi tipe data dan nilai non-null
# ============================================================
print("=" * 55)
print("  KRITERIA 1B: df.info()")
print("=" * 55)
df.info()
print()

# ============================================================
# KRITERIA 1C — describe()
# Menampilkan statistik deskriptif ringkasan data
# ============================================================
print("=" * 55)
print("  KRITERIA 1C: df.describe()")
print("=" * 55)
print(df.describe())
print()

# ============================================================
# BONUS: Insight tambahan dari describe()
# ============================================================
print("=" * 55)
print("  INSIGHT DARI DATA")
print("=" * 55)
rata_nilai   = df["nilai_akhir"].mean()
nilai_max    = df["nilai_akhir"].max()
nilai_min    = df["nilai_akhir"].min()
rata_hadir   = df["kehadiran_%"].mean()
rata_belajar = df["jam_belajar"].mean()

print(f"  Rata-rata nilai akhir : {rata_nilai:.2f}")
print(f"  Nilai tertinggi       : {nilai_max}")
print(f"  Nilai terendah        : {nilai_min}")
print(f"  Rata-rata kehadiran   : {rata_hadir:.2f}%")
print(f"  Rata-rata jam belajar : {rata_belajar:.2f} jam/hari")
print()

jurusan_count = df["jurusan"].value_counts()
print("  Jumlah siswa per jurusan:")
for jurusan, count in jurusan_count.items():
    print(f"    - {jurusan}: {count} siswa")
print()
print("EDA selesai!")