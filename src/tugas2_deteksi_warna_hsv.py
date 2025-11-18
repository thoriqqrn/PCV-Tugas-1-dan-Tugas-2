"""
Tugas 2: Interaksi Berbasis Deteksi Warna Menggunakan Ruang Warna HSV
Mata Kuliah: Pengolahan Citra Video

Deskripsi:
Program ini mengimplementasikan sistem deteksi objek berdasarkan warna
menggunakan ruang warna HSV. Fitur yang diimplementasikan:
- Konversi BGR ke HSV
- Color Thresholding dengan cv2.inRange()
- Morfologi untuk pembersihan mask (Opening & Closing)
- Deteksi kontur untuk memicu aksi

Kontrol Keyboard:
- Tekan '1': Deteksi warna Merah
- Tekan '2': Deteksi warna Hijau
- Tekan '3': Deteksi warna Biru
- Tekan '4': Deteksi warna Kuning
- Tekan '0': Tampilkan semua channel HSV
- Tekan 'q': Keluar dari program
"""

import cv2
import numpy as np


class ColorDetector:
    """Class untuk mendeteksi objek berdasarkan warna dalam ruang HSV"""
    
    def __init__(self):
        self.mode = 1  # Default: deteksi merah
        
        # Definisi rentang warna dalam HSV
        # Format: (lower_bound, upper_bound)
        self.color_ranges = {
            'merah': {
                # Merah memiliki 2 rentang karena berada di ujung spektrum Hue
                'lower1': np.array([0, 100, 100]),
                'upper1': np.array([10, 255, 255]),
                'lower2': np.array([160, 100, 100]),
                'upper2': np.array([179, 255, 255]),
                'color_bgr': (0, 0, 255)
            },
            'hijau': {
                'lower': np.array([40, 50, 50]),
                'upper': np.array([80, 255, 255]),
                'color_bgr': (0, 255, 0)
            },
            'biru': {
                'lower': np.array([100, 100, 100]),
                'upper': np.array([130, 255, 255]),
                'color_bgr': (255, 0, 0)
            },
            'kuning': {
                'lower': np.array([20, 100, 100]),
                'upper': np.array([30, 255, 255]),
                'color_bgr': (0, 255, 255)
            }
        }
        
        self.color_names = {1: 'merah', 2: 'hijau', 3: 'biru', 4: 'kuning'}
        
        # Kernel untuk operasi morfologi
        self.kernel_open = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
        self.kernel_close = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
        
        self.detected = False
        self.detection_message = ""
    
    def create_mask(self, hsv_frame, color_name):
        """
        Membuat mask berdasarkan rentang warna
        
        Args:
            hsv_frame: Frame dalam ruang warna HSV
            color_name: Nama warna yang akan dideteksi
            
        Returns:
            Mask biner hasil thresholding
        """
        color_range = self.color_ranges[color_name]
        
        # Untuk warna merah, perlu 2 mask karena merah berada di ujung spektrum
        if color_name == 'merah':
            mask1 = cv2.inRange(hsv_frame, color_range['lower1'], color_range['upper1'])
            mask2 = cv2.inRange(hsv_frame, color_range['lower2'], color_range['upper2'])
            mask = cv2.bitwise_or(mask1, mask2)
        else:
            mask = cv2.inRange(hsv_frame, color_range['lower'], color_range['upper'])
        
        return mask
    
    def clean_mask(self, mask):
        """
        Membersihkan mask menggunakan operasi morfologi
        
        Args:
            mask: Mask biner input
            
        Returns:
            Mask yang sudah dibersihkan
        """
        # Opening: menghilangkan noise kecil (false positives)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, self.kernel_open)
        
        # Closing: menutup lubang kecil di dalam objek (false negatives)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, self.kernel_close)
        
        return mask
    
    def detect_and_draw(self, frame, mask, color_name):
        """
        Mendeteksi kontur dan menggambar bounding box
        
        Args:
            frame: Frame original untuk menggambar
            mask: Mask hasil thresholding dan morfologi
            color_name: Nama warna yang dideteksi
            
        Returns:
            Frame dengan anotasi
        """
        # Temukan kontur
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        self.detected = False
        min_area = 1000  # Area minimum untuk menghindari deteksi noise
        
        for contour in contours:
            area = cv2.contourArea(contour)
            
            if area > min_area:
                self.detected = True
                
                # Hitung bounding box
                x, y, w, h = cv2.boundingRect(contour)
                
                # Gambar bounding box
                color_bgr = self.color_ranges[color_name].get('color_bgr', (0, 255, 0))
                cv2.rectangle(frame, (x, y), (x + w, y + h), color_bgr, 3)
                
                # Tambahkan label
                label = f"{color_name.upper()} (Area: {int(area)})"
                cv2.putText(frame, label, (x, y - 10),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, color_bgr, 2)
                
                # Gambar kontur
                cv2.drawContours(frame, [contour], -1, color_bgr, 2)
        
        # Update detection message
        if self.detected:
            self.detection_message = f"OBJEK {color_name.upper()} TERDETEKSI!"
        else:
            self.detection_message = f"Mencari objek {color_name}..."
        
        return frame
    
    def show_hsv_channels(self, hsv_frame):
        """
        Menampilkan channel H, S, V secara terpisah
        
        Args:
            hsv_frame: Frame dalam ruang warna HSV
            
        Returns:
            Gabungan visualisasi channel HSV
        """
        h, s, v = cv2.split(hsv_frame)
        
        # Konversi ke BGR untuk visualisasi
        h_colored = cv2.applyColorMap(h, cv2.COLORMAP_HSV)
        s_colored = cv2.applyColorMap(s, cv2.COLORMAP_BONE)
        v_colored = cv2.applyColorMap(v, cv2.COLORMAP_BONE)
        
        # Tambahkan label
        cv2.putText(h_colored, "Hue", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        cv2.putText(s_colored, "Saturation", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        cv2.putText(v_colored, "Value", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        # Gabungkan secara horizontal
        top_row = np.hstack([h_colored, s_colored])
        bottom_row = np.hstack([v_colored, cv2.cvtColor(hsv_frame, cv2.COLOR_HSV2BGR)])
        
        combined = np.vstack([top_row, bottom_row])
        
        return combined


def main():
    """Fungsi utama untuk menjalankan program"""
    
    # Inisialisasi webcam
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Tidak dapat membuka webcam!")
        return
    
    # Inisialisasi detector
    detector = ColorDetector()
    
    print("\n" + "="*60)
    print("TUGAS 2: DETEKSI WARNA MENGGUNAKAN HSV")
    print("="*60)
    print("\nKontrol Keyboard:")
    print("  [1] - Deteksi Warna Merah")
    print("  [2] - Deteksi Warna Hijau")
    print("  [3] - Deteksi Warna Biru")
    print("  [4] - Deteksi Warna Kuning")
    print("  [0] - Tampilkan Channel HSV")
    print("  [Q] - Keluar")
    print("="*60 + "\n")
    
    show_hsv_mode = False
    
    while True:
        # Baca frame dari webcam
        ret, frame = cap.read()
        
        if not ret:
            print("Error: Tidak dapat membaca frame dari webcam!")
            break
        
        # Konversi BGR ke HSV
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        if show_hsv_mode:
            # Mode visualisasi channel HSV
            display_frame = detector.show_hsv_channels(hsv)
            cv2.putText(display_frame, "Mode: Visualisasi Channel HSV",
                       (10, display_frame.shape[0] - 10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        else:
            # Mode deteksi warna
            color_name = detector.color_names[detector.mode]
            
            # Buat mask berdasarkan warna
            mask = detector.create_mask(hsv, color_name)
            
            # Bersihkan mask dengan morfologi
            mask_cleaned = detector.clean_mask(mask)
            
            # Deteksi dan gambar kontur
            result_frame = detector.detect_and_draw(frame.copy(), mask_cleaned, color_name)
            
            # Tambahkan informasi pada frame
            cv2.putText(result_frame, f"Mode: Deteksi {color_name.upper()}",
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            cv2.putText(result_frame, detector.detection_message,
                       (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                       (0, 255, 0) if detector.detected else (0, 0, 255), 2)
            
            # Buat visualisasi mask (resize untuk display)
            mask_display = cv2.cvtColor(mask_cleaned, cv2.COLOR_GRAY2BGR)
            mask_display = cv2.resize(mask_display, (320, 240))
            
            # Tambahkan mask ke corner frame
            result_frame[10:250, result_frame.shape[1]-330:result_frame.shape[1]-10] = mask_display
            cv2.putText(result_frame, "Mask", 
                       (result_frame.shape[1]-320, 25),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            
            display_frame = result_frame
        
        # Tampilkan instruksi
        cv2.putText(display_frame, "Tekan 1-4 untuk pilih warna, 0 untuk HSV, Q untuk keluar",
                   (10, display_frame.shape[0] - 10),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Tampilkan frame
        cv2.imshow('Tugas 2: Deteksi Warna HSV', display_frame)
        
        # Handle keyboard input
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord('q') or key == ord('Q'):
            print("\nProgram dihentikan oleh user.")
            break
        elif key == ord('0'):
            show_hsv_mode = not show_hsv_mode
            if show_hsv_mode:
                print("Mode: Visualisasi Channel HSV")
            else:
                print(f"Mode: Deteksi {detector.color_names[detector.mode]}")
        elif key == ord('1'):
            detector.mode = 1
            show_hsv_mode = False
            print(f"Mode diubah ke: Deteksi {detector.color_names[1]}")
        elif key == ord('2'):
            detector.mode = 2
            show_hsv_mode = False
            print(f"Mode diubah ke: Deteksi {detector.color_names[2]}")
        elif key == ord('3'):
            detector.mode = 3
            show_hsv_mode = False
            print(f"Mode diubah ke: Deteksi {detector.color_names[3]}")
        elif key == ord('4'):
            detector.mode = 4
            show_hsv_mode = False
            print(f"Mode diubah ke: Deteksi {detector.color_names[4]}")
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    print("Program selesai.")


if __name__ == "__main__":
    main()
