# PROGRAM PENGUJIAN FUNGSI BAGIAN B DAN BAGIAN C
# TUGAS PRAKTIKUM STI103

from pengolah_nilai import (
    hitung_akhir,
    tentukan_huruf,
    rata_kelas,
    tertinggi,
)
from inventaris import (
    tambah_barang,
    cari_barang,
    hapus_barang,
    daftar_kategori,
    total_nilai_persediaan,
    pohon_kategori,
    cari_simpul,
    hitung_nilai_kategori,
)


def cek(nama_uji, hasil, harapan):
    """Menampilkan hasil dan harapan berdampingan serta menandai kegagalan."""
    print(f"{nama_uji}: {hasil} | harapan: {harapan}")
    if hasil != harapan:
        print("  GAGAL")


print("==============================================")
print("      PENGUJIAN BAGIAN B (pengolah_nilai.py)")
print("==============================================")

# 1. Pengujian hitung_akhir (termasuk kasus pembulatan 53, 99, 36 dan batas 0 / 100)
cek("hitung_akhir([53, 99, 36])", hitung_akhir([53, 99, 36]), 60.0)
cek("hitung_akhir([100, 100, 100])", hitung_akhir([100, 100, 100]), 100.0)
cek("hitung_akhir([0, 0, 0])", hitung_akhir([0, 0, 0]), 0.0)

# 2. Pengujian tentukan_huruf (nilai batas 80, 79.99, 70, 60, 50, 49.99)
cek("tentukan_huruf(80)", tentukan_huruf(80), "A")
cek("tentukan_huruf(79.99)", tentukan_huruf(79.99), "B")
cek("tentukan_huruf(70)", tentukan_huruf(70), "B")
cek("tentukan_huruf(60)", tentukan_huruf(60), "C")
cek("tentukan_huruf(50)", tentukan_huruf(50), "D")
cek("tentukan_huruf(49.99)", tentukan_huruf(49.99), "E")

# 3. Pengujian rata_kelas (data normal dan nilai batas data kosong)
data_uji_b = [
    ["Andi", 80, 80, 80],
    ["Budi", 60, 60, 60],
]
cek("rata_kelas(data_uji_b)", rata_kelas(data_uji_b), 70.0)
cek("rata_kelas([])", rata_kelas([]), 0.0)

# 4. Pengujian tertinggi (nilai berbeda, nilai sama tinggi/seri, dan data kosong)
cek(
    "tertinggi(nilai berbeda)",
    tertinggi([["Andi", 70, 70, 70], ["Budi", 90, 90, 90]]),
    ("Budi", 90.0),
)
cek(
    "tertinggi(nilai seri ambil pertama)",
    tertinggi([["Andi", 85, 85, 85], ["Budi", 85, 85, 85]]),
    ("Andi", 85.0),
)
cek("tertinggi([])", tertinggi([]), ("", 0.0))


print("\n==============================================")
print("      PENGUJIAN BAGIAN C (inventaris.py)")
print("==============================================")

data_uji_c = {
    "T001": {"nama": "Keripik Tempe", "harga": 10000, "stok": 3, "kategori": "Keripik"},
    "T002": {"nama": "Biskuit Susu", "harga": 5000, "stok": 4, "kategori": "Biskuit"},
    "T003": {"nama": "Keripik Balado", "harga": 8000, "stok": 2, "kategori": "Keripik"},
}

# 5. Pengujian tambah_barang (berhasil dan gagal/batas duplikat serta stok negatif)
cek(
    "tambah_barang(kode baru valid)",
    tambah_barang(data_uji_c, "T004", "Air Mineral", 3000, 10, "Air Mineral"),
    True,
)
cek(
    "tambah_barang(kode duplikat)",
    tambah_barang(data_uji_c, "T001", "Duplikat", 1000, 1, "Keripik"),
    False,
)
cek(
    "tambah_barang(stok negatif)",
    tambah_barang(data_uji_c, "T005", "Stok Min", 1000, -1, "Keripik"),
    False,
)

# 6. Pengujian cari_barang (ditemukan dan tidak ditemukan)
hasil_cari = cari_barang(data_uji_c, "T001")
cek(
    "cari_barang('T001')['nama']",
    hasil_cari["nama"] if hasil_cari else None,
    "Keripik Tempe",
)
cek("cari_barang('TIDAK_ADA')", cari_barang(data_uji_c, "TIDAK_ADA"), None)

# 7. Pengujian hapus_barang (berhasil dan tidak ditemukan)
cek("hapus_barang('T004')", hapus_barang(data_uji_c, "T004"), True)
cek("hapus_barang('T004' lagi)", hapus_barang(data_uji_c, "T004"), False)

# 8. Pengujian daftar_kategori (memakai set tanpa duplikasi dan batas kosong)
cek(
    "daftar_kategori(data_uji_c)",
    daftar_kategori(data_uji_c),
    {"Keripik", "Biskuit"},
)
cek("daftar_kategori({})", daftar_kategori({}), set())

# 9. Pengujian total_nilai_persediaan (data normal dan batas kosong)
# T001: 10000*3 = 30000; T002: 5000*4 = 20000; T003: 8000*2 = 16000 -> total 66000
cek("total_nilai_persediaan(data_uji_c)", total_nilai_persediaan(data_uji_c), 66000)
cek("total_nilai_persediaan({})", total_nilai_persediaan({}), 0)

# 10. Pengujian cari_simpul (simpul ditemukan dan tidak ditemukan)
simpul_mr = cari_simpul(pohon_kategori, "Makanan Ringan")
cek(
    "cari_simpul('Makanan Ringan')['nama']",
    simpul_mr["nama"] if simpul_mr else None,
    "Makanan Ringan",
)
cek("cari_simpul('Elektronik')", cari_simpul(pohon_kategori, "Elektronik"), None)

# 11. Pengujian hitung_nilai_kategori (daun, induk berjenjang, dan kategori kosong)
simpul_keripik = cari_simpul(pohon_kategori, "Keripik")
simpul_makanan = cari_simpul(pohon_kategori, "Makanan")
simpul_beras = cari_simpul(pohon_kategori, "Beras")
cek(
    "hitung_nilai_kategori(Keripik)",
    hitung_nilai_kategori(simpul_keripik, data_uji_c),
    46000,
)
cek(
    "hitung_nilai_kategori(Makanan)",
    hitung_nilai_kategori(simpul_makanan, data_uji_c),
    66000,
)
cek(
    "hitung_nilai_kategori(Beras - kosong)",
    hitung_nilai_kategori(simpul_beras, data_uji_c),
    0,
)
