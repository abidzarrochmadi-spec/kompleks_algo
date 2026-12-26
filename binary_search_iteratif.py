"""Bagian Dina: Binary Search iteratif + pengujian running time.
Jalankan: python binary_search_iteratif.py  (Employee_HR.csv satu folder)
Jika ada rekursif.py berisi cari_rentang_rekursif(data, bawah, atas), ikut diuji."""
import csv, random, statistics, timeit
import matplotlib.pyplot as plt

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

def main():
    jam = [int(r[KOLOM]) for r in muat_data()]
    # cek kebenaran terhadap pencarian linear
    for a, b in [(200, 220), (96, 96), (310, 310), (0, 50), (400, 500), (96, 310)]:
        i, j = cari_rentang_iteratif(jam, a, b)
        assert jam[i:j] == [v for v in jam if a <= v <= b]
    i, j = cari_rentang_iteratif(jam, 200, 220)
    print("Jam 200-220:", j - i, "karyawan")

    fungsi = {"Iteratif": cari_rentang_iteratif}
    try:
        from rekursif import cari_rentang_rekursif
        fungsi["Rekursif"] = cari_rentang_rekursif
    except ImportError:
        pass
    ukuran = [1, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, len(jam)]
    skenario = {"awal": (96, 110), "tengah": (200, 220), "akhir": (290, 310), "tidak ada": (400, 500)}
    acak = random.Random(42).sample(jam, len(jam))
    data = {n: sorted(acak[:n]) for n in ukuran}
    hasil = {}
    for nama, fn in fungsi.items():
        for s, (a, b) in skenario.items():
            for n in ukuran:
                t = timeit.repeat(lambda: fn(data[n], a, b), number=20000, repeat=7)
                hasil[nama, s, n] = statistics.median(t) / 20000 * 1e6
    with open("hasil_running_time.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["algoritma", "skenario", "n", "mikrodetik"])
        w.writerows([*k, round(v, 4)] for k, v in hasil.items())
    plt.figure(figsize=(8, 4.5))
    for nama in fungsi:
        for s in skenario:
            plt.plot(ukuran, [hasil[nama, s, n] for n in ukuran], "o-" if nama == "Iteratif" else "s--", label=f"{nama} - {s}")
    plt.xscale("log")
    plt.xlabel("Ukuran input n (skala log)")
    plt.ylabel("Waktu per pencarian rentang (mikrodetik)")
    plt.title("Running time Binary Search")
    plt.legend(); plt.grid(alpha=.3); plt.tight_layout()
    plt.savefig("grafik_running_time.png", dpi=160)
    for n in ukuran:
        print(n, {s: round(hasil["Iteratif", s, n], 3) for s in skenario})

if __name__ == "__main__":
    main()
