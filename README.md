# ContactBook

Buku kontak sederhana untuk terminal. Tambah kontak dengan nomor telepon dan email, cari, ubah, dan hapus. Aplikasi memeriksa nomor telepon dan email, dan kontak kamu disimpan di file, sehingga tetap ada saat aplikasi dibuka lagi.

## Anggota
- Elba Galuh H (NRP: 5025251025)
- Zainab Ammar Zahra (NRP: 5025251172)

Proyek Akhir, Software Engineering Lab, Departemen Informatika, ITS.

## Cara Menjalankan
Membutuhkan Python 3.10 atau lebih baru. Tidak perlu library tambahan.

```
python src/contacts.py
```
(Di beberapa sistem pakai `python3`, bukan `python`.)

## Perintah
| Perintah | Fungsi |
|----------|--------|
| `add <name>, <phone>[, <email>]` | Menambah kontak baru (email boleh dikosongkan) |
| `list` | Menampilkan semua kontak |
| `search <word>` | Mencari kontak berdasarkan nama, telepon, atau email |
| `edit <number> <field> <value>` | Mengubah `name`, `phone`, atau `email` sebuah kontak |
| `edit <number> email -` | Menghapus email sebuah kontak |
| `delete <number>` | Menghapus kontak |
| `help` | Menampilkan semua perintah |
| `exit` | Menyimpan dan menutup aplikasi |

Nomor telepon terdiri dari 8 sampai 15 digit, boleh diawali `+`. Spasi dan tanda hubung diperbolehkan (`0812-3456-789`). Pesan dari aplikasi memakai bahasa Inggris.

## Contoh
```
> add Ani Wijaya, 0812-3456-789, ani@mail.com
Contact 1 added: Ani Wijaya
> add Budi, 08111222333
Contact 2 added: Budi
> list
1. Ani Wijaya | 08123456789 | ani@mail.com
2. Budi | 08111222333
> search budi
2. Budi | 08111222333
> edit 2 email budi@mail.com
Contact 2 updated: email = budi@mail.com
> add Citra, 1234
Invalid phone number
> delete 9
Contact not found
> exit
Bye!
```

## Di Mana Kontak Disimpan?
Di `src/contacts.json`. Hapus file ini kalau ingin mulai lagi dengan daftar kosong.

## Menjalankan Test
```
python tests/run_tests.py
```
Skrip ini menjalankan semua test case dari `docs/05_testing.md` ke aplikasi yang asli dan mencetak tabel hasilnya.

## Dokumen Proyek
| Langkah | File |
|---------|------|
| 1. Rencana | `docs/01_plan.md` |
| 2. Kebutuhan | `docs/02_requirements.md` |
| 3. Use case | `docs/03_use_case/` |
| 4. Desain | `docs/04_design.md` |
| 5. Kode | `src/contacts.py` |
| 6. Pengujian | `docs/05_testing.md` |
| Presentasi | `docs/slides.pdf` |