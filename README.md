# Deteksi Gestur Tangan dengan Kamera

Program Python sederhana yang membaca gestur tangan dari kamera lalu menampilkan gambar atau membunyikan beep.

## Cara Kerja

Program memakai webcam dan MediaPipe Hand Landmarker untuk mendeteksi posisi jari. Gestur harus bertahan 5 frame berturut-turut supaya dianggap stabil.

| Gestur | Jari yang terbuka | Aksi |
|---|---|---|
| Peace | Telunjuk dan tengah | Menampilkan `docs/peace.jpeg` selama 2 detik |
| Kepal | Semua jari tertutup | Membunyikan beep (1000 Hz, 0,5 detik) |
| Telunjuk | Hanya telunjuk | Menampilkan `docs/karya.jpeg` selama 2 detik |

Tekan `q` untuk keluar.

## Kebutuhan

- Python 3.10 atau lebih baru
- Webcam
- Windows (karena memakai `winsound` untuk beep)

## Cara Menjalankan

1. Clone repo ini.
   ```bash
   git clone https://github.com/ahsanramdhan/Deteksi-Gestur.git
   cd Deteksi-Gestur
   ```

2. Buat virtual environment dan install library.
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Download file model `hand_landmarker.task` dan taruh di folder utama project.
   Link: https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task

   File ini tidak ikut masuk repo karena ukurannya besar (sekitar 8 MB).

4. Jalankan program.
   ```bash
   python main.py
   ```

## Struktur Folder

```
.
├── main.py                 # Program utama
├── requirements.txt        # Daftar library
├── hand_landmarker.task    # Model (download sendiri, tidak masuk repo)
└── docs/
    ├── peace.jpeg          # Gambar untuk gestur peace
    └── karya.jpeg          # Gambar untuk gestur telunjuk
```

## Catatan

- Di Windows, Smart App Control bisa memblokir `libmediapipe.dll` dengan error `WinError 4551`. Itu karena file dari MediaPipe belum ditandatangani. Solusinya: matikan Smart App Control di Windows Security, atau jalankan di PC lain.
- Gestur hanya dibaca untuk satu tangan.

## Dibuat Dengan

- [OpenCV](https://opencv.org/) untuk kamera dan tampilan
- [MediaPipe](https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker) untuk deteksi tangan
