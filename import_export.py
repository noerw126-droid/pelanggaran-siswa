import openpyxl
from database import Database
import sqlite3

class ImportExport:
    def __init__(self, db):
        self.db = db
    
    def import_siswa_from_excel(self, filename):
        workbook = openpyxl.load_workbook(filename)
        sheet = workbook.active
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        for row in sheet.iter_rows(min_row=2, values_only=True):
            if row[0]:  # NISN
                try:
                    cursor.execute(
                        "INSERT OR REPLACE INTO siswa (nisn, nama, kelas, jurusan, alamat, no_telp) VALUES (?, ?, ?, ?, ?, ?)",
                        (row[0], row[1] or '', row[2] or '', row[3] or '', row[4] or '', row[5] or '')
                    )
                except Exception as e:
                    print(f"Error importing siswa {row[0]}: {str(e)}")
        
        conn.commit()
        conn.close()
    
    def import_guru_from_excel(self, filename):
        workbook = openpyxl.load_workbook(filename)
        sheet = workbook.active
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        for row in sheet.iter_rows(min_row=2, values_only=True):
            if row[0]:  # NIP
                try:
                    cursor.execute(
                        "INSERT OR REPLACE INTO guru (nip, nama, jabatan, no_telp) VALUES (?, ?, ?, ?)",
                        (row[0], row[1] or '', row[2] or '', row[3] or '')
                    )
                except Exception as e:
                    print(f"Error importing guru {row[0]}: {str(e)}")
        
        conn.commit()
        conn.close()