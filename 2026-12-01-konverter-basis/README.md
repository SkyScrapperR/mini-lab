# Konverter Basis Bilangan

Mengubah bilangan antar basis 2 sampai 16 (biner, oktal, desimal, heksadesimal) sambil menampilkan langkah pembagian berulang. Cocok untuk belajar sistem bilangan.

## Cara menjalankan

```
python3 basis.py 156 --ke 2
python3 basis.py 9C --dari 16 --ke 8
python3 -m unittest -q   # menjalankan tes
```

## Contoh keluaran

```
156 (basis 10) = 156 (desimal)

Langkah pembagian dengan 8:
156 : 8 = 19 sisa 4 (4)
19 : 8 = 2 sisa 3 (3)
2 : 8 = 0 sisa 2 (2)
Baca sisa dari bawah ke atas.

Hasil: 234 (basis 8)
```
