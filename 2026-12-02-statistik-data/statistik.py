"""Statistik data sederhana untuk belajar matematika SD.

Menghitung rata-rata, median, modus, jangkauan, nilai terkecil/terbesar,
dan menampilkan diagram batang teks dari data frekuensi.
"""
import sys
from collections import Counter


def baca_data(teks):
    """Ubah teks 'a, b c' menjadi daftar angka. Angka desimal boleh pakai koma/titik."""
    bersih = teks.replace(";", " ").replace("\n", " ")
    bagian = [b for b in bersih.replace(" ,", " ").split() if b]
    hasil = []
    for b in bagian:
        b = b.strip(",")
        if not b:
            continue
        try:
            hasil.append(float(b))
        except ValueError:
            raise ValueError(f"'{b}' bukan angka")
    if not hasil:
        raise ValueError("data kosong")
    return hasil


def median(data):
    s = sorted(data)
    n = len(s)
    t = n // 2
    return s[t] if n % 2 else (s[t - 1] + s[t]) / 2


def modus(data):
    """Kembalikan daftar modus (bisa lebih dari satu); kosong jika semua unik."""
    c = Counter(data)
    terbanyak = max(c.values())
    if terbanyak == 1 and len(c) > 1:
        return []
    return sorted(k for k, v in c.items() if v == terbanyak)


def fmt(x):
    return str(int(x)) if x == int(x) else f"{x:.2f}".rstrip("0").rstrip(".")


def ringkasan(data):
    return {
        "banyak": len(data),
        "jumlah": sum(data),
        "rata-rata": sum(data) / len(data),
        "median": median(data),
        "modus": modus(data),
        "terkecil": min(data),
        "terbesar": max(data),
        "jangkauan": max(data) - min(data),
    }


def diagram_batang(data, lebar=30):
    c = Counter(data)
    maks = max(c.values())
    baris = []
    for k in sorted(c):
        panjang = max(1, round(c[k] / maks * lebar))
        baris.append(f"{fmt(k):>6} | {'█' * panjang} {c[k]}")
    return "\n".join(baris)


def laporan(data):
    r = ringkasan(data)
    mod = ", ".join(fmt(m) for m in r["modus"]) or "tidak ada"
    return "\n".join([
        f"Data terurut : {', '.join(fmt(x) for x in sorted(data))}",
        f"Banyak data  : {r['banyak']}",
        f"Jumlah       : {fmt(r['jumlah'])}",
        f"Rata-rata    : {fmt(r['rata-rata'])}  (jumlah : banyak data)",
        f"Median       : {fmt(r['median'])}  (nilai tengah)",
        f"Modus        : {mod}  (paling sering muncul)",
        f"Terkecil     : {fmt(r['terkecil'])}",
        f"Terbesar     : {fmt(r['terbesar'])}",
        f"Jangkauan    : {fmt(r['jangkauan'])}  (terbesar - terkecil)",
        "",
        "Diagram batang (nilai | frekuensi):",
        diagram_batang(data),
    ])


def main():
    if len(sys.argv) > 1:
        teks = " ".join(sys.argv[1:])
    else:
        teks = input("Masukkan data (pisahkan dengan spasi): ")
    try:
        print(laporan(baca_data(teks)))
    except ValueError as e:
        print(f"Kesalahan: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
