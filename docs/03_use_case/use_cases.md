# Use Case: ContactBook

![Diagram use case](use_case_diagram.png)

Aktor: **Pengguna**

Format perintah: field dipisah tanda `|`, contoh
`add Budi Santoso | 08123456789 | budi@email.com`.

## UC1: Tambah Kontak
- **Aktor:** Pengguna
- **Requirement:** R1, R2, R7
- **Langkah utama:**
  1. Pengguna mengetik `add <nama> | <nomor> | <email>` (email boleh dikosongkan)
  2. Aplikasi memeriksa data
  3. Aplikasi menyimpan kontak baru ke `contacts.json`
  4. Aplikasi menampilkan "Kontak <n> ditambahkan: <nama>"
- **Input salah:**
  - Format kurang lengkap (misalnya hanya `add`) -> "Format: add <nama> | <nomor> | <email>"
  - Nama kosong -> "Nama tidak boleh kosong"
  - Nomor bukan 8-15 digit (boleh diawali +) -> "Nomor telepon harus 8-15 digit"
  - Nomor sudah dimiliki kontak lain -> "Nomor telepon sudah terdaftar"
  - Email tidak berbentuk nama@domain.ext -> "Format email tidak valid"

## UC2: Lihat Daftar Kontak
- **Aktor:** Pengguna
- **Requirement:** R3, R7
- **Langkah utama:**
  1. Pengguna mengetik `list`
  2. Aplikasi membaca semua kontak
  3. Aplikasi menampilkan kontak lengkap dengan nomor urut
- **Kasus khusus:**
  - Belum ada kontak -> "Belum ada kontak"

## UC3: Cari Kontak
- **Aktor:** Pengguna
- **Requirement:** R4
- **Langkah utama:**
  1. Pengguna mengetik `search <kata>`
  2. Aplikasi mencari kata itu di nama, nomor telepon, dan email
  3. Aplikasi menampilkan kontak yang cocok
- **Input salah:**
  - Kata kosong -> "Masukkan kata yang dicari"
  - Tidak ada yang cocok -> "Kontak tidak ditemukan"

## UC4: Ubah Kontak
- **Aktor:** Pengguna
- **Requirement:** R5, R2, R7
- **Langkah utama:**
  1. Pengguna mengetik `edit <nomor urut> | <nama> | <nomor> | <email>`
     (field yang dikosongkan tidak diubah)
  2. Aplikasi memeriksa data baru
  3. Aplikasi menyimpan perubahan
  4. Aplikasi menampilkan "Kontak <n> diubah"
- **Input salah:**
  - Nomor urut bukan angka -> "Masukkan nomor urut berupa angka"
  - Nomor urut tidak ada -> "Kontak tidak ditemukan"
  - Nomor telepon atau email baru tidak valid -> pesan yang sama seperti UC1
  - Nomor telepon baru sudah dimiliki kontak lain -> "Nomor telepon sudah terdaftar"

## UC5: Hapus Kontak
- **Aktor:** Pengguna
- **Requirement:** R6, R7
- **Langkah utama:**
  1. Pengguna mengetik `delete <nomor urut>`
  2. Aplikasi menghapus kontak itu dan menyimpan perubahan
  3. Aplikasi menampilkan "Kontak <n> dihapus"
- **Input salah:**
  - Nomor urut bukan angka -> "Masukkan nomor urut berupa angka"
  - Nomor urut tidak ada -> "Kontak tidak ditemukan"

## UC6: Lihat Bantuan
- **Aktor:** Pengguna
- **Requirement:** R8
- **Langkah utama:**
  1. Pengguna mengetik `help`
  2. Aplikasi menampilkan daftar semua perintah beserta contohnya
- **Input salah:**
  - Perintah tidak dikenal (misalnya `hello`) -> "Perintah tidak dikenal. Ketik help untuk melihat daftar perintah"

## UC7: Tutup Aplikasi
- **Aktor:** Pengguna
- **Requirement:** R7
- **Langkah utama:**
  1. Pengguna mengetik `exit`
  2. Aplikasi mencoba menyimpan semua kontak ke `contacts.json`
  3. Aplikasi menampilkan "Sampai jumpa!" lalu menutup
- **Kasus khusus:**
  - Pengguna menutup dengan Ctrl+D tanpa mengetik `exit` -> aplikasi tetap menyimpan kontak, menampilkan "Sampai jumpa!", lalu menutup
  - File tidak bisa disimpan -> aplikasi menampilkan "Peringatan: kontak gagal disimpan ke file", lalu "Sampai jumpa!" dan menutup (aplikasi tidak mengulang penyimpanan)

## Hubungan Use Case dan Requirement

| Use Case | Requirement |
|----------|-------------|
| UC1 Tambah Kontak | R1, R2, R7 |
| UC2 Lihat Daftar Kontak | R3, R7 |
| UC3 Cari Kontak | R4 |
| UC4 Ubah Kontak | R5, R2, R7 |
| UC5 Hapus Kontak | R6, R7 |
| UC6 Lihat Bantuan | R8 |
| UC7 Tutup Aplikasi | R7 |