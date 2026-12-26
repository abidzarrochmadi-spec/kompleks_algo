# Binary Search iteratif vs rekursif: mencari karyawan berdasarkan jam kerja
# Jalankan: python aplikasi.py  (tidak perlu memasang apa pun)
import csv, os, random, statistics, timeit
import tkinter as tk
from tkinter import messagebox, ttk

# ===== 1. ALGORITMA ITERATIF =====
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

# ===== 2. ALGORITMA REKURSIF =====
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

# ===== 3. DATA (diurutkan satu kali) =====
os.chdir(os.path.dirname(os.path.abspath(__file__)))    # pakai folder tempat file ini berada
with open("Employee_HR.csv", encoding="utf-8-sig") as f:
    karyawan = sorted(csv.DictReader(f), key=lambda k: int(k["average_montly_hours"]))
jam = [int(k["average_montly_hours"]) for k in karyawan]

# ===== 4. PENGUJIAN RUNNING TIME =====
UKURAN = [1, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, len(jam)]
SKENARIO = {"Terbaik": (400, 500),    # di atas semua data: langkah paling sedikit
            "Tengah": (200, 220),     # contoh pencarian biasa
            "Terburuk": (0, 50)}      # di bawah semua data: langkah paling banyak

def ukur():
    """Median waktu (mikrodetik) satu pencarian: {(skenario, n): (iteratif, rekursif)}."""
    acak = random.Random(42).sample(jam, len(jam))
    data = {n: sorted(acak[:n]) for n in UKURAN}
    waktu = {(nama, n): ([], []) for nama in SKENARIO for n in UKURAN}
    for _ in range(15):               # 15 putaran; tiap putaran mengukur semua titik
        for (nama, n), (iteratif, rekursif) in waktu.items():
            a, b = SKENARIO[nama]
            iteratif.append(timeit.timeit(lambda: cari_rentang_iteratif(data[n], a, b), number=2000))
            rekursif.append(timeit.timeit(lambda: cari_rentang_rekursif(data[n], a, b), number=2000))
    return {k: [statistics.median(t) / 2000 * 1e6 for t in v] for k, v in waktu.items()}

def hitung_langkah(data, x, cari_atas):
    """Jumlah langkah (perbandingan) untuk menemukan satu batas."""
    kiri, kanan, langkah = 0, len(data), 0
    while kiri < kanan:
        tengah = (kiri + kanan) // 2
        langkah += 1
        if data[tengah] < x or (cari_atas and data[tengah] == x):
            kiri = tengah + 1
        else:
            kanan = tengah
    return langkah

# ===== 5. TAMPILAN =====
DETAIL = ["Karyawan ditemukan", "Indeks awal", "Indeks akhir", "Langkah batas bawah",
          "Langkah batas atas", "Tumpukan fungsi (memori)", "Waktu (mikrodetik)"]
catatan = {}                          # hasil tiap metode untuk rentang yang sedang dicari
rentang_terakhir = None

def buat_tabel(induk, kolom, tinggi):
    tabel = ttk.Treeview(induk, columns=kolom, show="headings", height=tinggi)
    for k in kolom:
        tabel.heading(k, text=k)
        tabel.column(k, width=105, anchor="center")
    return tabel

def jalankan():
    global rentang_terakhir
    try:
        a, b = int(isi_min.get()), int(isi_maks.get())
    except ValueError:
        messagebox.showerror("Input salah", "Jam harus berupa angka bulat.")
        return
    if a > b:
        messagebox.showerror("Input salah", "Jam minimum tidak boleh lebih besar dari maksimum.")
        return
    metode = pilihan.get()
    if metode == "Iteratif":
        fungsi = cari_rentang_iteratif
    else:
        fungsi = cari_rentang_rekursif
    awal, akhir = fungsi(jam, a, b)
    waktu = statistics.median(timeit.repeat(lambda: fungsi(jam, a, b), number=1000, repeat=15)) / 1000 * 1e6

    if (a, b) != rentang_terakhir:    # rentang baru: kosongkan catatan lama
        catatan.clear()
        rentang_terakhir = (a, b)
    langkah_bawah, langkah_atas = hitung_langkah(jam, a, False), hitung_langkah(jam, b, True)
    tumpukan = 1 if metode == "Iteratif" else max(langkah_bawah, langkah_atas) + 1
    catatan[metode] = [akhir - awal, awal, akhir, langkah_bawah, langkah_atas, tumpukan, round(waktu, 3)]
    tampilkan_detail(metode, a, b)

    tabel_karyawan.delete(*tabel_karyawan.get_children())
    for k in karyawan[awal:akhir]:
        tabel_karyawan.insert("", "end", values=(k["EmpId"], k["average_montly_hours"], k["Department"]))

def tampilkan_detail(metode, a, b):
    label_hasil.config(text=f"{metode} dijalankan: {catatan[metode][0]} karyawan dengan {a}-{b} jam/bulan.")
    kosong = ["-"] * len(DETAIL)
    tabel_detail.delete(*tabel_detail.get_children())
    for isi in zip(DETAIL, catatan.get("Iteratif", kosong), catatan.get("Rekursif", kosong)):
        tabel_detail.insert("", "end", values=isi)
    if len(catatan) < 2:
        lain = "Rekursif" if metode == "Iteratif" else "Iteratif"
        label_banding.config(text=f"Pilih {lain} lalu tekan Jalankan untuk membandingkan.")
        return
    iteratif, rekursif = catatan["Iteratif"], catatan["Rekursif"]
    sama = "sama" if iteratif[:3] == rekursif[:3] else "BERBEDA"
    label_banding.config(text=f"Hasil keduanya {sama}. Waktu rekursif {rekursif[-1] / iteratif[-1]:.2f} kali waktu iteratif.")

def tampilkan_pengujian(hasil):
    ttk.Label(kanan, text="Running time semua ukuran: iteratif / rekursif (mikrodetik)").pack(pady=(10, 4))
    tabel = buat_tabel(kanan, ("n", *SKENARIO), len(UKURAN))
    for n in UKURAN:
        tabel.insert("", "end", values=(n, *(f"{hasil[s, n][0]:.3f} / {hasil[s, n][1]:.3f}" for s in SKENARIO)))
    tabel.pack(fill="x")

    menang = sum(i < r for i, r in hasil.values())
    ttk.Label(kanan, padding=6, text=f"Iteratif lebih cepat di {menang} dari {len(hasil)} pengujian. Waktu keduanya "
              "O(log n).\nMemori tambahan: iteratif O(1), rekursif O(log n).").pack(fill="x")

    with open("hasil_running_time.csv", "w", newline="") as f:
        tulis = csv.writer(f)
        tulis.writerow(["skenario", "n", "iteratif", "rekursif"])
        for (nama, n), (i, r) in hasil.items():
            tulis.writerow([nama, n, f"{i:.3f}", f"{r:.3f}"])

if __name__ == "__main__":
    print("Mengukur running time, tunggu beberapa detik...")
    hasil = ukur()                    # diukur sebelum jendela dibuka

    jendela = tk.Tk()
    jendela.title("Binary Search Iteratif vs Rekursif")
    jendela.geometry("1000x640")
    kiri = ttk.Frame(jendela, padding=8)
    kiri.pack(side="left", fill="y")
    kanan = ttk.Frame(jendela, padding=8)
    kanan.pack(side="left", fill="both", expand=True)

    baris = ttk.Frame(kiri)
    baris.pack(fill="x")
    ttk.Label(baris, text="Jam").pack(side="left")
    isi_min = ttk.Entry(baris, width=6)
    isi_min.insert(0, "200")
    isi_min.pack(side="left", padx=4)
    ttk.Label(baris, text="sampai").pack(side="left")
    isi_maks = ttk.Entry(baris, width=6)
    isi_maks.insert(0, "220")
    isi_maks.pack(side="left", padx=4)
    baris2 = ttk.Frame(kiri)
    baris2.pack(fill="x", pady=(8, 0))
    pilihan = tk.StringVar(value="Iteratif")
    for metode in ("Iteratif", "Rekursif"):
        ttk.Radiobutton(baris2, text=metode, value=metode, variable=pilihan).pack(side="left", padx=(0, 12))
    ttk.Button(baris2, text="Jalankan", command=jalankan).pack(side="left")
    label_hasil = ttk.Label(kiri, wraplength=290)
    label_hasil.pack(fill="x", pady=8)
    gulir = ttk.Scrollbar(kiri)
    gulir.pack(side="right", fill="y")
    tabel_karyawan = buat_tabel(kiri, ("ID", "Jam/bulan", "Departemen"), 10)
    tabel_karyawan.pack(fill="both", expand=True)
    tabel_karyawan.config(yscrollcommand=gulir.set)
    gulir.config(command=tabel_karyawan.yview)

    ttk.Label(kanan, text="Detail pencarian").pack(pady=(0, 4))
    tabel_detail = buat_tabel(kanan, ("Keterangan", "Iteratif", "Rekursif"), len(DETAIL))
    tabel_detail.pack(fill="x")
    label_banding = ttk.Label(kanan, padding=6)
    label_banding.pack(fill="x")
    tampilkan_pengujian(hasil)
    jalankan()
    jendela.mainloop()
