# Desain: ContactBook

## Perintah
| Perintah | Fungsi | Contoh | Req |
|----------|--------|--------|-----|
| `add <name>, <phone>[, <email>]` | Menambah kontak baru | `add Ani Wijaya, 08123456789, ani@mail.com` | R1, R2 |
| `list` | Menampilkan semua kontak | `list` | R3 |
| `search <word>` | Mencari kontak berdasarkan nama, telepon, atau email | `search ani` | R4 |
| `edit <number> <field> <value>` | Mengubah `name`, `phone`, atau `email` | `edit 1 phone 08999888777` | R5, R2 |
| `edit <number> email -` | Menghapus email sebuah kontak | `edit 1 email -` | R5 |
| `delete <number>` | Menghapus kontak | `delete 1` | R6 |
| `help` | Menampilkan semua perintah | `help` | R8 |
| `exit` | Menyimpan dan menutup aplikasi | `exit` | R7, R8 |


## Aturan Data (R2)
| Data | Aturan |
|------|--------|
| Nama | Tidak boleh kosong |
| Telepon | Spasi dan tanda hubung dibuang dulu (`0812-3456-789` menjadi `08123456789`). Setelah itu harus 8 sampai 15 digit, boleh diawali `+`. Tidak ada dua kontak dengan telepon yang sama. |
| Email | Opsional. Jika diisi, harus berbentuk `sesuatu@sesuatu.sesuatu`. |

## Penyimpanan Data
Kontak disimpan di **file JSON**, `contacts.json`, di folder yang sama dengan `contacts.py`. JSON mudah dibaca dan tipe datanya tetap terjaga. Aplikasi memuat file saat dimulai, dan menyimpannya setelah setiap perubahan (`add`, `edit`, `delete`) serta saat `exit`.

Satu record adalah satu kontak. Kontak tanpa email memiliki teks kosong `""`:
```json
[
  {"name": "Ani Wijaya", "phone": "08123456789", "email": "ani@mail.com"},
  {"name": "Budi", "phone": "08111222333", "email": ""}
]
```
- Jika file belum ada, aplikasi mulai dengan daftar kosong.
- Jika file rusak, aplikasi menampilkan pesan, menyimpan file lama sebagai `contacts.json.bak`, dan mulai dengan daftar kosong.
- Jika file tidak bisa disimpan, aplikasi menampilkan peringatan dan tetap berjalan.

## Pesan Aplikasi
| Situasi | Pesan |
|---------|-------|
| Kontak ditambahkan | `Contact <n> added: <name>` |
| Kontak diubah | `Contact <n> updated: <field> = <value>` atau `Contact <n> updated: email removed` |
| Kontak dihapus | `Contact <n> deleted: <name>` |
| `add` tanpa koma | `Usage: add <name>, <phone>[, <email>]` |
| `edit` dengan bagian yang kurang | `Usage: edit <number> <field> <value>` |
| Nama kosong | `Name cannot be empty` |
| Nomor telepon salah | `Invalid phone number` |
| Telepon dipakai kontak lain | `Phone already exists` |
| Email salah | `Invalid email` |
| Bidang salah pada `edit` | `Field must be name, phone, or email` |
| Belum ada kontak | `No contacts yet` |
| Nomor tidak ada (atau 0, atau terlalu besar) | `Contact not found` |
| Bukan angka | `Please enter a number` |
| Pencarian tanpa kata | `Search word cannot be empty` |
| Pencarian tanpa hasil | `No contacts found` |
| Perintah tidak dikenal | `Unknown command: <command>. Type 'help' to see all commands` |
| Baris kosong | `Please type a command (type 'help' to see all commands)` |
| Keluar | `Bye!` |

## Struktur Kode
Semua kode ada di `src/contacts.py`. Setiap fungsi fitur menerima daftar kontak dan mengembalikan sebuah pesan.

| Fungsi | Tugas | Req |
|--------|-------|-----|
| `add_contact()` | Memeriksa input dan menambah kontak | R1, R2 |
| `list_contacts()` | Membuat teks daftar kontak | R3 |
| `search_contacts()` | Mencari kontak berdasarkan satu kata | R4 |
| `edit_contact()` | Memeriksa input dan mengubah satu bidang | R5, R2 |
| `delete_contact()` | Menghapus kontak | R6 |
| `clean_phone()` | Membuang spasi dan tanda hubung, memeriksa format telepon | R2 |
| `phone_in_use()` | Memeriksa apakah telepon dimiliki kontak lain | R2 |
| `parse_number()` | Memeriksa bahwa input adalah nomor kontak yang valid | R5, R6 |
| `load_contacts()` | Membaca `contacts.json` | R7 |
| `save_contacts()` | Menulis `contacts.json` | R7 |
| `handle_command()` | Membaca satu baris, memanggil fungsi yang tepat, menyimpan jika data berubah | R8 |
| `main()` | Memuat kontak, menjalankan perulangan prompt | R7, R8 |

## Keterlacakan: Dari Kebutuhan sampai Test
| Req | Use case | Perintah | Kode | Test |
|-----|----------|----------|------|------|
| R1 | UC1 | `add` | `add_contact()` | T1-T5 |
| R2 | UC1, UC4 | `add`, `edit` | `clean_phone()`, `phone_in_use()`, `add_contact()`, `edit_contact()` | T6-T15 |
| R3 | UC2 | `list` | `list_contacts()` | T16-T17 |
| R4 | UC3 | `search` | `search_contacts()` | T18-T24 |
| R5 | UC4 | `edit` | `edit_contact()`, `parse_number()` | T25-T38 |
| R6 | UC5 | `delete` | `delete_contact()`, `parse_number()` | T39-T44 |
| R7 | UC1, UC4, UC5, UC7 | (otomatis), `exit` | `load_contacts()`, `save_contacts()` | T45-T50 |
| R8 | UC6, UC7 | `help`, `exit` | `handle_command()`, `main()` | T51-T56 |
