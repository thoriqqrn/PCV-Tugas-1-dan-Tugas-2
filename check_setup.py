"""
Demo dan Testing Script
Program ini untuk menguji apakah semua dependencies terinstall dengan benar
"""

import sys

def check_dependencies():
    """Mengecek apakah semua library yang dibutuhkan sudah terinstall"""
    
    print("="*60)
    print("CHECKING DEPENDENCIES")
    print("="*60)
    
    # Check Python version
    print(f"\n✓ Python Version: {sys.version}")
    
    # Check OpenCV
    try:
        import cv2
        print(f"✓ OpenCV Version: {cv2.__version__}")
    except ImportError:
        print("✗ OpenCV tidak terinstall!")
        print("  Install dengan: pip install opencv-python")
        return False
    
    # Check NumPy
    try:
        import numpy as np
        print(f"✓ NumPy Version: {np.__version__}")
    except ImportError:
        print("✗ NumPy tidak terinstall!")
        print("  Install dengan: pip install numpy")
        return False
    
    # Check webcam
    print("\n" + "="*60)
    print("CHECKING WEBCAM")
    print("="*60)
    
    cap = cv2.VideoCapture(0)
    if cap.isOpened():
        print("✓ Webcam berhasil diakses!")
        ret, frame = cap.read()
        if ret:
            print(f"✓ Frame size: {frame.shape[1]}x{frame.shape[0]}")
        cap.release()
    else:
        print("✗ Tidak dapat mengakses webcam!")
        print("  Pastikan webcam terhubung dan tidak digunakan aplikasi lain")
        return False
    
    print("\n" + "="*60)
    print("✓ SEMUA DEPENDENCIES OK!")
    print("="*60)
    print("\nAnda siap menjalankan program:")
    print("  - python src/tugas1_smoothing_blurring.py")
    print("  - python src/tugas2_deteksi_warna_hsv.py")
    print("="*60)
    
    return True

if __name__ == "__main__":
    check_dependencies()
