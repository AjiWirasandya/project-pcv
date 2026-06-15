# Hand Weapon Mini Game

## Deskripsi Project

Hand Weapon Mini Game adalah permainan sederhana berbasis Computer Vision yang dikembangkan menggunakan Python dan OpenCV. Pada permainan ini, tangan pengguna dideteksi secara real-time menggunakan webcam dan teknik segmentasi warna kulit (Skin Color Detection) pada ruang warna HSV.

Tangan yang terdeteksi akan berfungsi sebagai senjata (weapon) yang dapat digunakan untuk menghancurkan objek target (buah) melalui gerakan swipe atau slash. Setiap objek yang berhasil dihancurkan akan menambah skor pemain.

Project ini dikembangkan untuk memenuhi tugas mata kuliah Pengolahan Citra Digital (PCV) dengan menerapkan konsep dasar Computer Vision, Image Processing, Gesture Recognition, dan Game Interaction tanpa menggunakan game engine maupun framework game.

---

## Fitur Utama

* Deteksi tangan menggunakan webcam secara real-time.
* Segmentasi warna kulit menggunakan HSV Color Space.
* Implementasi operasi morfologi secara manual menggunakan NumPy.
* Deteksi gesture swipe (gerakan tebasan).
* Visualisasi weapon yang mengikuti posisi tangan.
* Sistem skor (score system).
* Objek target (buah) yang bergerak dan dapat dihancurkan.
* Tampilan game real-time menggunakan OpenCV.

---

## Teknologi yang Digunakan

* Python 3.x
* OpenCV
* NumPy

---

## Cara Kerja Program

### 1. Akuisisi Video

Program mengambil frame video secara real-time menggunakan webcam melalui OpenCV.

### 2. Deteksi Warna Kulit

Frame dikonversi dari format BGR ke HSV kemudian dilakukan segmentasi warna kulit menggunakan threshold HSV.

### 3. Morphological Processing

Mask hasil segmentasi diproses menggunakan operasi morfologi sederhana untuk mengurangi noise.

### 4. Hand Tracking

Contour terbesar pada mask diasumsikan sebagai tangan pengguna. Titik pusat tangan dihitung menggunakan metode image moments.

### 5. Gesture Recognition

Posisi tangan beberapa frame terakhir disimpan dan digunakan untuk menghitung kecepatan gerakan. Jika kecepatan melebihi nilai threshold tertentu maka dianggap sebagai gesture slash.

### 6. Collision Detection

Ketika gesture slash aktif dan posisi senjata mengenai objek buah, maka objek dianggap berhasil dihancurkan dan skor bertambah.

---

## Struktur Folder

```text
Project/
│
├── Demo.mp4
├── game.py
└── README.md
```

---

## Cara Menjalankan Program

### Install Dependency

```bash
pip install opencv-python numpy
```

### Jalankan Program

```bash
python game.py
```

atau

```bash
py game.py
```

---

## Kontrol

| Tombol | Fungsi           |
| ------ | ---------------- |
| ESC    | Keluar dari game |

---

## Implementasi Requirement Tugas

| Requirement             | Implementasi                              |
| ----------------------- | ----------------------------------------- |
| Webcam Input            | cv2.VideoCapture()                        |
| OpenCV I/O              | cv2.VideoCapture(), cv2.imshow()          |
| HSV Skin Detection      | cv2.cvtColor() + cv2.inRange()            |
| Manipulasi Piksel NumPy | Operasi pada mask citra                   |
| Morphology Manual       | Opening menggunakan NumPy                 |
| Weapon Overlay          | Weapon mengikuti posisi tangan            |
| Gesture Detection       | Swipe/Slash Detection                     |
| Second Object           | Buah sebagai target                       |
| Scoring System          | Penambahan skor saat target terkena slash |
| Publikasi GitHub        | Repository GitHub                         |

---

## Hasil

Game berhasil mendeteksi tangan secara real-time menggunakan webcam dan memungkinkan pemain menghancurkan objek target menggunakan gerakan tangan sebagai senjata virtual.

---

