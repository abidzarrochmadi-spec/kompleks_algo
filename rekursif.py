"""Binary Search rekursif untuk pencarian rentang jam kerja karyawan."""

def batas_bawah_rekursif(data, x, kiri, kanan):
    """Indeks pertama di data[kiri:kanan] dengan nilai >= x."""
    if kiri >= kanan:
        return kiri
    tengah = (kiri + kanan) // 2
    if data[tengah] < x:
        return batas_bawah_rekursif(data, x, tengah + 1, kanan)
    return batas_bawah_rekursif(data, x, kiri, tengah)

def batas_atas_rekursif(data, x, kiri, kanan):
    """Indeks pertama di data[kiri:kanan] dengan nilai > x."""
    if kiri >= kanan:
        return kiri
    tengah = (kiri + kanan) // 2
    if data[tengah] <= x:
        return batas_atas_rekursif(data, x, tengah + 1, kanan)
    return batas_atas_rekursif(data, x, kiri, tengah)

def cari_rentang_rekursif(data, bawah, atas):
    """Hasil (awal, akhir): yang cocok ada di data[awal:akhir]. Syarat bawah <= atas."""
    return (batas_bawah_rekursif(data, bawah, 0, len(data)),
            batas_atas_rekursif(data, atas, 0, len(data)))
