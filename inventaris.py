# PROGRAM PENGELOLA INVENTARIS KOPERASI
# TUGAS PRAKTIKUM STI103 - BAGIAN C

# Data inventaris awal: kunci berupa kode barang, nilai berupa dict atribut barang
inventaris = {
    "BRG001": {
        "nama": "Keripik Singkong",
        "harga": 8000,
        "stok": 25,
        "kategori": "Keripik",
    },
    "BRG002": {
        "nama": "Biskuit Cokelat",
        "harga": 12000,
        "stok": 15,
        "kategori": "Biskuit",
    },
    "BRG003": {
        "nama": "Air Mineral 600ml",
        "harga": 3500,
        "stok": 40,
        "kategori": "Air Mineral",
    },
    "BRG004": {
        "nama": "Buku Tulis 58 Lembar",
        "harga": 5000,
        "stok": 30,
        "kategori": "Buku Tulis",
    },
    "BRG005": {
        "nama": "Kopi Instan Sachet",
        "harga": 2000,
        "stok": 50,
        "kategori": "Teh & Kopi",
    },
    "BRG006": {
        "nama": "Snack Jagung",
        "harga": 6000,
        "stok": 10,
        "kategori": "Makanan Ringan",
    },
}


def tambah_barang(data, kode, nama, harga, stok, kategori):
    """Menambahkan barang baru ke dictionary inventaris jika kode belum ada."""
    if kode in data or harga < 0 or stok < 0:
        return False
    data[kode] = {
        "nama": nama,
        "harga": harga,
        "stok": stok,
        "kategori": kategori,
    }
    return True


def cari_barang(data, kode):
    """Mencari barang berdasarkan kode; mengembalikan dictionary barang atau None."""
    if kode in data:
        return data[kode]
    return None


def hapus_barang(data, kode):
    """Menghapus barang berdasarkan kode; mengembalikan True jika berhasil."""
    if kode in data:
        del data[kode]
        return True
    return False


def daftar_kategori(data):
    """Mengembalikan himpunan (set) kategori unik yang dipakai di inventaris."""
    kategori_unik = set()
    for barang in data.values():
        kategori_unik.add(barang["kategori"])
    return kategori_unik


def total_nilai_persediaan(data):
    """Menghitung total nilai persediaan (harga * stok) seluruh barang."""
    total = 0
    for barang in data.values():
        total += barang["harga"] * barang["stok"]
    return total
