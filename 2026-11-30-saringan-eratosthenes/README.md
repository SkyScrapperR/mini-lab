# Saringan Eratosthenes

Mencari bilangan prima sampai N dengan metode saringan Eratosthenes. Program menampilkan langkah mencoret kelipatan, grid bilangan (prima ditandai `[ ]`), dan opsional faktorisasi prima. Cocok untuk belajar bilangan prima di SD.

## Cara menjalankan

```
python3 saringan.py 30 --faktor 60
```

`N` default 50; `--faktor` bersifat opsional.

## Contoh keluaran

```
Prima 2: coret 4, 6, 8, ..., 30
Prima 3: coret 9, 15, 21, 27
Prima 5: coret 25

   1   [2]  [3]   4   [5]   6   [7]   8    9   10
 [11]  12  [13]  14   15   16  [17]  18  [19]  20
  21   22  [23]  24   25   26   27   28  [29]  30

Ada 10 bilangan prima: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29
60 = 2 x 2 x 3 x 5
```
