import os
import sys
import subprocess
import shutil
from pathlib import Path

def install_package(package):
    """Install package menggunakan pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✓ Berhasil install {package}")
        return True
    except subprocess.CalledProcessError:
        print(f"✗ Gagal install {package}")
        return False

def create_database_if_not_exists():
    """Create database file if it doesn't exist"""
    db_path = "data_pelanggaran.db"
    if not os.path.exists(db_path):
        print("📁 Membuat database file...")
        try:
            # Import dan inisialisasi database
            from database import Database
            db = Database()
            print("✓ Database berhasil dibuat")
            return True
        except Exception as e:
            print(f"✗ Gagal membuat database: {e}")
            return False
    else:
        print("✓ Database file sudah ada")
        return True

def build_modern_app():
    """Build aplikasi modern menjadi executable"""
    print("=== MEMBANGUN APLIKASI PELANGGARAN SISWA MODERN ===\n")
    
    # Pastikan database ada
    if not create_database_if_not_exists():
        print("❌ Tidak bisa melanjutkan tanpa database")
        return False
    
    # Dependencies yang diperlukan
    dependencies = [
        "openpyxl",
        "reportlab",
        "pillow"
    ]
    
    # Install dependencies
    print("\n1. Menginstall dependencies...")
    for package in dependencies:
        if not install_package(package):
            print(f"Gagal menginstall {package}. Melanjutkan dengan dependencies yang tersedia...")
    
    # Cek PyInstaller
    print("\n2. Mengecek PyInstaller...")
    try:
        subprocess.check_call([sys.executable, "-m", "PyInstaller", "--version"])
        print("✓ PyInstaller terdeteksi")
    except subprocess.CalledProcessError:
        print("✗ PyInstaller tidak terdeteksi, menginstall...")
        if not install_package("pyinstaller"):
            print("ERROR: Tidak bisa install PyInstaller. Build dibatalkan.")
            return False
    
    # Bersihkan build sebelumnya
    print("\n3. Membersihkan build sebelumnya...")
    for folder in ['build', 'dist', '__pycache__']:
        if os.path.exists(folder):
            shutil.rmtree(folder)
            print(f"✓ Menghapus folder {folder}")
    
    # Hapus file spec lama
    for spec_file in Path('.').glob('*.spec'):
        spec_file.unlink()
        print(f"✓ Menghapus {spec_file}")
    
    # Build aplikasi modern
    print("\n4. Membuild aplikasi modern...")
    
    # Gunakan approach yang berbeda untuk include database
    build_command = [
        sys.executable, "-m", "PyInstacher",
        "--onefile",
        "--windowed",
        "--name=AplikasiPelanggaranSiswa_Modern",
        "--add-data", "data_pelanggaran.db;.",  # Format yang benar
        "--hidden-import=sqlite3",
        "--hidden-import=tkinter",
        "--hidden-import=openpyxl",
        "--hidden-import=reportlab",
        "main.py"
    ]
    
    try:
        subprocess.check_call(build_command)
        print("✓ Build berhasil!")
        
        # Cek file hasil build
        exe_path = "dist/AplikasiPelanggaranSiswa_Modern.exe"
        if os.path.exists(exe_path):
            file_size = os.path.getsize(exe_path) / (1024*1024)
            print(f"✓ File executable dibuat: {exe_path} ({file_size:.2f} MB)")
            
            # Test jika executable bisa jalan
            print("🧪 Testing executable...")
            try:
                result = subprocess.run([exe_path, "--version"], 
                                      capture_output=True, timeout=5)
                print("✓ Executable bisa dijalankan")
            except:
                print("⚠ Executable dibuat tetapi tidak bisa di-test")
            
            return True
        else:
            print("✗ File executable tidak ditemukan")
            return False
            
    except subprocess.CalledProcessError as e:
        print(f"✗ Build gagal: {e}")
        print("\n🔧 Mencoba approach alternatif...")
        return try_alternative_build()

def try_alternative_build():
    """Alternative build approach"""
    print("\n🔄 Mencoba build alternatif...")
    
    # Buat spec file manual
    spec_content = """
# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[('data_pelanggaran.db', '.')],
    hiddenimports=['sqlite3', 'tkinter', 'openpyxl', 'reportlab'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='AplikasiPelanggaranSiswa_Modern',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
"""
    
    try:
        # Tulis spec file
        with open('app.spec', 'w') as f:
            f.write(spec_content)
        
        # Build dengan spec file
        subprocess.check_call([sys.executable, "-m", "PyInstaller", "app.spec"])
        
        exe_path = "dist/AplikasiPelanggaranSiswa_Modern.exe"
        if os.path.exists(exe_path):
            file_size = os.path.getsize(exe_path) / (1024*1024)
            print(f"✓ Build alternatif berhasil: {exe_path} ({file_size:.2f} MB)")
            return True
        else:
            print("✗ Build alternatif gagal")
            return False
            
    except Exception as e:
        print(f"✗ Build alternatif juga gagal: {e}")
        return False

def create_standalone_version():
    """Buat versi standalone jika build gagal"""
    print("\n📦 Membuat versi standalone...")
    
    standalone_dir = "AplikasiPelanggaranSiswa_Standalone"
    
    if os.path.exists(standalone_dir):
        shutil.rmtree(standalone_dir)
    
    os.makedirs(standalone_dir)
    
    # File yang perlu disalin
    files_to_copy = [
        "main.py", "database.py", "models.py", "modern_gui.py", 
        "reports.py", "import_export.py", "settings.py",
        "data_pelanggaran.db"
    ]
    
    for file in files_to_copy:
        if os.path.exists(file):
            shutil.copy2(file, os.path.join(standalone_dir, file))
            print(f"✓ Menyalin {file}")
    
    # Buat batch file untuk Windows
    bat_content = """@echo off
chcp 65001
title Aplikasi Pelanggaran Siswa - Modern UI

echo ========================================
echo    APLIKASI PELANGGARAN SISWA
echo ========================================
echo.

echo Memeriksa Python dan dependencies...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python tidak terdeteksi!
    echo Silakan install Python 3.8+ dari python.org
    pause
    exit /b 1
)

echo Menginstall dependencies...
pip install openpyxl reportlab Pillow

echo.
echo Menjalankan aplikasi...
python main.py

pause
"""
    
    with open(os.path.join(standalone_dir, "RUN_ME.bat"), "w", encoding='utf-8') as f:
        f.write(bat_content)
    
    print(f"✓ Versi standalone dibuat di folder: {standalone_dir}")
    print("   Jalankan RUN_ME.bat untuk menjalankan aplikasi")
    
    return True

if __name__ == "__main__":
    print("🚀 Aplikasi Pelanggaran Siswa - Modern UI Builder")
    print("=" * 50)
    
    success = build_modern_app()
    
    if not success:
        print("\n⚠ Build executable gagal, membuat versi standalone...")
        create_standalone_version()
    
    print("\n" + "=" * 50)
    if success:
        print("🎉 BUILD BERHASIL!")
        print("📍 File executable: dist/AplikasiPelanggaranSiswa_Modern.exe")
    else:
        print("📦 VERSI STANDALONE DIBUAT!")
        print("📍 Jalankan RUN_ME.bat di folder AplikasiPelanggaranSiswa_Standalone")
    
    print("\nTekan Enter untuk keluar...")
    input()