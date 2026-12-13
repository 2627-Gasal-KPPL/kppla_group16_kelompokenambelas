# Use Case: ContactBook

![Diagram use case](use_case_diagram.png)

Aktor: **Pengguna**

Setiap perintah diketik dalam satu baris. Bagian data dipisah koma, contoh
`add Ani Wijaya, 08123456789, ani@mail.com`.

## UC1: Tambah Kontak
- **Aktor:** Pengguna
- **Requirement:** R1, R2, R7
- **Langkah utama:**
  1. Pengguna mengetik `add <name>, <phone>[, <email>]` (email boleh dikosongkan)
  2. Aplikasi membuang spasi dan tanda hubung dari telepon, lalu memeriksa data
  3. Aplikasi menyimpan kontak baru ke `contacts.json`
  4. Aplikasi menampilkan `Contact <n> added: <name>`
- **Input salah:**
  - Tidak ada koma (misalnya hanya `add`) -> `Usage: add <name>, <phone>[, <email>]`
  - Nama kosong -> `Name cannot be empty`
  - Telepon bukan 8-15 digit (boleh diawali +) -> `Invalid phone number`
  - Telepon sudah dimiliki kontak lain -> `Phone already exists`
  - Email tidak berbentuk sesuatu@sesuatu.sesuatu -> `Invalid email`

## UC2: Lihat Daftar Kontak
- **Aktor:** Pengguna
- **Requirement:** R3
- **Langkah utama:**
  1. Pengguna mengetik `list`
  2. Aplikasi menampilkan semua kontak lengkap dengan nomor urut
- **Kasus khusus:**
  - Belum ada kontak -> `No contacts yet`

## UC3: Cari Kontak
- **Aktor:** Pengguna
- **Requirement:** R4
- **Langkah utama:**
  1. Pengguna mengetik `search <word>`
  2. Aplikasi mencari kata itu di nama, telepon, dan email
  3. Aplikasi menampilkan kontak yang cocok
- **Input salah:**
  - Kata kosong -> `Search word cannot be empty`
  - Tidak ada yang cocok -> `No contacts found`

## UC4: Ubah Kontak
- **Aktor:** Pengguna
- **Requirement:** R5, R2, R7
- **Langkah utama:**
  1. Pengguna mengetik `edit <number> <field> <value>`, dengan field `name`, `phone`, atau `email`
     (contoh `edit 1 phone 08999888777`)
  2. Aplikasi memeriksa nomor, field, dan nilai baru dengan aturan yang sama seperti UC1
  3. Aplikasi menyimpan perubahan
  4. Aplikasi menampilkan `Contact <n> updated: <field> = <value>`
- **Alur alternatif (hapus email):**
  - Pengguna mengetik `edit <number> email -` -> `Contact <n> updated: email removed`
- **Input salah:**
  - Bagian perintah kurang -> `Usage: edit <number> <field> <value>`
  - Nomor bukan angka -> `Please enter a number`
  - Nomor tidak ada (atau 0, atau terlalu besar) -> `Contact not found`
  - Field bukan name, phone, atau email -> `Field must be name, phone, or email`
  - Telepon baru tidak valid -> `Invalid phone number`
  - Telepon baru sudah dimiliki kontak lain -> `Phone already exists`
  - Email baru tidak valid -> `Invalid email`

## UC5: Hapus Kontak
- **Aktor:** Pengguna
- **Requirement:** R6, R7
- **Langkah utama:**
  1. Pengguna mengetik `delete <number>`
  2. Aplikasi menghapus kontak itu dan menyimpan perubahan
  3. Aplikasi menampilkan `Contact <n> deleted: <name>`
- **Input salah:**
  - Nomor kosong atau bukan angka -> `Please enter a number`
  - Nomor tidak ada (atau 0, atau terlalu besar) -> `Contact not found`

## UC6: Lihat Bantuan
- **Aktor:** Pengguna
- **Requirement:** R8
- **Langkah utama:**
  1. Pengguna mengetik `help`
  2. Aplikasi menampilkan semua perintah beserta contoh penggunaan untuk perintah yang membutuhkan argumen
- **Input salah:**
  - Perintah tidak dikenal (misalnya `hello`) -> `Unknown command: hello. Type 'help' to see all commands`
  - Baris kosong -> `Please type a command (type 'help' to see all commands)`

## UC7: Tutup Aplikasi
- **Aktor:** Pengguna
- **Requirement:** R7, R8
- **Langkah utama:**
  1. Pengguna mengetik `exit`
  2. Aplikasi menyimpan semua kontak ke `contacts.json`
  3. Aplikasi menampilkan `Bye!` lalu menutup
- **Kasus khusus:**
  - Pengguna menutup aplikasi melalui EOF (Ctrl+D pada Linux/macOS atau Ctrl+Z kemudian Enter pada Windows), atau Ctrl+C saat memasukkan perintah -> aplikasi tetap menyimpan kontak, menampilkan `Bye!`, lalu menutup
  - File tidak bisa disimpan -> aplikasi menampilkan `Warning: could not save contacts to file`, lalu `Bye!` dan menutup (penyimpanan tidak diulang)

## Hubungan Use Case dan Requirement

| Use Case | Requirement |
|----------|-------------|
| UC1 Tambah Kontak | R1, R2, R7 |
| UC2 Lihat Daftar Kontak | R3 |
| UC3 Cari Kontak | R4 |
| UC4 Ubah Kontak | R5, R2, R7 |
| UC5 Hapus Kontak | R6, R7 |
| UC6 Lihat Bantuan | R8 |
| UC7 Tutup Aplikasi | R7, R8 |