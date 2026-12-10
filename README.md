# Eksplorasi Geometri Kurva Hypocycloid Termodifikasi Menggunakan Operator Modulasi Harmonik

**Tes Akhir Semester (TAS) – Matematika Industri (MR 451)**  
Program Studi Matematika, Fakultas Sains dan Matematika  
Universitas Kristen Satya Wacana (UKSW)  
Dosen Pengampu: Prof. Dr. Hanna Arini Parhusip, M.Sc.nat  

---

## Deskripsi Proyek
Repositori ini berisi kode sumber, aset visual, dan galeri digital interaktif untuk tugas eksplorasi inovasi Matematika Industri pada topik **kurva parametrik hypocycloid termodifikasi**.

### Model Matematika
$$x_{mod}(\theta) = \big(1 + A\cos(n\theta)\big) \left[ (R - r)\cos(\theta) + d\cos\left(\frac{R - r}{r}\theta\right) \right]$$
$$y_{mod}(\theta) = \big(1 + A\cos(n\theta)\big) \left[ (R - r)\sin(\theta) - d\sin\left(\frac{R - r}{r}\theta\right) \right]$$

---

## Struktur Repositori
* `eksplorasi_hypocycloid.py` — Skrip utama Python untuk menghasilkan visualisasi kurva bergradasi dan efek *neon glow*.
* `preview_hypocycloid_artistik.png` — Hasil render resolusi tinggi (1 bentuk dasar + 3 variasi modifikasi).
* `index.html` — Galeri digital & simulator interaktif berbasis web (siap di-hosting via **GitHub Pages**).
* `requirements.txt` — Daftar pustaka Python yang diperlukan (`numpy`, `matplotlib`).

---

## Cara Menjalankan Kode Python
1. Instal dependensi:
   ```bash
   pip install -r requirements.txt
   ```
2. Jalankan program:
   ```bash
   python eksplorasi_hypocycloid.py
   ```

## Cara Mengaktifkan Tautan Galeri Digital (GitHub Pages)
1. Buat repositori baru di GitHub (misal: `tas-matematika-industri-mr451`) dan unggah seluruh isi folder ini.
2. Buka menu **Settings** > **Pages**.
3. Pada bagian **Branch**, pilih `main` dan folder `/ (root)`, lalu klik **Save**.
4. Tunggu sekitar 1 menit, tautan galeri digital Anda (`https://<username>.github.io/tas-matematika-industri-mr451/`) akan aktif dan siap dicantumkan pada laporan TAS.
