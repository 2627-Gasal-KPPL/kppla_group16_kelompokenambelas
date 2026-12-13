# Pengujian: ContactBook

Cara pengujian: kami menjalankan aplikasi yang asli (`python src/contacts.py`), mengetik input pada kolom **Input**, lalu membandingkan output asli dengan output yang diharapkan. Setiap kebutuhan (R1-R8) punya beberapa test. Kami juga menguji input salah dan kasus tepi (input kosong, nomor telepon terlalu pendek dan terlalu panjang, telepon ganda, nomor 0, huruf sebagai pengganti angka, file rusak, file yang tidak bisa disimpan).

Semua test bisa dijalankan ulang dengan satu perintah: `python tests/run_tests.py`. Skrip itu menjalankan aplikasi untuk setiap test dengan file data yang baru, sehingga satu test tidak memengaruhi test lain.

- **Tanggal:** 2026-12-13
- **Python:** 3.15.0
- **Kondisi awal tiap test:** skrip mulai dari daftar kosong atau dari contoh kontak seperti "Ani Wijaya", "Budi", dan "Citra Dewi" (lihat `tests/run_tests.py`).


## Test Case (Run 1)
| ID | Req | Input | Expected result | Actual result | Result |
|----|-----|-------|-----------------|---------------|--------|
| T1 | R1 | Empty: add Ani Wijaya, 08123456789 | Contact 1 added: Ani Wijaya | Contact 1 added: Ani Wijaya | Pass |
| T2 | R1 | Ani Wijaya: add Budi, 08111222333, budi@mail.com | Contact 2 added: Budi | Contact 2 added: Budi | Pass |
| T3 | R1 | Empty: add | Usage: add &lt;name&gt;, &lt;phone&gt;[, &lt;email&gt;] | Usage: add &lt;name&gt;, &lt;phone&gt;[, &lt;email&gt;] | Pass |
| T4 | R1 | Empty: add Ani | Usage: add &lt;name&gt;, &lt;phone&gt;[, &lt;email&gt;] | Usage: add &lt;name&gt;, &lt;phone&gt;[, &lt;email&gt;] | Pass |
| T5 | R1 | Empty: add , 08123456789 | Name cannot be empty | Name cannot be empty | Pass |
| T6 | R2 | Empty: add Ani, 1234 | Invalid phone number | Invalid phone number | Pass |
| T7 | R2 | Empty: add Ani, 08123abc | Invalid phone number | Invalid phone number | Pass |
| T8 | R2 | Empty: add Ani, | Invalid phone number | Invalid phone number | Pass |
| T9 | R2 | Empty: add Ani, 1234567890123456 | Invalid phone number | Invalid phone number | Pass |
| T10 | R2 | Empty: add Ani, 0812-3456-789; list | 1. Ani \| 08123456789 \| - | 1. Ani \| 08123456789 \| - | Pass |
| T11 | R2 | Empty: add Ani, +628123456789 | Contact 1 added: Ani | Contact 1 added: Ani | Pass |
| T12 | R2 | Ani Wijaya: add Budi, 08123456789 | Phone already exists | Phone already exists | Pass |
| T13 | R2 | Empty: add Ani, 08123456789, ani.com | Invalid email | Invalid email | Pass |
| T14 | R2 | Empty: add Ani, 08123456789, ani@mail | Invalid email | Invalid email | Pass |
| T15 | R2 | Ani Wijaya: add Budi, 0812 3456 789 | Phone already exists | Phone already exists | Pass |
| T16 | R3 | Ani Wijaya, Budi: list | 1. Ani Wijaya \| 08123456789 \| ani@mail.com<br>2. Budi \| 08111222333 \| - | 1. Ani Wijaya \| 08123456789 \| ani@mail.com<br>2. Budi \| 08111222333 \| - | Pass |
| T17 | R3 | Empty: list | No contacts yet | No contacts yet | Pass |
| T18 | R4 | Ani Wijaya, Budi, Citra Dewi: search ani | 1. Ani Wijaya \| 08123456789 \| ani@mail.com | 1. Ani Wijaya \| 08123456789 \| ani@mail.com | Pass |
| T19 | R4 | Ani Wijaya, Budi, Citra Dewi: search ANI | 1. Ani Wijaya \| 08123456789 \| ani@mail.com | 1. Ani Wijaya \| 08123456789 \| ani@mail.com | Pass |
| T20 | R4 | Ani Wijaya, Budi, Citra Dewi: search 0811 | 2. Budi \| 08111222333 \| - | 2. Budi \| 08111222333 \| - | Pass |
| T21 | R4 | Ani Wijaya, Budi, Citra Dewi: search campus | 3. Citra Dewi \| +628777666555 \| citra@campus.ac.id | 3. Citra Dewi \| +628777666555 \| citra@campus.ac.id | Pass |
| T22 | R4 | Ani Wijaya, Budi, Citra Dewi: search i | 1. Ani Wijaya \| 08123456789 \| ani@mail.com<br>2. Budi \| 08111222333 \| -<br>3. Citra Dewi \| +628777666555 \| citra@campus.ac.id | 1. Ani Wijaya \| 08123456789 \| ani@mail.com<br>2. Budi \| 08111222333 \| -<br>3. Citra Dewi \| +628777666555 \| citra@campus.ac.id | Pass |
| T23 | R4 | Ani Wijaya, Budi, Citra Dewi: search xyz | No contacts found | No contacts found | Pass |
| T24 | R4 | Ani Wijaya, Budi, Citra Dewi: search | Search word cannot be empty | Search word cannot be empty | Pass |
| T25 | R5 | Ani Wijaya, Budi: edit 1 name Ani Putri | Contact 1 updated: name = Ani Putri | Contact 1 updated: name = Ani Putri | Pass |
| T26 | R5 | Ani Wijaya, Budi: edit 2 phone 08999888777 | Contact 2 updated: phone = 08999888777 | Contact 2 updated: phone = 08999888777 | Pass |
| T27 | R5 | Ani Wijaya, Budi: edit 2 email budi@new.com | Contact 2 updated: email = budi@new.com | Contact 2 updated: email = budi@new.com | Pass |
| T28 | R5 | Ani Wijaya, Budi: edit 1 email - | Contact 1 updated: email removed | Contact 1 updated: email removed | Pass |
| T29 | R5 | Ani Wijaya, Budi: edit 1 phone 08123456789 | Contact 1 updated: phone = 08123456789 | Contact 1 updated: phone = 08123456789 | Pass |
| T30 | R5 | Ani Wijaya, Budi: edit 1 phone abc | Invalid phone number | Invalid phone number | Pass |
| T31 | R5 | Ani Wijaya, Budi: edit 1 phone 08111222333 | Phone already exists | Phone already exists | Pass |
| T32 | R5 | Ani Wijaya, Budi: edit 1 email wrong | Invalid email | Invalid email | Pass |
| T33 | R5 | Ani Wijaya, Budi: edit 1 address Jl. Mawar | Field must be name, phone, or email | Field must be name, phone, or email | Pass |
| T34 | R5 | Ani Wijaya, Budi: edit 1 name | Usage: edit &lt;number&gt; &lt;field&gt; &lt;value&gt; | Usage: edit &lt;number&gt; &lt;field&gt; &lt;value&gt; | Pass |
| T35 | R5 | Ani Wijaya, Budi: edit | Usage: edit &lt;number&gt; &lt;field&gt; &lt;value&gt; | Usage: edit &lt;number&gt; &lt;field&gt; &lt;value&gt; | Pass |
| T36 | R5 | Ani Wijaya, Budi: edit 99 name X | Contact not found | Contact not found | Pass |
| T37 | R5 | Ani Wijaya, Budi: edit abc name X | Please enter a number | Please enter a number | Pass |
| T38 | R5 | Ani Wijaya, Budi: edit 1 name Ani Putri; list | 1. Ani Putri \| 08123456789 \| ani@mail.com<br>2. Budi \| 08111222333 \| - | 1. Ani Putri \| 08123456789 \| ani@mail.com<br>2. Budi \| 08111222333 \| - | Pass |
| T39 | R6 | Ani Wijaya, Budi: delete 1 | Contact 1 deleted: Ani Wijaya | Contact 1 deleted: Ani Wijaya | Pass |
| T40 | R6 | Ani Wijaya, Budi: delete 1; list | 1. Budi \| 08111222333 \| - | 1. Budi \| 08111222333 \| - | Pass |
| T41 | R6 | Ani Wijaya, Budi: delete 99 | Contact not found | Contact not found | Pass |
| T42 | R6 | Ani Wijaya, Budi: delete 0 | Contact not found | Contact not found | Pass |
| T43 | R6 | Ani Wijaya, Budi: delete abc | Please enter a number | Please enter a number | Pass |
| T44 | R6 | Ani Wijaya, Budi: delete | Please enter a number | Please enter a number | Pass |
| T45 | R7 | Empty: add Ani Wijaya, 08123456789; exit -&gt; restart -&gt; list | 1. Ani Wijaya \| 08123456789 \| - | 1. Ani Wijaya \| 08123456789 \| - | Pass |
| T46 | R7 | Ani Wijaya, Budi: edit 1 name Ani Putri; exit -&gt; restart -&gt; list | 1. Ani Putri \| 08123456789 \| ani@mail.com<br>2. Budi \| 08111222333 \| - | 1. Ani Putri \| 08123456789 \| ani@mail.com<br>2. Budi \| 08111222333 \| - | Pass |
| T47 | R7 | Ani Wijaya, Budi: delete 1; exit -&gt; restart -&gt; list | 1. Budi \| 08111222333 \| - | 1. Budi \| 08111222333 \| - | Pass |
| T48 | R7 | Empty: add Ani, 08123456789 -&gt; restart -&gt; list (EOF without exit) | 1. Ani \| 08123456789 \| - | 1. Ani \| 08123456789 \| - | Pass |
| T49 | R7 | Corrupt JSON: list | Warning: invalid contacts file; backed up to contacts.json.bak. Starting with an empty list.<br>No contacts yet | Warning: invalid contacts file; backed up to contacts.json.bak. Starting with an empty list.<br>No contacts yet | Pass |
| T50 | R7 | Missing data folder: add Ani, 08123456789; list | Contact 1 added: Ani<br>Warning: could not save contacts to file<br>1. Ani \| 08123456789 \| - | Contact 1 added: Ani<br>Warning: could not save contacts to file<br>1. Ani \| 08123456789 \| - | Pass |
| T51 | R8 | Empty: help | All 7 commands and examples for add, search, edit, and delete | All 7 commands and examples for add, search, edit, and delete | Pass |
| T52 | R8 | Empty: foo | Unknown command: foo. Type 'help' to see all commands | Unknown command: foo. Type 'help' to see all commands | Pass |
| T53 | R8 | Empty: (empty input) | Please type a command (type 'help' to see all commands) | Please type a command (type 'help' to see all commands) | Pass |
| T54 | R8 | Ani Wijaya: LIST | 1. Ani Wijaya \| 08123456789 \| ani@mail.com | 1. Ani Wijaya \| 08123456789 \| ani@mail.com | Pass |
| T55 | R8 | Empty: exit | Bye! | Bye! | Pass |
| T56 | R8 | Empty: add Ani, 08123456789 (EOF without exit) | Bye! | Bye! | Pass |

## Ringkasan
56 test case. Run 1: 56 lulus, 0 gagal. Aplikasi tidak pernah error (crash) pada input salah apa pun.

