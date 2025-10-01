Flask adalah framework Python yang ringan dan fleksibel untuk membangun aplikasi web.
Dalam tugas ini, Flask digunakan untuk membuat aplikasi CRUD (Create, Read, Update, Delete) dengan basis data MySQL.
Proyek ini menampilkan implementasi sederhana tabel products, yang mencakup operasi: Menambah produk, Membaca daftar produk, Memperbarui produk, Menghapus produk

*Implementasi CRUD
Create (C): Menambahkan data produk baru ke database.
Read (R): Menampilkan semua data produk dari tabel MySQL.
Update (U): Mengubah informasi produk yang sudah ada.
Delete (D): Menghapus produk berdasarkan ID.

*Analisis Performa
Kecepatan Eksekusi
Flask cukup cepat untuk aplikasi berskala kecil hingga menengah. Response CRUD rata-rata berjalan dalam waktu singkat (di bawah 200 ms pada local testing).
Penggunaan Resource
Konsumsi memori relatif ringan karena Flask bersifat minimalis dan tidak membawa banyak library bawaan.
Kelebihan :Ringan dan mudah dipelajari, Dokumentasi lengkap, Komunitas luas, Cocok untuk prototyping dan pembelajaran
Kekurangan: Single-threaded, kurang cocok untuk high-concurrency apps, Harus banyak menambahkan library eksternal untuk fitur tambahan
*Kesimpulan
Flask adalah framework yang sederhana, cepat, dan efektif untuk membangun aplikasi CRUD berbasis MySQL. 
Framework ini sangat cocok untuk pembelajaran dan proyek kecil-menengah, namun untuk skala enterprise dengan trafik tinggi, framework lain seperti NodeJS atau Go lebih unggul dalam hal performa.
