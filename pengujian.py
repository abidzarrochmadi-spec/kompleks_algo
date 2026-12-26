"""Uji kebenaran, kedalaman rekursi, dan running time kedua versi Binary Search.
Jalankan: python pengujian.py  (Employee_HR.csv satu folder; perlu matplotlib)
Hasil: hasil_running_time.csv dan grafik_running_time.png"""
import csv, random, statistics, sys, timeit
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from binary_search_iteratif import KOLOM, cari_rentang_iteratif, muat_data
from rekursif import cari_rentang_rekursif

SKENARIO = {"awal": (96, 110), "tengah": (200, 220), "akhir": (290, 310), "tidak ada": (400, 500)}
FUNGSI = {"Iteratif": cari_rentang_iteratif, "Rekursif": cari_rentang_rekursif}
ULANG, JUMLAH = 15, 20000

def uji_kebenaran(jam, kasus=20000):
    """Bandingkan kedua versi dengan pencarian linear."""
    acak = random.Random(1)
    def cek(data, a, b):
        hasil = cari_rentang_iteratif(data, a, b)
        assert hasil == cari_rentang_rekursif(data, a, b)
        assert data[hasil[0]:hasil[1]] == [v for v in data if a <= v <= b]
    tetap = [(200, 220), (96, 96), (310, 310), (0, 50), (400, 500), (96, 310)]
    for a, b in tetap:
        cek(jam, a, b)      # dataset penuh
        cek([], a, b)       # data kosong
    for _ in range(kasus - 2 * len(tetap)):
        a, b = sorted((acak.randint(80, 330), acak.randint(80, 330)))
        cek(sorted(acak.choices(jam, k=acak.randint(0, 60))), a, b)
    return kasus

def kedalaman(data):
    """Kedalaman rekursi maksimum pada keempat skenario, termasuk pemanggilan basis."""
    kini = maks = 0
    def profil(frame, kejadian, arg):
        nonlocal kini, maks
        if frame.f_code.co_name.startswith("batas_"):
            if kejadian == "call":
                kini += 1
                maks = max(maks, kini)
            elif kejadian == "return":
                kini -= 1
    for a, b in SKENARIO.values():
        sys.setprofile(profil)
        try:
            cari_rentang_rekursif(data, a, b)
        finally:
            sys.setprofile(None)
    return maks

def main():
    jam = [int(r[KOLOM]) for r in muat_data()]
    i, j = cari_rentang_iteratif(jam, 200, 220)
    print("Jam 200-220:", j - i, "karyawan")
    print("Uji kebenaran lolos:", uji_kebenaran(jam), "kasus")

    ukuran = [1, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, len(jam)]
    acak = random.Random(42).sample(jam, len(jam))
    data = {n: sorted(acak[:n]) for n in ukuran}
    print("Kedalaman rekursi:", {n: kedalaman(data[n]) for n in ukuran})

    waktu = {(f, s, n): [] for f in FUNGSI for s in SKENARIO for n in ukuran}
    for _ in range(ULANG):
        for s, (a, b) in SKENARIO.items():
            for n in ukuran:
                for f, fn in FUNGSI.items():    # berselang-seling: iteratif, rekursif
                    d = data[n]
                    waktu[f, s, n].append(timeit.timeit(lambda: fn(d, a, b), number=JUMLAH))
    hasil = {k: statistics.median(v) / JUMLAH * 1e6 for k, v in waktu.items()}

    with open("hasil_running_time.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["algoritma", "skenario", "n", "mikrodetik"])
        w.writerows([*k, f"{v:.3f}"] for k, v in hasil.items())

    fig, sumbu = plt.subplots(2, 2, figsize=(10, 7), sharex=True, sharey=True)
    for ax, s in zip(sumbu.flat, SKENARIO):
        for f, gaya in (("Iteratif", "o-"), ("Rekursif", "s--")):
            ax.plot(ukuran, [hasil[f, s, n] for n in ukuran], gaya, label=f)
        ax.set(xscale="log", title=f"Skenario {s}")
        ax.grid(alpha=.3)
        ax.legend(loc="upper left")
    fig.supxlabel("Ukuran input n (skala log)")
    fig.supylabel("Waktu per pencarian rentang (mikrodetik)")
    fig.tight_layout()
    fig.savefig("grafik_running_time.png", dpi=160)

    for s in SKENARIO:
        it, rk = hasil["Iteratif", s, len(jam)], hasil["Rekursif", s, len(jam)]
        print(f"n={len(jam)} {s}: iteratif {it:.3f}, rekursif {rk:.3f}, rasio {rk / it:.2f}")

if __name__ == "__main__":
    main()
