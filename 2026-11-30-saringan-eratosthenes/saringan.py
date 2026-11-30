"""Saringan Eratosthenes: mencari bilangan prima sampai N dan menampilkan
langkah mencoret kelipatan, cocok untuk belajar bilangan prima di SD."""
import argparse


def saringan(n):
    """Kembalikan (daftar prima, langkah) untuk bilangan 2..n."""
    if n < 2:
        return [], []
    prima = [True] * (n + 1)
    prima[0] = prima[1] = False
    langkah = []
    p = 2
    while p * p <= n:
        if prima[p]:
            dicoret = [k for k in range(p * p, n + 1, p) if prima[k]]
            for k in dicoret:
                prima[k] = False
            langkah.append((p, dicoret))
        p += 1
    return [i for i, v in enumerate(prima) if v], langkah


def faktor_prima(x):
    """Faktorisasi prima dari x (x >= 2), mis. 60 -> [2, 2, 3, 5]."""
    hasil, d = [], 2
    while d * d <= x:
        while x % d == 0:
            hasil.append(d)
            x //= d
        d += 1
    if x > 1:
        hasil.append(x)
    return hasil


def tampilkan_grid(n, daftar_prima, kolom=10):
    himpunan = set(daftar_prima)
    lebar = len(str(n)) + 1
    for i in range(1, n + 1):
        sel = f"[{i}]" if i in himpunan else f" {i} "
        print(sel.rjust(lebar + 2), end="")
        if i % kolom == 0 or i == n:
            print()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("n", type=int, nargs="?", default=50, help="batas atas (default 50)")
    ap.add_argument("--faktor", type=int, help="tampilkan faktorisasi prima bilangan ini")
    a = ap.parse_args()

    daftar, langkah = saringan(a.n)
    print(f"Saringan Eratosthenes sampai {a.n}\n")
    for p, dicoret in langkah:
        print(f"Prima {p}: coret {', '.join(map(str, dicoret)) or '(tidak ada)'}")
    print("\nGrid (prima ditandai [ ]):")
    tampilkan_grid(a.n, daftar)
    print(f"\nAda {len(daftar)} bilangan prima: {', '.join(map(str, daftar))}")
    if a.faktor:
        if a.faktor < 2:
            print("Faktorisasi butuh bilangan >= 2.")
        else:
            f = faktor_prima(a.faktor)
            print(f"\n{a.faktor} = {' x '.join(map(str, f))}")


if __name__ == "__main__":
    main()
