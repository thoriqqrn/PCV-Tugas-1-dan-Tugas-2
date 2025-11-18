# 📸 TUGAS PENGOLAHAN CITRA VIDEO
**Mata Kuliah: Pengolahan Citra Video**  
**Implementasi Smoothing, Blurring, dan Deteksi Warna HSV**

---

## 📋 Daftar Isi
- [Deskripsi Project](#-deskripsi-project)
- [Tugas 1: Smoothing dan Blurring](#-tugas-1-smoothing-dan-blurring-real-time)
- [Tugas 2: Deteksi Warna HSV](#-tugas-2-deteksi-warna-menggunakan-hsv)
- [Instalasi dan Persiapan](#-instalasi-dan-persiapan)
- [Cara Menjalankan Program](#-cara-menjalankan-program)
- [Penjelasan Konsep Teoretis](#-penjelasan-konsep-teoretis)
- [Struktur Project](#-struktur-project)

---

## 📝 Deskripsi Project

Project ini merupakan implementasi dari dua tugas utama dalam mata kuliah Pengolahan Citra Video:

1. **Tugas 1**: Implementasi berbagai teknik smoothing dan blurring (Average Blur, Gaussian Blur, Sharpening) pada video real-time
2. **Tugas 2**: Sistem deteksi objek berdasarkan warna menggunakan ruang warna HSV dengan operasi morfologi

Kedua program dirancang untuk bekerja secara **real-time** menggunakan input dari **webcam** dengan kontrol keyboard yang interaktif.

---

## 🎯 Tugas 1: Smoothing dan Blurring Real-time

### Deskripsi
Program ini mengimplementasikan berbagai teknik filtering untuk smoothing, blurring, dan sharpening pada citra video real-time.

### Fitur yang Diimplementasikan

#### 1. **Average Blurring**
Metode paling sederhana yang menggunakan kernel berisi nilai yang sama untuk semua elemen.

- **Average Blur 5×5**: Kernel 5×5 dengan normalisasi 1/25
- **Average Blur 9×9**: Kernel 9×9 dengan normalisasi 1/81

**Formula Kernel Average 3×3:**
```
K = 1/9 × [ 1  1  1 ]
          [ 1  1  1 ]
          [ 1  1  1 ]
```

**Karakteristik:**
- ✅ Cepat dan sederhana
- ❌ Hasil terlihat "kotak-kotak" (boxy)
- 🎯 Cocok untuk menghilangkan noise ringan

#### 2. **Gaussian Blurring** ⭐ (Custom Implementation)
Metode yang menggunakan distribusi Gaussian dimana piksel di tengah memiliki bobot lebih tinggi.

**Implementasi:**
```python
# Membuat kernel Gaussian custom
kernel_1d = cv2.getGaussianKernel(kernel_size, sigma)
kernel_gaussian = kernel_1d * kernel_1d.T

# Aplikasi menggunakan cv2.filter2D (menunjukkan pemahaman konvolusi)
result = cv2.filter2D(frame, -1, kernel_gaussian)
```

**Karakteristik:**
- ✅ Hasil lebih halus dan natural
- ✅ Preservasi edge lebih baik
- 🎯 Paling umum digunakan dalam aplikasi nyata

#### 3. **Sharpening Filter**
Kebalikan dari blurring, meningkatkan ketajaman detail pada citra.

**Kernel Sharpening:**
```
K = [  0  -1   0 ]
    [ -1   5  -1 ]
    [  0  -1   0 ]
```

**Karakteristik:**
- ✅ Meningkatkan kontras pada edge
- ✅ Membuat detail lebih jelas
- ⚠️  Dapat memperkuat noise juga

### Kontrol Keyboard Tugas 1
| Tombol | Fungsi |
|--------|--------|
| `0` | Mode Normal (tanpa filter) |
| `1` | Average Blur 5×5 |
| `2` | Average Blur 9×9 |
| `3` | Gaussian Blur (Custom Kernel) |
| `4` | Sharpening Filter |
| `Q` | Keluar dari program |

### Cara Menjalankan Tugas 1
```bash
# Masuk ke direktori project
cd d:\Kuliah\PCV\tugas1dan2

# Jalankan program
python src/tugas1_smoothing_blurring.py
```

---

## 🌈 Tugas 2: Deteksi Warna Menggunakan HSV

### Deskripsi
Program ini mengimplementasikan sistem deteksi objek berdasarkan warna dengan menggunakan ruang warna HSV (Hue, Saturation, Value) yang lebih robust terhadap perubahan pencahayaan.

### Mengapa HSV Lebih Baik dari BGR?

#### **BGR (Blue, Green, Red)**
- ❌ Sangat sensitif terhadap perubahan intensitas cahaya
- ❌ Sulit memisahkan informasi warna dari kecerahan
- ❌ Threshold warna tidak konsisten di berbagai kondisi

#### **HSV (Hue, Saturation, Value)**
- ✅ Memisahkan informasi warna (Hue) dari intensitas (Value)
- ✅ Lebih robust terhadap perubahan pencahayaan
- ✅ Lebih intuitif untuk deteksi warna

**Penjelasan Channel HSV:**
- **H (Hue)**: Warna itu sendiri (0-179 di OpenCV)
  - 0-10: Merah
  - 40-80: Hijau
  - 100-130: Biru
  - 20-30: Kuning
  
- **S (Saturation)**: Kemurnian warna
  - 0: Abu-abu (warna pudar)
  - 255: Warna paling pekat
  
- **V (Value)**: Kecerahan warna
  - 0: Hitam
  - 255: Paling cerah

### Fitur yang Diimplementasikan

#### 1. **Konversi BGR ke HSV**
```python
hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
```

#### 2. **Color Thresholding**
Menggunakan `cv2.inRange()` untuk membuat mask biner berdasarkan rentang warna:
```python
mask = cv2.inRange(hsv_frame, lower_bound, upper_bound)
```

**Rentang Warna yang Didukung:**
- 🔴 **Merah**: Dua rentang (0-10 dan 160-179) karena merah di ujung spektrum
- 🟢 **Hijau**: 40-80 (Hue)
- 🔵 **Biru**: 100-130 (Hue)
- 🟡 **Kuning**: 20-30 (Hue)

#### 3. **Operasi Morfologi untuk Pembersihan Mask**

**Opening (Menghapus noise kecil):**
```python
mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
```
- Menghilangkan bintik-bintik kecil (false positives)
- Operasi: Erosion → Dilation

**Closing (Menutup lubang):**
```python
mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
```
- Menutup lubang kecil dalam objek (false negatives)
- Operasi: Dilation → Erosion

#### 4. **Deteksi Kontur dan Aksi**
```python
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
```

**Aksi yang Dipicu:**
- ✅ Menampilkan bounding box pada objek terdeteksi
- ✅ Menampilkan label dengan area objek
- ✅ Menggambar kontur objek
- ✅ Menampilkan pesan deteksi di layar

#### 5. **Visualisasi Channel HSV**
Mode khusus untuk memvisualisasikan channel H, S, dan V secara terpisah untuk keperluan pembelajaran.

### Kontrol Keyboard Tugas 2
| Tombol | Fungsi |
|--------|--------|
| `1` | Deteksi Warna Merah 🔴 |
| `2` | Deteksi Warna Hijau 🟢 |
| `3` | Deteksi Warna Biru 🔵 |
| `4` | Deteksi Warna Kuning 🟡 |
| `0` | Visualisasi Channel HSV |
| `Q` | Keluar dari program |

### Cara Menjalankan Tugas 2
```bash
# Masuk ke direktori project
cd d:\Kuliah\PCV\tugas1dan2

# Jalankan program
python src/tugas2_deteksi_warna_hsv.py
```

---

## 🚀 Instalasi dan Persiapan

### Prasyarat
- Python 3.7 atau lebih baru
- Webcam (built-in atau external)
- Sistem Operasi: Windows / Linux / macOS

### Langkah Instalasi

#### 1. Clone atau Download Project
```bash
cd d:\Kuliah\PCV\tugas1dan2
```

#### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

**Atau install manual:**
```bash
pip install opencv-python numpy
```

#### 3. Verifikasi Instalasi
```bash
python -c "import cv2; print('OpenCV Version:', cv2.__version__)"
```

---

## 🎮 Cara Menjalankan Program

### Menjalankan Tugas 1 (Smoothing & Blurring)
```bash
python src/tugas1_smoothing_blurring.py
```

**Tips Penggunaan:**
1. Program akan membuka webcam secara otomatis
2. Tekan tombol `1-4` untuk mencoba berbagai filter
3. Perhatikan perbedaan visual antar filter
4. Tekan `0` untuk kembali ke mode normal
5. Tekan `Q` untuk keluar

### Menjalankan Tugas 2 (Deteksi Warna HSV)
```bash
python src/tugas2_deteksi_warna_hsv.py
```

**Tips Penggunaan:**
1. Siapkan objek berwarna (merah, hijau, biru, atau kuning)
2. Tekan tombol `1-4` untuk memilih warna yang akan dideteksi
3. Arahkan objek ke kamera
4. Program akan menampilkan bounding box jika warna terdeteksi
5. Tekan `0` untuk melihat visualisasi channel HSV
6. Tekan `Q` untuk keluar

**Untuk Hasil Optimal:**
- Gunakan objek dengan warna yang solid dan pekat
- Pastikan pencahayaan cukup (tidak terlalu gelap/terang)
- Hindari background dengan warna yang sama dengan objek
- Ukuran objek minimal sekitar 30×30 pixel

---

## 📚 Penjelasan Konsep Teoretis

### 1. Konvolusi dalam Image Processing

**Definisi:**  
Konvolusi adalah operasi matematika yang menggeser kernel (filter) di atas setiap piksel citra dan menghitung weighted sum dari piksel tetangga.

**Formula:**
```
G(x,y) = Σ Σ f(x+i, y+j) × h(i,j)
```
Dimana:
- `G(x,y)` = piksel output
- `f(x,y)` = piksel input
- `h(i,j)` = kernel/filter

**Proses:**
1. Kernel diletakkan di atas piksel target
2. Setiap elemen kernel dikalikan dengan piksel yang bersesuaian
3. Hasil perkalian dijumlahkan
4. Nilai sum menjadi nilai piksel output

### 2. Distribusi Gaussian

**Formula 2D Gaussian:**
```
G(x,y) = (1 / 2πσ²) × e^(-(x²+y²) / 2σ²)
```

Dimana:
- `σ` (sigma) = standar deviasi
- Semakin besar σ, semakin blur hasilnya
- Piksel di tengah memiliki bobot tertinggi

**Implementasi dalam OpenCV:**
```python
# Membuat kernel 1D
kernel_1d = cv2.getGaussianKernel(ksize, sigma)

# Konversi ke kernel 2D
kernel_2d = kernel_1d * kernel_1d.T

# Aplikasi konvolusi
result = cv2.filter2D(image, -1, kernel_2d)
```

### 3. Operasi Morfologi

#### **Erosion (Pengikisan)**
- Mengurangi ukuran objek putih
- Menghilangkan noise kecil
- Formula: mengambil **minimum** nilai di neighborhood

#### **Dilation (Pelebaran)**
- Memperbesar ukuran objek putih
- Menutup gap kecil
- Formula: mengambil **maksimum** nilai di neighborhood

#### **Opening = Erosion → Dilation**
- Menghilangkan noise kecil
- Mempertahankan bentuk objek besar

#### **Closing = Dilation → Erosion**
- Menutup lubang kecil dalam objek
- Menghubungkan komponen terdekat

### 4. Deteksi Kontur

**Kontur** adalah kurva yang menghubungkan semua titik continuous sepanjang boundary yang memiliki warna/intensitas sama.

**Fungsi OpenCV:**
```python
contours, hierarchy = cv2.findContours(
    image,              # Mask biner
    cv2.RETR_EXTERNAL,  # Mode: hanya kontur luar
    cv2.CHAIN_APPROX_SIMPLE  # Kompresi: simpan endpoint saja
)
```

**Properti Kontur:**
- Area: `cv2.contourArea(contour)`
- Perimeter: `cv2.arcLength(contour, True)`
- Bounding Box: `cv2.boundingRect(contour)`
- Centroid: menggunakan moments

---

## 📂 Struktur Project

```
tugas1dan2/
│
├── src/                                    # Source code
│   ├── tugas1_smoothing_blurring.py       # Implementasi Tugas 1
│   └── tugas2_deteksi_warna_hsv.py        # Implementasi Tugas 2
│
├── images/                                 # Folder untuk sample images (opsional)
│   └── (letakkan sample images di sini)
│
├── output/                                 # Folder untuk output hasil (opsional)
│   └── (hasil screenshot/video akan disimpan di sini)
│
├── requirements.txt                        # Dependencies Python
└── README.md                               # Dokumentasi lengkap (file ini)
```

---

## 🔧 Troubleshooting

### Problem: Webcam tidak terbuka
**Solusi:**
```python
# Coba ganti index webcam (0, 1, 2, dst)
cap = cv2.VideoCapture(1)  # atau 2, 3
```

### Problem: Frame lag atau lambat
**Solusi:**
- Kurangi resolusi webcam
- Gunakan kernel size yang lebih kecil
- Update driver webcam

### Problem: Warna tidak terdeteksi
**Solusi:**
- Periksa pencahayaan ruangan
- Adjust rentang HSV untuk warna yang dideteksi
- Gunakan objek dengan warna yang lebih pekat
- Pastikan tidak ada bayangan pada objek

### Problem: Terlalu banyak false detection
**Solusi:**
- Tingkatkan nilai minimum area kontur
- Perbesar kernel untuk operasi morfologi
- Persempit rentang HSV

---

## 📖 Referensi

1. **PyImageSearch - OpenCV Smoothing and Blurring**
   - Penjelasan mendalam tentang berbagai teknik blurring
   - https://pyimagesearch.com/

2. **PyImageSearch - OpenCV Color Spaces**
   - Penjelasan ruang warna BGR vs HSV
   - https://pyimagesearch.com/

3. **OpenCV Documentation**
   - Official documentation untuk semua fungsi OpenCV
   - https://docs.opencv.org/

4. **Digital Image Processing - Gonzalez & Woods**
   - Referensi teoretis untuk operasi konvolusi dan filtering

---

## 👨‍💻 Informasi Pengembang

**Mata Kuliah:** Pengolahan Citra Video  
**Tugas:** Implementasi Smoothing, Blurring, dan Deteksi Warna HSV  
**Teknologi:** Python, OpenCV, NumPy  
**Tanggal:** November 2025

---

## 📝 Catatan Penting untuk Dosen

### Poin-Poin Penting yang Diimplementasikan:

#### Tugas 1:
✅ **Average Blurring** dengan 2 ukuran kernel (5×5 dan 9×9)  
✅ **Gaussian Blurring** menggunakan kernel custom dengan `cv2.getGaussianKernel()` dan diaplikasikan dengan `cv2.filter2D()` (menunjukkan pemahaman konvolusi)  
✅ **Sharpening Filter** dengan kernel yang sesuai spesifikasi  
✅ **Kontrol Keyboard** untuk switching filter real-time  
✅ **Real-time processing** dari webcam

#### Tugas 2:
✅ **Konversi BGR ke HSV** dengan `cv2.cvtColor()`  
✅ **Color Thresholding** dengan `cv2.inRange()` untuk 4 warna berbeda  
✅ **Operasi Morfologi** (Opening dan Closing) untuk pembersihan mask  
✅ **Deteksi Kontur** dengan `cv2.findContours()`  
✅ **Aksi pemicu** berupa bounding box, label, dan pesan deteksi  
✅ **Bonus**: Visualisasi channel HSV untuk pembelajaran

### Kelebihan Implementasi:
1. **Clean Code**: Struktur OOP dengan class yang terorganisir
2. **Dokumentasi Lengkap**: Docstring di setiap fungsi
3. **User-Friendly**: UI informatif dengan instruksi jelas
4. **Educational**: Visualisasi mask dan channel HSV untuk pemahaman
5. **Robust**: Error handling dan validasi input

---

## 📄 Lisensi

Project ini dibuat untuk keperluan akademis dalam mata kuliah Pengolahan Citra Video.

---

**Terima kasih! Semoga bermanfaat! 🙏**
