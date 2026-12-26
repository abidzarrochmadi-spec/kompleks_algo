import csv

KOLOM = "average_montly_hours"

def batas_bawah(data, x):
    """Indeks pertama dengan data[i] >= x."""
    kiri, kanan = 0, len(data)
    while kiri < kanan:
        tengah = (kiri + kanan) // 2
        if data[tengah] < x:
            kiri = tengah + 1
        else:
            kanan = tengah
    return kiri

def batas_atas(data, x):
    """Indeks pertama dengan data[i] > x."""
    kiri, kanan = 0, len(data)
    while kiri < kanan:
        tengah = (kiri + kanan) // 2
        if data[tengah] <= x:
            kiri = tengah + 1
        else:
            kanan = tengah
    return kiri

def cari_rentang_iteratif(data, bawah, atas):
    """Hasil (awal, akhir): yang cocok ada di data[awal:akhir]. Syarat bawah <= atas."""
    return batas_bawah(data, bawah), batas_atas(data, atas)

def muat_data(path="Employee_HR.csv"):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return sorted(csv.DictReader(f), key=lambda r: int(r[KOLOM]))
