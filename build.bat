@echo off
echo Building Pelanggaran Siswa Application...

:: Install required packages
pip install openpyxl reportlab

:: Create executable using PyInstaller
pyinstaller --onefile --windowed --name="AplikasiPelanggaranSiswa" main.py

echo Build completed! Check the dist folder for the executable.
pause