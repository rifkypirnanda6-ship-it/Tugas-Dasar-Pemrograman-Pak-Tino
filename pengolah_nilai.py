# PROGRAM PENGOLAH NILAI SATU KELAS
# TUGAS PRAKTIKUM STI103 - BAGIAN B

# Data kelas: setiap baris berisi [nama, tugas, uts, uas]
kelas = [
    ["Rifky Pirnanda", 85, 80, 88],
    ["Kristian Aprianus", 78, 74, 80],
    ["Novisen Sukmawati", 90, 86, 92],
    ["Hanifah Khalisa", 65, 60, 70],
    ["Tomi Ali", 53, 99, 36],
    ["Budi Santoso", 45, 50, 40],
]


def hitung_akhir(nilai):
    """Menghitung nilai akhir (30% tugas, 30% UTS, 40% UAS) dibulatkan 2 desimal."""
    tugas, uts, uas = nilai[0], nilai[1], nilai[2]
    akhir = (0.30 * tugas) + (0.30 * uts) + (0.40 * uas)
    return round(akhir, 2)


def tentukan_huruf(akhir):
    """Menentukan grade huruf mutu berdasarkan nilai akhir."""
    if akhir >= 80:
        return "A"
    elif akhir >= 70:
        return "B"
    elif akhir >= 60:
        return "C"
    elif akhir >= 50:
        return "D"
    else:
        return "E"


def rata_kelas(data):
    """Menghitung rata-rata nilai akhir seluruh mahasiswa dalam data kelas."""
    if not data:
        return 0.0
    total = 0.0
    for baris in data:
        total += hitung_akhir(baris[1:])
    return round(total / len(data), 2)


def tertinggi(data):
    """Mengembalikan (nama, nilai_akhir) tertinggi; jika sama ambil yang pertama."""
    if not data:
        return "", 0.0
    nama_tertinggi = data[0][0]
    nilai_tertinggi = hitung_akhir(data[0][1:])
    for baris in data[1:]:
        nilai_sekarang = hitung_akhir(baris[1:])
        if nilai_sekarang > nilai_tertinggi:
            nama_tertinggi = baris[0]
            nilai_tertinggi = nilai_sekarang
    return nama_tertinggi, nilai_tertinggi
