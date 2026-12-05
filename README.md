# 8-Puzzle Game Solver (Breadth-First Search)

Proyek ini merupakan implementasi permainan **8-Puzzle (3x3)** berbasis web interaktif yang dijalankan di Google Colab menggunakan Python dan algoritma pencarian **Breadth-First Search (BFS)**.

## Spesifikasi & Fitur Utama
* **Algoritma AI:** Menggunakan **Breadth-First Search (BFS)** untuk menjamin ditemukannya jalur penyelesaian terpendek (*optimal shortest path*).
* **Kapasitas Problem Solving:** Secara matematis, 8-Puzzle memiliki total $9! = 362.880$ kemungkinan konfigurasi papan, dan program ini mampu menyelesaikan seluruh **181.440 konfigurasi valid (*solvable states*)** yang memiliki jumlah inversi genap.
* **Jaminan Papan Valid:** Fitur pengacakan papan menggunakan simulasi langkah mundur dari posisi tujuan (*Goal State*), sehingga 100% papan yang dihasilkan pasti dapat diselesaikan.

## Cara Menjalankan
1. Klik file `8puzzle_bfs.ipynb` di repository ini.
2. Klik tombol **Open in Colab** di bagian atas, atau unduh file dan jalankan di Google Colab.
3. Jalankan seluruh sel kode (`Shift + Enter`), lalu mainkan secara manual atau tekan tombol **Selesaikan (BFS)**.
