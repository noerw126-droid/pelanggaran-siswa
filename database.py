import sqlite3
import os
import sys
from datetime import datetime

class Database:
    def __init__(self):
        self.db_path = self.get_db_path()
        self.init_database()
    
    def get_db_path(self):
        """Get database path that works in both development and packaged app"""
        if getattr(sys, 'frozen', False):
            # Running as compiled executable
            base_path = sys._MEIPASS
        else:
            # Running as script
            base_path = os.path.dirname(os.path.abspath(__file__))
        
        return os.path.join(base_path, "data_pelanggaran.db")
    
    def init_database(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Tabel Siswa
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS siswa (
                nisn TEXT PRIMARY KEY,
                nama TEXT NOT NULL,
                kelas TEXT NOT NULL,
                jurusan TEXT,
                alamat TEXT,
                no_telp TEXT
            )
        ''')
        
        # Tabel Guru
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS guru (
                nip TEXT PRIMARY KEY,
                nama TEXT NOT NULL,
                jabatan TEXT,
                no_telp TEXT
            )
        ''')
        
        # Tabel Jenis Pelanggaran
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS jenis_pelanggaran (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                kode TEXT UNIQUE NOT NULL,
                nama_pelanggaran TEXT NOT NULL,
                point INTEGER NOT NULL,
                kategori TEXT NOT NULL
            )
        ''')
        
        # Tabel Transaksi Pelanggaran
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transaksi_pelanggaran (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nisn TEXT NOT NULL,
                nip TEXT NOT NULL,
                jenis_pelanggaran_id INTEGER NOT NULL,
                tanggal TEXT NOT NULL,
                waktu TEXT NOT NULL,
                keterangan TEXT,
                FOREIGN KEY (nisn) REFERENCES siswa (nisn),
                FOREIGN KEY (nip) REFERENCES guru (nip),
                FOREIGN KEY (jenis_pelanggaran_id) REFERENCES jenis_pelanggaran (id)
            )
        ''')
        
        # Tabel Setting Lembaga
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS setting_lembaga (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nama_lembaga TEXT NOT NULL,
                alamat TEXT,
                telepon TEXT,
                email TEXT,
                logo_path TEXT
            )
        ''')
        
        # Insert default setting
        cursor.execute('''
            INSERT OR IGNORE INTO setting_lembaga 
            (nama_lembaga, alamat, telepon, email) 
            VALUES (?, ?, ?, ?)
        ''', ('SMK Example', 'Jl. Contoh No. 123', '021-123456', 'info@example.sch.id'))
        
        # Insert sample data for testing
        cursor.execute('''
            INSERT OR IGNORE INTO jenis_pelanggaran 
            (kode, nama_pelanggaran, point, kategori) 
            VALUES 
            ('RNG-001', 'Terlambat masuk sekolah', 5, 'Ringan'),
            ('SDG-001', 'Tidak mengerjakan PR', 10, 'Sedang'),
            ('BRT-001', 'Berkelahi', 25, 'Berat')
        ''')
        
        conn.commit()
        conn.close()
    
    def get_connection(self):
        return sqlite3.connect(self.db_path)