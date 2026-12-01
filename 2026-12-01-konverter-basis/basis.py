#!/usr/bin/env python3
"""Konverter basis bilangan (2-16) lengkap dengan langkah pembagian berulang."""
import argparse

DIGIT = "0123456789ABCDEF"


def ke_basis(n, basis):
    """Ubah bilangan bulat >= 0 ke basis tertentu; kembalikan (hasil, langkah)."""
    if n == 0:
        return "0", []
    langkah, sisa_list = [], []
    while n > 0:
        q, r = divmod(n, basis)
        langkah.append(f"{n} : {basis} = {q} sisa {r} ({DIGIT[r]})")
        sisa_list.append(DIGIT[r])
        n = q
    return "".join(reversed(sisa_list)), langkah


def dari_basis(teks, basis):
    """Ubah teks berbasis tertentu ke desimal; validasi tiap digit."""
    teks = teks.strip().upper()
    if not teks:
        raise ValueError("Bilangan kosong.")
    total = 0
    for ch in teks:
        if ch not in DIGIT[:basis]:
            raise ValueError(f"Digit '{ch}' tidak valid untuk basis {basis}.")
        total = total * basis + DIGIT.index(ch)
    return total


def main():
    p = argparse.ArgumentParser(description="Konverter basis bilangan 2-16.")
    p.add_argument("bilangan", help="bilangan yang diubah, mis. 156 atau 9C")
    p.add_argument("--dari", type=int, default=10, help="basis asal (default 10)")
    p.add_argument("--ke", type=int, default=2, help="basis tujuan (default 2)")
    a = p.parse_args()
    for b in (a.dari, a.ke):
        if not 2 <= b <= 16:
            p.error("basis harus antara 2 dan 16")
    try:
        n = dari_basis(a.bilangan, a.dari)
    except ValueError as e:
        p.error(str(e))
    hasil, langkah = ke_basis(n, a.ke)
    print(f"{a.bilangan.upper()} (basis {a.dari}) = {n} (desimal)")
    if langkah:
        print(f"\nLangkah pembagian dengan {a.ke}:")
        print("\n".join(langkah))
        print("Baca sisa dari bawah ke atas.")
    print(f"\nHasil: {hasil} (basis {a.ke})")


if __name__ == "__main__":
    main()
