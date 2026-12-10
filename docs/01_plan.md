# Rencana Proyek: ContactBook

## Aplikasi, Masalah, dan Pengguna

- **Nama aplikasi:** ContactBook
- **Masalah:** Mahasiswa sering berinteraksi dengan banyak orang, seperti teman, anggota kelompok, dan dosen, sehingga memiliki cukup banyak kontak yang perlu dikelola. Kontak yang tersimpan di berbagai tempat dapat menyulitkan pengguna saat mencari informasi tertentu. Selain itu, pengguna mungkin kesulitan memperbarui informasi kontak atau menemukan kontak yang tersimpan lebih dari satu kali.
- **Pengguna:** Mahasiswa yang menggunakan laptop dan terbiasa mengoperasikan terminal.
- **Solusi:** ContactBook merupakan aplikasi pengelolaan kontak berbasis terminal. Pengguna dapat menambah, melihat, mencari, mengubah, dan menghapus kontak. Aplikasi juga menyediakan validasi nomor telepon dan email serta penyimpanan menggunakan file JSON agar data kontak tetap tersimpan meskipun aplikasi ditutup.
- **Bahasa dan alat:** Python untuk pengembangan aplikasi, JSON untuk penyimpanan data, dan GitHub untuk pengelolaan repositori.

## Metode SDLC
**Waterfall.** Fitur-fitur yang dikembangkan relatif kecil dan sudah jelas sejak awal, yaitu tambah, lihat, cari, ubah, dan hapus. Kami memilih metode Waterfall karena waktu pengerjaan yang terbatas, sehingga proses pengembangan perlu dilakukan secara terstruktur dan berurutan. Setiap tahap diselesaikan terlebih dahulu sebelum melanjutkan ke tahap berikutnya. Dengan metode ini, pengerjaan menjadi lebih terarah dan waktu yang tersedia dapat dimanfaatkan secara efektif. Tahap akhir difokuskan pada pengujian, perbaikan bug, dan persiapan presentasi.

## Anggota dan Tugas
| Anggota | Tugas |
|---|---|
| Elba Galuh H | Requirements, Design, Testing |
| Zainab Ammar Zahra | Use Case, Code, Testing |

Kedua anggota bekerja sama dalam menyusun Plan dan PPT presentasi. Pengujian juga dilakukan bersama untuk memastikan seluruh fitur berjalan dengan baik.

## Jadwal Pengerjaan

| Tanggal | Tahapan | Aktivitas | Hasil |
|---------|---------|-----------|-------|
| Rabu, 9 Desember 2026 | Perencanaan dan Analisis Kebutuhan | Menentukan aplikasi yang akan dikembangkan, menyusun rencana proyek, mengidentifikasi kebutuhan sistem, dan menentukan use case. | `01_plan.md`, `02_requirements.md`, `03_use_case/` |
| Kamis, 10 Desember 2026 | Perancangan Sistem | Merancang perintah, aturan pengelolaan data, format pesan, format penyimpanan data, dan struktur kode program. | `04_design.md` |
| Jumat, 11 Desember 2026 | Implementasi | Mengembangkan fitur utama aplikasi, meliputi penambahan, penampilan, pencarian, pengubahan, dan penghapusan data. | `.gitignore`, `src/contacts.py` |
| Sabtu, 12 Desember 2026 | Integrasi dan Penyelesaian Implementasi | Mengintegrasikan seluruh fitur, memeriksa validasi input, serta menyusun dokumentasi penggunaan aplikasi. | `src/contacts.py`, `README.md` |
| Minggu, 13 Desember 2026 | Pengujian dan Persiapan Presentasi | Menyusun dan menjalankan pengujian, memperbaiki kesalahan yang ditemukan, serta menyiapkan materi presentasi proyek. | `tests/run_tests.py`, `05_testing.md`, `slides.pdf` |


