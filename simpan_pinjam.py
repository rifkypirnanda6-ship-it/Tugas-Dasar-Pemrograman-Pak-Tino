# PROGRAM SIMPAN PINJAM KOPERASI MAHASISWA
# TUGAS PRAKTIKUM STI103

print("======================================")
print("     KOPERASI MAHASISWA - SIMPAN PINJAM")
print("======================================")

# 1. INPUT JUMLAH PINJAMAN

pinjaman = int(input("Masukkan jumlah pinjaman (Rp): "))

while pinjaman < 500000 or pinjaman > 10000000:
    print("Pinjaman tidak valid!")
    print("Minimal Rp500.000 dan maksimal Rp10.000.000")
    pinjaman = int(input("Masukkan kembali jumlah pinjaman: "))


# 2. INPUT LAMA ANGSURAN

angsuran = int(input("Masukkan lama angsuran (bulan): "))

while angsuran < 3 or angsuran > 24:
    print("Lama angsuran tidak valid!")
    print("Angsuran harus antara 3 sampai 24 bulan.")
    angsuran = int(input("Masukkan kembali lama angsuran: "))


# 3. MENENTUKAN SUKU BUNGA

if angsuran >= 3 and angsuran <= 6:
    bunga_tahun = 0.06

elif angsuran >= 7 and angsuran <= 12:
    bunga_tahun = 0.09

else:
    bunga_tahun = 0.12


# 4. MENGHITUNG ANGSURAN

pokok = pinjaman / angsuran
bunga = pinjaman * (bunga_tahun / 12)
total_bayar = pokok + bunga

sisa = pinjaman
total_bunga = bunga * angsuran


# 5. MENAMPILKAN TABEL ANGSURAN

print("\n===============================================================================")
print("                             TABEL ANGSURAN")
print("===============================================================================")

print(
    f"{'Bulan':>5} | "
    f"{'Angsuran Pokok':>15} | "
    f"{'Bunga':>13} | "
    f"{'Total Bayar':>15} | "
    f"{'Sisa Pinjaman':>16}"
)
print("-" * 79)

for bulan in range(1, angsuran + 1):

    sisa = sisa - pokok

    if sisa < 1:
        sisa = 0

    str_pokok = f"Rp{pokok:,.2f}"
    str_bunga = f"Rp{bunga:,.2f}"
    str_total = f"Rp{total_bayar:,.2f}"
    str_sisa = f"Rp{sisa:,.2f}"

    print(
        f"{bulan:5} | "
        f"{str_pokok:>15} | "
        f"{str_bunga:>13} | "
        f"{str_total:>15} | "
        f"{str_sisa:>16}"
    )


# 6. MENAMPILKAN RINGKASAN

total_pembayaran = pinjaman + total_bunga

print("\n======================================")
print("             RINGKASAN")
print("======================================")

print(f"Jumlah Pinjaman    : Rp{pinjaman:,.2f}")
print(f"Lama Angsuran      : {angsuran} bulan")
print(f"Bunga Per Tahun    : {bunga_tahun * 100:.0f}%")
print(f"Total Bunga        : Rp{total_bunga:,.2f}")
print(f"Total Pembayaran   : Rp{total_pembayaran:,.2f}")

print("======================================")
print("       TERIMA KASIH")
print("======================================")