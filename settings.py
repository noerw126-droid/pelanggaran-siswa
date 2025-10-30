from database import Database

class SettingsManager:
    def __init__(self, db):
        self.db = db
    
    def get_settings(self):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM setting_lembaga WHERE id=1")
        setting = cursor.fetchone()
        conn.close()
        return setting
    
    def update_settings(self, nama_lembaga, alamat, telepon, email, logo_path):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE setting_lembaga 
            SET nama_lembaga=?, alamat=?, telepon=?, email=?, logo_path=?
            WHERE id=1
        ''', (nama_lembaga, alamat, telepon, email, logo_path))
        conn.commit()
        conn.close()