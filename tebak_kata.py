"""Permainan Tebak Kata (hangman) berbahasa Indonesia.

Jalankan dengan:  python tebak_kata.py
Pilih kategori, lalu tebak huruf satu per satu (atau langsung tebak
seluruh katanya). Kamu punya 6 nyawa; setiap tebakan huruf yang salah
mengurangi 1 nyawa.

Hanya memakai pustaka standar Python (stdlib), tanpa dependensi.
"""

import random

KATEGORI = {
    "hewan": [
        "kucing", "anjing", "gajah", "harimau", "kelinci", "kuda",
        "monyet", "buaya", "elang", "kambing", "beruang", "rusa",
        "ular", "katak", "bebek", "ayam", "ikan", "singa",
    ],
    "buah": [
        "mangga", "pisang", "apel", "jeruk", "durian", "pepaya",
        "nanas", "melon", "anggur", "semangka", "rambutan", "salak",
        "jambu", "alpukat", "stroberi", "kiwi",
    ],
    "makanan": [
        "nasigoreng", "soto", "rendang", "bakso", "sate", "gado",
        "mieayam", "pecel", "rawon", "pempek", "martabak", "ketoprak",
    ],
    "kota": [
        "jakarta", "bandung", "surabaya", "medan", "makassar",
        "yogyakarta", "semarang", "palembang", "kediri", "malang",
        "bogor", "denpasar", "balikpapan", "pontianak", "manado",
    ],
    "benda": [
        "meja", "kursi", "laptop", "televisi", "lemari", "buku",
        "pensil", "sepeda", "motor", "mobil", "jam", "kacamata",
        "payung", "tas", "sepatu", "kulkas",
    ],
}

NYAWA_AWAL = 6


def gambar_gantungan(sisa_nyawa: int) -> str:
    """Gambar ASCII sederhana sesuai jumlah kesalahan."""
    salah = NYAWA_AWAL - sisa_nyawa
    bagian = [
        "  +---+",
        "  |   |",
        "  O   |" if salah >= 1 else "      |",
        " /|\\  |" if salah >= 3 else (" /|   |" if salah == 2 else "      |"),
        " / \\  |" if salah >= 5 else (" /    |" if salah == 4 else "      |"),
        "      |",
        "=========",
    ]
    return "\n".join(bagian)


def tampilkan_kata(kata: str, tebakan: set) -> str:
    """Kata dengan huruf yang belum ditebak diganti garis bawah."""
    return " ".join(huruf if huruf in tebakan else "_" for huruf in kata)


def pilih_kategori() -> str:
    print("Kategori yang tersedia:")
    for i, nama in enumerate(KATEGORI, start=1):
        print(f"  {i}. {nama.capitalize()} ({len(KATEGORI[nama])} kata)")
    while True:
        pilihan = input("Pilih nomor kategori (atau ketik namanya): ").strip().lower()
        if pilihan.isdigit():
            nomor = int(pilihan)
            if 1 <= nomor <= len(KATEGORI):
                return list(KATEGORI)[nomor - 1]
        elif pilihan in KATEGORI:
            return pilihan
        print("Pilihan tidak dikenal, coba lagi.")


def main() -> None:
    print("=" * 40)
    print("   PERMAINAN TEBAK KATA")
    print("   Tebak katanya sebelum nyawamu habis!")
    print("=" * 40)

    skor_total = 0
    ronde = 0

    while True:
        ronde += 1
        kategori = pilih_kategori()
        kata = random.choice(KATEGORI[kategori])
        tebakan: set = set()
        nyawa = NYAWA_AWAL
        print(f"\n--- Ronde {ronde} | Kategori: {kategori.capitalize()} ---")
        print(f"Kata terdiri dari {len(kata)} huruf. Nyawa: {nyawa}")

        while nyawa > 0:
            print()
            print(gambar_gantungan(nyawa))
            print("Kata :", tampilkan_kata(kata, tebakan))
            sudah = ", ".join(sorted(tebakan)) if tebakan else "-"
            print(f"Huruf ditebak: {sudah} | Nyawa tersisa: {nyawa}")
            jawaban = input("Tebak 1 huruf, atau tebak seluruh kata: ").strip().lower()

            if not jawaban.isalpha():
                print("Masukkan hanya huruf, tanpa angka atau spasi.")
                continue

            if len(jawaban) == 1:
                if jawaban in tebakan:
                    print(f"Huruf '{jawaban}' sudah ditebak sebelumnya.")
                    continue
                tebakan.add(jawaban)
                if jawaban in kata:
                    print(f"Benar! Huruf '{jawaban}' ada di kata itu.")
                else:
                    nyawa -= 1
                    print(f"Salah. Huruf '{jawaban}' tidak ada. Nyawa tersisa: {nyawa}")
            else:
                if jawaban == kata:
                    tebakan.update(kata)
                else:
                    nyawa -= 1
                    print(f"Salah. Katanya bukan '{jawaban}'. Nyawa tersisa: {nyawa}")

            if all(huruf in tebakan for huruf in kata):
                skor = nyawa * 10 + len(kata) * 5
                skor_total += skor
                print()
                print(f"SELAMAT! Katanya memang '{kata}'.")
                print(f"Skor ronde ini: {skor} (nyawa {nyawa} x 10 + {len(kata)} huruf x 5)")
                print(f"Skor total: {skor_total}")
                break
        else:
            print()
            print(gambar_gantungan(0))
            print(f"Nyawamu habis! Katanya adalah '{kata}'.")
            print(f"Skor total: {skor_total}")

        lagi = input("\nMain lagi? (y/n): ").strip().lower()
        if lagi not in ("y", "ya"):
            print(f"\nTerima kasih sudah bermain! Skor akhirmu: {skor_total}")
            break


if __name__ == "__main__":
    main()
