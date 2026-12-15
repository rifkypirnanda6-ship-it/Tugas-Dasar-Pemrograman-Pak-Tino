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


# Pohon kategori berjenjang mengikuti pola Modul 9 §C.6 ('nama' dan 'bagian')
pohon_kategori = {
    "nama": "Koperasi",
    "bagian": [
        {
            "nama": "Makanan",
            "bagian": [
                {
                    "nama": "Makanan Ringan",
                    "bagian": [
                        {"nama": "Keripik", "bagian": []},
                        {"nama": "Biskuit", "bagian": []},
                    ],
                },
                {
                    "nama": "Makanan Pokok",
                    "bagian": [
                        {"nama": "Beras", "bagian": []},
                        {"nama": "Mie Instan", "bagian": []},
                    ],
                },
            ],
        },
        {
            "nama": "Minuman",
            "bagian": [
                {"nama": "Air Mineral", "bagian": []},
                {"nama": "Teh & Kopi", "bagian": []},
            ],
        },
        {
            "nama": "Alat Tulis",
            "bagian": [
                {"nama": "Pulpen & Pensil", "bagian": []},
                {"nama": "Buku Tulis", "bagian": []},
            ],
        },
    ],
}


def cari_simpul(simpul, nama_kategori):
    """Mencari simpul pohon kategori secara rekursif berdasarkan nama."""
    if simpul["nama"].lower() == nama_kategori.lower():
        return simpul
    if len(simpul["bagian"]) == 0:
        return None
    for anak in simpul["bagian"]:
        hasil = cari_simpul(anak, nama_kategori)
        if hasil is not None:
            return hasil
    return None


def hitung_nilai_kategori(simpul, data):
    """Menghitung total nilai persediaan pada simpul dan seluruh jenjang di bawahnya."""
    total = 0
    for barang in data.values():
        if barang["kategori"] == simpul["nama"]:
            total += barang["harga"] * barang["stok"]

    # Kasus dasar eksplisit: simpul daun tidak memiliki sub-bagian
    if len(simpul["bagian"]) == 0:
        return total

    # Kasus rekursif: jumlahkan total nilai dari seluruh sub-kategori di bawahnya
    for anak in simpul["bagian"]:
        total += hitung_nilai_kategori(anak, data)
    return total


def tampilkan_pohon(simpul, tingkat=0):
    """Menampilkan hierarki pohon kategori secara rekursif."""
    print(f"{'  ' * tingkat}- {simpul['nama']}")
    if len(simpul["bagian"]) == 0:
        return
    for anak in simpul["bagian"]:
        tampilkan_pohon(anak, tingkat + 1)


def jalankan_menu():
    """Menjalankan menu konsol pengelola inventaris koperasi."""
    while True:
        print("\n==============================================")
        print("      PENGELOLA INVENTARIS KOPERASI")
        print("==============================================")
        print("1. Tambah barang")
        print("2. Cari barang (berdasarkan kode)")
        print("3. Hapus barang")
        print("4. Tampilkan daftar kategori unik (set)")
        print("5. Hitung total nilai seluruh persediaan")
        print("6. Hitung nilai persediaan per kategori berjenjang")
        print("7. Tampilkan seluruh barang")
        print("0. Keluar")
        pilihan = input("Pilih menu (0-7): ").strip()

        if pilihan == "1":
            kode = input("Masukkan kode barang (misal BRG007): ").strip().upper()
            if kode in inventaris:
                print(f"Kode {kode} sudah ada di inventaris.")
                continue
            nama = input("Masukkan nama barang: ").strip()
            harga = int(input("Masukkan harga barang (Rp): "))
            stok = int(input("Masukkan stok barang: "))
            print("Pilihan simpul kategori yang tersedia:")
            tampilkan_pohon(pohon_kategori)
            kat_input = input("Masukkan kategori barang: ").strip()
            simpul = cari_simpul(pohon_kategori, kat_input)
            if simpul is None:
                print("Kategori tidak ditemukan pada pohon kategori.")
            elif tambah_barang(inventaris, kode, nama, harga, stok, simpul["nama"]):
                print(f"Barang {kode} berhasil ditambahkan.")
            else:
                print("Gagal menambahkan barang (pastikan harga dan stok >= 0).")

        elif pilihan == "2":
            kode = input("Masukkan kode barang yang dicari: ").strip().upper()
            barang = cari_barang(inventaris, kode)
            if barang is None:
                print(f"Barang dengan kode '{kode}' tidak ditemukan.")
            else:
                print(f"Kode     : {kode}")
                print(f"Nama     : {barang['nama']}")
                print(f"Harga    : Rp{barang['harga']:,.2f}")
                print(f"Stok     : {barang['stok']}")
                print(f"Kategori : {barang['kategori']}")

        elif pilihan == "3":
            kode = input("Masukkan kode barang yang akan dihapus: ").strip().upper()
            if hapus_barang(inventaris, kode):
                print(f"Barang dengan kode '{kode}' berhasil dihapus.")
            else:
                print(f"Barang dengan kode '{kode}' tidak ditemukan.")

        elif pilihan == "4":
            kategori_unik = daftar_kategori(inventaris)
            print("Kategori yang sedang dipakai di inventaris:")
            for kat in sorted(kategori_unik):
                print(f"- {kat}")

        elif pilihan == "5":
            total = total_nilai_persediaan(inventaris)
            print(f"Total nilai seluruh persediaan: Rp{total:,.2f}")

        elif pilihan == "6":
            print("Hierarki kategori koperasi:")
            tampilkan_pohon(pohon_kategori)
            nama_kat = input("Masukkan nama kategori induk/simpul: ").strip()
            simpul = cari_simpul(pohon_kategori, nama_kat)
            if simpul is None:
                print(f"Kategori '{nama_kat}' tidak ditemukan di pohon kategori.")
            else:
                nilai_kat = hitung_nilai_kategori(simpul, inventaris)
                print(
                    f"Total nilai persediaan kategori '{simpul['nama']}' "
                    f"(beserta seluruh jenjang di bawahnya): Rp{nilai_kat:,.2f}"
                )

        elif pilihan == "7":
            if not inventaris:
                print("Inventaris masih kosong.")
            else:
                for kode, barang in inventaris.items():
                    print(
                        f"{kode} | {barang['nama']} | "
                        f"Rp{barang['harga']:,.2f} | Stok: {barang['stok']} | "
                        f"Kategori: {barang['kategori']}"
                    )

        elif pilihan == "0":
            print("Terima kasih telah menggunakan pengelola inventaris.")
            break
        else:
            print("Pilihan tidak valid. Silakan pilih angka 0-7.")


if __name__ == "__main__":
    jalankan_menu()
