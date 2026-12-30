# Plan laman interaktif Aspirasi SEDASS 2027

Sumber: `ASPIRASI SEDASS 2027_20261230_203722_0000.pdf` (225 halaman)
Hasil: `index.html`, satu fail sahaja, boleh dibuka terus tanpa pemasangan

## 1. Tujuan

Buku aspirasi ialah rujukan setahun, tetapi maklumat seorang guru berselerak di berpuluh halaman. Laman ini menjawab tiga soalan harian dengan cepat:

1. Apa berlaku di sekolah hari ini dan minggu ini?
2. Apa tugas saya sepanjang 2027?
3. Siapa pegang apa, di mana, dan apa peraturannya?

## 2. Susunan laman

| Bahagian | Kandungan | Muka surat buku | Interaksi |
|---|---|---|---|
| Utama | Minggu semasa, tema, guru bertugas, acara terdekat | 21-33, 84-85 | Dikira ikut tarikh sebenar; seret reben emas untuk memilih minggu |
| Tugas saya | Tugas, tarikh dan perjumpaan seorang guru dalam satu paparan | Semua | Pilih nama daripada senarai A-Z atau foto; pilihan diingati; cetak; eksport kalendar |
| Takwim | Acara setahun, cuti, tarikh hijrah | 17-58 | Tapis ikut bidang, paparan bulan atau senarai, butiran hari |
| Sasaran | 10 matlamat strategik, GPS SPM, kokurikulum, KPI HEM | 5, 88, 103, 119 | Carta dengan petua alat, tukar GPS atau peratus |
| Warga | Carta pengurusan dan direktori 89 guru dan AKP | 60-77 | Cari, tapis, buka profil |
| Unit sekolah | Pentadbiran, Kurikulum, HEM, Kokurikulum, PPKI, Perhubungan | 78-152 | Tab unit, jawatankuasa boleh dibuka, senarai tugas |
| Jadual | Guru bertugas, pencerapan, semakan buku, pengurus projek, pakej mata pelajaran | 84-85, 96-100, 130-131, 145, 151-152 | Tab dan carian dalam jadual |
| Pelan sekolah | Blok A hingga J, bilik dan kelas | 15, 82-83, 129 | Klik bilik, cari bilik, lihat penjaga bilik |
| Panduan | Peraturan am, cuti, piagam, kedatangan murid, carta alir | 6-14, 116, 132, 146-147 | Carian peraturan, langkah carta alir |
| Sekolah kita | Sejarah, lencana, lagu, cogan kata, tinta pengetua, hadis | 1, 4, dan halaman awal | Klik unsur lencana |

Carian global merentas semua bahagian: tekan `/` atau butang Cari.

## 3. Rekaan

- Warna daripada lencana sekolah: biru (ilmu), kuning (kesetiaan), merah (semangat).
- Gambar daripada lukisan cat air dalam buku sendiri: kulit, dataran, taman, pejabat, Peace Coffee House.
- Semua bahagian memakai gaya cat air dan emas: setiap satu ada lukisan sendiri daripada buku, sapuan emas menanda pilihan semasa, basuhan cat air menjadi panel, dan huruf serif sepadan dengan tulisan SEDASS.
- Setiap bidang ada warna tetap di seluruh laman, sentiasa bersama label teks.
- Mod cerah dan gelap ikut tetapan peranti.
- Direka untuk telefon dahulu, kemudian skrin besar.

## 4. Cara data disediakan

1. Jadual diekstrak sel demi sel daripada PDF, bukan ditaip semula.
2. Setiap nama dipadankan kepada seorang warga, walaupun ejaannya berbeza antara halaman.
3. Takwim laman disemak balik dengan setiap sel takwim dalam buku.
4. Percanggahan dalam buku dikekalkan dan ditanda, tidak diteka.

## 5. Data yang sengaja tidak dimasukkan

- Maklumat log masuk sekolah
- Tarikh lahir guru
- Borang peribadi kosong dan halaman catatan

## 6. Fail

| Fail | Guna |
|---|---|
| `index.html` | Laman siap, ini sahaja yang perlu dikongsi |
| `binaan/data.json` | Semua data laman, disunting di sini |
| `binaan/templat.html` | Rangka laman |
| `binaan/gaya.css` | Rupa laman |
| `binaan/fungsi.js` | Fungsi laman |
| `binaan/bina.py` | Gabungkan data, gambar dan templat menjadi `index.html` |
| `binaan/gambar/` | Foto dan lukisan daripada buku. `k_` ialah kepala bahagian, `u_` ialah lukisan unit |
| `SEMAKAN BUKU.md` | Percanggahan dalam buku yang perlu disahkan sekolah (di komputer sahaja) |

## 7. Cara kemas kini

1. Buka `binaan/data.json` dan tukar maklumat yang perlu, contohnya tarikh acara dalam `acara` atau nama dalam `jk`.
2. Dalam folder `binaan`, jalankan `python bina.py`.
3. `index.html` diganti dengan versi baharu.

Untuk melihat laman pada tarikh tertentu, tambah `?tarikh=2027-03-16` di hujung alamatnya.

## 8. Ujian yang telah dibuat

- Semua 259 sel takwim dalam buku ada padanan dalam laman.
- Rujukan nama kepada 89 warga dan rujukan bilik tiada yang putus.
- 28 paparan pada lapan lebar skrin (320 hingga 1900 px): tiada laman yang melimpah ke sisi.
- Halaman tugas semua 89 warga dibuka, dan 775 butang diklik, tanpa ralat.
- 14 tarikh berbeza, termasuk hari sekolah, hujung minggu, cuti dan selepas sesi.
- Kontras teks dalam mod cerah dan gelap, carian, papan kekunci, cetakan dan fail kalendar.
