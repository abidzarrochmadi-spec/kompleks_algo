# Membuat grafik untuk laporan dari hasil_running_time.csv (aplikasi tidak memerlukan file ini)
# Pasang sekali: pip install matplotlib     Jalankan: python grafik.py
import csv, os
import matplotlib.pyplot as plt

os.chdir(os.path.dirname(os.path.abspath(__file__)))
with open("hasil_running_time.csv") as f:
    hasil = list(csv.DictReader(f))

gambar, sumbu = plt.subplots(1, 3, figsize=(9, 4), sharey=True, layout="constrained")
for ax, skenario in zip(sumbu, ["Terbaik", "Tengah", "Terburuk"]):
    baris = [b for b in hasil if b["skenario"] == skenario]
    n = [int(b["n"]) for b in baris]
    ax.plot(n, [float(b["iteratif"]) for b in baris], "o-", label="Iteratif", markersize=4)
    ax.plot(n, [float(b["rekursif"]) for b in baris], "s--", label="Rekursif", markersize=4)
    ax.set(title=skenario, xscale="log", xlabel="Ukuran input n")
    ax.grid(alpha=.3)
sumbu[0].set_ylabel("Waktu (mikrodetik)")
sumbu[0].legend()
gambar.savefig("grafik_running_time.png", dpi=200)
print("Tersimpan: grafik_running_time.png")
