# Permainan Tebak Kata

Permainan tebak kata (hangman) berbahasa Indonesia berbasis terminal.
Pilih kategori, lalu tebak huruf satu per satu — atau langsung tebak
seluruh katanya — sebelum nyawamu habis.

## Cara menjalankan

```bash
python tebak_kata.py
```

Tidak butuh dependensi apa pun, cukup Python 3.8+.

## Cara bermain

1. Pilih kategori: hewan, buah, makanan, kota, atau benda.
2. Kata rahasia ditampilkan sebagai garis bawah, misalnya `_ _ _ _ _`.
3. Ketik **satu huruf** untuk menebak huruf, atau ketik **seluruh kata**
   kalau sudah yakin.
4. Tebakan huruf yang salah mengurangi 1 nyawa. Kamu punya **6 nyawa**.
5. Kalau semua huruf terbuka sebelum nyawa habis, kamu menang dan
   mendapat skor: `nyawa tersisa x 10 + jumlah huruf x 5`.

## Contoh sesi

```
========================================
   PERMAINAN TEBAK KATA
   Tebak katanya sebelum nyawamu habis!
========================================
Kategori yang tersedia:
  1. Hewan (18 kata)
  2. Buah (16 kata)
  3. Makanan (12 kata)
  4. Kota (15 kata)
  5. Benda (16 kata)
Pilih nomor kategori (atau ketik namanya): 1

--- Ronde 1 | Kategori: Hewan ---
Kata terdiri dari 5 huruf. Nyawa: 6

  +---+
  |   |
      |
      |
      |
      |
=========
Kata : _ _ _ _ _
Huruf ditebak: - | Nyawa tersisa: 6
Tebak 1 huruf, atau tebak seluruh kata: a
Benar! Huruf 'a' ada di kata itu.

Kata : _ a _ a _
...
SELAMAT! Katanya memang 'gajah'.
Skor ronde ini: 65 (nyawa 4 x 10 + 5 huruf x 5)
Skor total: 65

Main lagi? (y/n): n

Terima kasih sudah bermain! Skor akhirmu: 65
```

## Isi repo

- `tebak_kata.py` — seluruh permainan (stdlib saja, tanpa dependensi)
- `README.md` — panduan ini
- `LICENSE` — lisensi MIT

## Lisensi

MIT — bebas dipakai, diubah, dan dibagikan.

## Versi Android

Tebak Kata juga tersedia sebagai aplikasi Android. Unduh APK dari [GitHub Releases](https://github.com/indonlol123/permainan-tebak-kata/releases/latest), lalu pasang berkas `permainan-tebak-kata-v1.0.0.apk`. Kode sumber Android dan cara build ulang ada di folder [`android/`](android/).
