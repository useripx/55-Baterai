<div align="center">

# 🔋 55 Baterai — Monitor & Pengingat Baterai Laptop

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-blue?style=for-the-badge&logo=python&logoColor=white)
![System](https://img.shields.io/badge/System-psutil-red?style=for-the-badge&logo=windows&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)
![Repo Size](https://img.shields.io/github/repo-size/useripx/55-Baterai?style=for-the-badge&color=blue)
![Version](https://img.shields.io/badge/Version-1.0-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Selesai-brightgreen?style=for-the-badge)
![Semester](https://img.shields.io/badge/Semester-1-blueviolet?style=for-the-badge)

**Aplikasi desktop sederhana berbasis Tkinter untuk memantau kapasitas baterai secara real-time dan memberikan notifikasi pop-up cerdas agar baterai tidak kelebihan daya (*overcharge*).**

*Dibuat oleh Yogi Ario Pratama — NPM: 2313020004 — Proyek Semester 1*

---

</div>

## 📖 Deskripsi

**Proyek 55 (Baterai)** adalah sebuah utilitas perangkat lunak (software utility) ringan yang berfungsi untuk menjaga kesehatan baterai laptop pengguna (*Battery Health*). Aplikasi ini menggunakan modul `psutil` untuk membaca data sensor baterai secara langsung dari sistem operasi. Antarmuka GUI-nya sangat minimalis dan dirancang untuk berjalan berdampingan saat pengguna sedang bekerja, mengingatkan pengguna kapan harus mencabut *charger* untuk mencegah degradasi baterai.

## ✨ Fitur

- 📊 **Real-Time Monitoring** — Memeriksa status persentase dan kondisi pengisian (Mengisi / Tidak Mengisi) secara konstan setiap 5 detik.
- 🔔 **Smart Pop-Up Notifications** — Jika sedang dicas (plugged in), aplikasi akan memunculkan peringatan pop-up di layar (menggunakan `messagebox`) pada ambang batas strategis:
  - **80%**, **90%**, **95%**, dan **100%**.
- 🛡️ **Notification Filter** — Memiliki list `notified_levels` internal untuk memastikan notifikasi pada suatu persentase tertentu tidak muncul berulang-ulang dan mengganggu.
- 🪟 **Minimalist GUI** — Jendela kecil (300x100) berbasis *Tkinter* yang mudah dipindahkan dan tidak memakan banyak tempat di layar.

## 🚀 Cara Menjalankan

### Prasyarat

- **Python 3.x** terinstal pada perangkat berbasis baterai (Laptop/Tablet Windows).
- Instal dependensi yang diperlukan (`psutil`):
  ```bash
  pip install psutil
  ```

### Eksekusi

Jalankan perintah berikut di terminal Anda:
```bash
python b.py
```

*Catatan: Pastikan dijalankan pada perangkat laptop. Menjalankan skrip ini pada PC Desktop tanpa baterai fisik dapat menyebabkan error pada pembacaan sensor `psutil`.*

## 🛠️ Teknologi

| Komponen | Detail |
|----------|--------|
| Bahasa | Python 3.x |
| GUI Framework | `tkinter`, `tkinter.messagebox` |
| System API | `psutil` (Sensor Baterai) |
| Waktu | `time` |

---

## 👤 Author & Kontak

**Yogi Ario Pratama**

Jika Anda memiliki pertanyaan seputar kode ini atau ingin berdiskusi, silakan hubungi saya melalui WhatsApp:
📱 **[Chat via WhatsApp (wa.me/6281358113087)](https://wa.me/6281358113087)**

---

### 💖 Donasi

Dukungan Anda sangat berarti agar saya dapat terus semangat belajar dan mengembangkan proyek-proyek open-source lainnya. Jika berkenan memberikan donasi/apresiasi, Anda dapat menyalurkannya melalui:

💳 **Bank Seabank**

- No Rekening: **901497113744**
- Atas Nama: **Yogi Ario Pratama**

---

<div align="center">

*Proyek Mata Kuliah — Semester 1 — Teknik Informatika UNP*

</div>
