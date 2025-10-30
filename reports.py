from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.units import inch
from database import Database
import os
from datetime import datetime

class ReportGenerator:
    def __init__(self, db):
        self.db = db
    
    def generate_pdf_report(self, filename):
        doc = SimpleDocTemplate(filename, pagesize=letter)
        elements = []
        
        # Get setting lembaga
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM setting_lembaga WHERE id=1")
        setting = cursor.fetchone()
        
        # Header
        if setting and setting[5]:  # logo_path
            try:
                logo = Image(setting[5], width=1*inch, height=1*inch)
                elements.append(logo)
            except:
                pass
        
        styles = getSampleStyleSheet()
        title_style = styles['Heading1']
        
        title_text = f"LAPORAN PELANGGARAN SISWA - {setting[1] if setting else 'SMK'}"
        title = Paragraph(title_text, title_style)
        elements.append(title)
        elements.append(Spacer(1, 0.2*inch))
        
        # Data laporan
        cursor.execute('''
            SELECT s.nisn, s.nama, s.kelas, j.nama_pelanggaran, j.point, t.tanggal, g.nama
            FROM transaksi_pelanggaran t
            JOIN siswa s ON t.nisn = s.nisn
            JOIN guru g ON t.nip = g.nip
            JOIN jenis_pelanggaran j ON t.jenis_pelanggaran_id = j.id
            ORDER BY t.tanggal DESC
        ''')
        
        data = [['NISN', 'Nama', 'Kelas', 'Pelanggaran', 'Point', 'Tanggal', 'Guru']]
        
        for row in cursor.fetchall():
            data.append(list(row))
        
        # Create table
        table = Table(data)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        elements.append(table)
        conn.close()
        
        # Build PDF
        doc.build(elements)