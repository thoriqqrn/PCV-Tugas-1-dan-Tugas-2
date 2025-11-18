"""
Tugas 1: Implementasi Smoothing dan Blurring Real-time
Mata Kuliah: Pengolahan Citra Video

Deskripsi:
Program ini mengimplementasikan berbagai teknik smoothing dan blurring
pada video real-time dari webcam, termasuk:
- Average Blurring (2 ukuran kernel berbeda)
- Gaussian Blurring (menggunakan kernel custom dengan cv2.filter2D)
- Sharpening Filter

Kontrol Keyboard:
- Tekan '0': Mode Normal (tanpa filter)
- Tekan '1': Average Blur 5x5
- Tekan '2': Average Blur 9x9
- Tekan '3': Gaussian Blur (kernel custom)
- Tekan '4': Sharpening Filter
- Tekan 'q': Keluar dari program
"""

import cv2
import numpy as np


class SmoothingBlurring:
    """Class untuk mengelola berbagai filter smoothing dan blurring"""
    
    def __init__(self):
        self.mode = 0  # 0=Normal, 1=Avg5x5, 2=Avg9x9, 3=Gaussian, 4=Sharpen
        self.mode_names = {
            0: "Normal (Tanpa Filter)",
            1: "Average Blur 5x5",
            2: "Average Blur 9x9",
            3: "Gaussian Blur (Custom Kernel)",
            4: "Sharpening Filter"
        }
        
        # Definisi kernel untuk berbagai filter
        self.kernel_avg_5 = np.ones((5, 5), np.float32) / 25
        self.kernel_avg_9 = np.ones((9, 9), np.float32) / 81
        
        # Kernel Gaussian custom menggunakan cv2.getGaussianKernel()
        # Membuat kernel 1D kemudian mengalikannya untuk mendapat kernel 2D
        kernel_size = 7
        sigma = 1.5
        kernel_1d = cv2.getGaussianKernel(kernel_size, sigma)
        self.kernel_gaussian = kernel_1d * kernel_1d.T
        
        # Kernel Sharpening
        self.kernel_sharpen = np.array([
            [0, -1, 0],
            [-1, 5, -1],
            [0, -1, 0]
        ], dtype=np.float32)
    
    def apply_filter(self, frame):
        """
        Menerapkan filter sesuai mode yang dipilih
        
        Args:
            frame: Input frame dari webcam
            
        Returns:
            Frame setelah diaplikasikan filter
        """
        if self.mode == 0:
            # Mode normal, tanpa filter
            return frame
        
        elif self.mode == 1:
            # Average Blur 5x5
            return cv2.filter2D(frame, -1, self.kernel_avg_5)
        
        elif self.mode == 2:
            # Average Blur 9x9
            return cv2.filter2D(frame, -1, self.kernel_avg_9)
        
        elif self.mode == 3:
            # Gaussian Blur dengan kernel custom
            # Menggunakan cv2.filter2D untuk menunjukkan pemahaman konvolusi
            return cv2.filter2D(frame, -1, self.kernel_gaussian)
        
        elif self.mode == 4:
            # Sharpening Filter
            return cv2.filter2D(frame, -1, self.kernel_sharpen)
        
        return frame
    
    def get_mode_name(self):
        """Mendapatkan nama mode saat ini"""
        return self.mode_names.get(self.mode, "Unknown")
    
    def set_mode(self, mode):
        """Mengatur mode filter"""
        if mode in self.mode_names:
            self.mode = mode
            print(f"Mode diubah ke: {self.get_mode_name()}")


def main():
    """Fungsi utama untuk menjalankan program"""
    
    # Inisialisasi webcam
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Tidak dapat membuka webcam!")
        return
    
    # Inisialisasi filter manager
    filter_manager = SmoothingBlurring()
    
    print("\n" + "="*60)
    print("TUGAS 1: SMOOTHING DAN BLURRING REAL-TIME")
    print("="*60)
    print("\nKontrol Keyboard:")
    print("  [0] - Mode Normal (Tanpa Filter)")
    print("  [1] - Average Blur 5x5")
    print("  [2] - Average Blur 9x9")
    print("  [3] - Gaussian Blur (Custom Kernel)")
    print("  [4] - Sharpening Filter")
    print("  [Q] - Keluar")
    print("="*60 + "\n")
    
    while True:
        # Baca frame dari webcam
        ret, frame = cap.read()
        
        if not ret:
            print("Error: Tidak dapat membaca frame dari webcam!")
            break
        
        # Aplikasikan filter sesuai mode
        processed_frame = filter_manager.apply_filter(frame)
        
        # Tambahkan informasi mode pada frame
        mode_text = f"Mode: {filter_manager.get_mode_name()}"
        cv2.putText(processed_frame, mode_text, (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Tampilkan instruksi
        cv2.putText(processed_frame, "Tekan 0-4 untuk ganti filter, Q untuk keluar",
                    (10, processed_frame.shape[0] - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Tampilkan frame
        cv2.imshow('Tugas 1: Smoothing dan Blurring', processed_frame)
        
        # Handle keyboard input
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord('q') or key == ord('Q'):
            print("\nProgram dihentikan oleh user.")
            break
        elif key == ord('0'):
            filter_manager.set_mode(0)
        elif key == ord('1'):
            filter_manager.set_mode(1)
        elif key == ord('2'):
            filter_manager.set_mode(2)
        elif key == ord('3'):
            filter_manager.set_mode(3)
        elif key == ord('4'):
            filter_manager.set_mode(4)
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    print("Program selesai.")


if __name__ == "__main__":
    main()
