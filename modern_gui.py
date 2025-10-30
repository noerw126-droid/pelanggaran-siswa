import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from database import Database
from reports import ReportGenerator
from import_export import ImportExport
from settings import SettingsManager
import sqlite3
from datetime import datetime

class ModernPelanggaranApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pelanggaran Siswa - Modern UI")
        self.root.geometry("1400x800")
        self.root.configure(bg='#f0f2f5')
        
        # Set theme
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.configure_styles()
        
        self.db = Database()
        self.report_generator = ReportGenerator(self.db)
        self.import_export = ImportExport(self.db)
        self.settings_manager = SettingsManager(self.db)
        
        self.current_page = "dashboard"
        self.setup_ui()
        self.load_data()
        
    def configure_styles(self):
        """Configure custom styles for modern look"""
        self.style.configure('Modern.TFrame', background='#f0f2f5')
        self.style.configure('Card.TFrame', background='white', relief='raised', borderwidth=1)
        self.style.configure('Title.TLabel', background='#f0f2f5', font=('Arial', 16, 'bold'))
        self.style.configure('Subtitle.TLabel', background='#f0f2f5', font=('Arial', 12))
        self.style.configure('CardTitle.TLabel', background='white', font=('Arial', 12, 'bold'))
        
        # Button styles
        self.style.configure('Primary.TButton', background='#007bff', foreground='white', 
                           font=('Arial', 10, 'bold'), borderwidth=0, focuscolor='none')
        self.style.map('Primary.TButton', 
                      background=[('active', '#0056b3'), ('pressed', '#004085')])
        
        self.style.configure('Secondary.TButton', background='#6c757d', foreground='white',
                           font=('Arial', 10), borderwidth=0)
        self.style.map('Secondary.TButton',
                      background=[('active', '#545b62'), ('pressed', '#3d4348')])
        
        self.style.configure('Success.TButton', background='#28a745', foreground='white',
                           font=('Arial', 10), borderwidth=0)
        self.style.map('Success.TButton',
                      background=[('active', '#1e7e34'), ('pressed', '#155724')])
        
        # Entry styles
        self.style.configure('Modern.TEntry', borderwidth=1, relief='solid', 
                           padding=(8, 6), background='white')
        
    def setup_ui(self):
        """Setup modern UI layout"""
        # Main container
        self.main_container = ttk.Frame(self.root, style='Modern.TFrame')
        self.main_container.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Header
        self.create_header()
        
        # Content area
        self.content_frame = ttk.Frame(self.main_container, style='Modern.TFrame')
        self.content_frame.pack(fill='both', expand=True, pady=(20, 0))
        
        # Show dashboard initially
        self.show_dashboard()
        
    def create_header(self):
        """Create modern header with navigation"""
        header_frame = ttk.Frame(self.main_container, style='Modern.TFrame')
        header_frame.pack(fill='x', pady=(0, 20))
        
        # Logo and title
        title_frame = ttk.Frame(header_frame, style='Modern.TFrame')
        title_frame.pack(side='left')
        
        ttk.Label(title_frame, text="🏫", font=('Arial', 24), 
                 background='#f0f2f5').pack(side='left', padx=(0, 10))
        
        ttk.Label(title_frame, text="Sistem Pelanggaran Siswa", 
                 style='Title.TLabel').pack(side='left')
        
        # Navigation buttons
        nav_frame = ttk.Frame(header_frame, style='Modern.TFrame')
        nav_frame.pack(side='right')
        
        nav_buttons = [
            ("📊 Dashboard", "dashboard", 'Primary.TButton'),
            ("👨‍🎓 Siswa", "siswa", 'Secondary.TButton'),
            ("👨‍🏫 Guru", "guru", 'Secondary.TButton'),
            ("⚡ Pelanggaran", "pelanggaran", 'Secondary.TButton'),
            ("📝 Transaksi", "transaksi", 'Secondary.TButton'),
            ("📈 Laporan", "laporan", 'Secondary.TButton'),
            ("⚙️ Setting", "setting", 'Secondary.TButton')
        ]
        
        for text, page, style in nav_buttons:
            btn = ttk.Button(nav_frame, text=text, style=style,
                           command=lambda p=page: self.show_page(p))
            btn.pack(side='left', padx=5)
            
    def show_page(self, page):
        """Show specific page"""
        self.current_page = page
        self.clear_content()
        
        if page == "dashboard":
            self.show_dashboard()
        elif page == "siswa":
            self.show_siswa()
        elif page == "guru":
            self.show_guru()
        elif page == "pelanggaran":
            self.show_jenis_pelanggaran()
        elif page == "transaksi":
            self.show_transaksi()
        elif page == "laporan":
            self.show_laporan()
        elif page == "setting":
            self.show_setting()
            
    def clear_content(self):
        """Clear content frame"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
            
    def show_dashboard(self):
        """Show dashboard with statistics"""
        # Statistics cards
        stats_frame = ttk.Frame(self.content_frame, style='Modern.TFrame')
        stats_frame.pack(fill='x', pady=(0, 20))
        
        # Get statistics
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM siswa")
        total_siswa = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM guru")
        total_guru = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM transaksi_pelanggaran WHERE date(tanggal) = date('now')")
        pelanggaran_hari_ini = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM transaksi_pelanggaran")
        total_pelanggaran = cursor.fetchone()[0]
        
        conn.close()
        
        stats_data = [
            ("👨‍🎓 Total Siswa", total_siswa, "#007bff"),
            ("👨‍🏫 Total Guru", total_guru, "#28a745"),
            ("⚡ Pelanggaran Hari Ini", pelanggaran_hari_ini, "#dc3545"),
            ("📊 Total Pelanggaran", total_pelanggaran, "#ffc107")
        ]
        
        for i, (title, value, color) in enumerate(stats_data):
            card = self.create_stat_card(stats_frame, title, value, color)
            card.grid(row=0, column=i, padx=10, sticky='ew')
            stats_frame.columnconfigure(i, weight=1)
        
        # Recent transactions
        recent_frame = ttk.LabelFrame(self.content_frame, text="📋 Transaksi Terbaru", 
                                    style='Card.TFrame')
        recent_frame.pack(fill='both', expand=True)
        
        columns = ('ID', 'Siswa', 'Pelanggaran', 'Point', 'Tanggal', 'Guru')
        self.recent_tree = ttk.Treeview(recent_frame, columns=columns, show='headings', height=8)
        
        for col in columns:
            self.recent_tree.heading(col, text=col)
            self.recent_tree.column(col, width=100)
        
        scrollbar = ttk.Scrollbar(recent_frame, orient='vertical', command=self.recent_tree.yview)
        self.recent_tree.configure(yscrollcommand=scrollbar.set)
        
        self.recent_tree.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        scrollbar.pack(side='right', fill='y', pady=10)
        
        self.load_recent_transactions()
        
    def create_stat_card(self, parent, title, value, color):
        """Create a statistics card"""
        card = ttk.Frame(parent, style='Card.TFrame')
        card.configure(relief='raised', borderwidth=1)
        
        # Content frame
        content = ttk.Frame(card, style='Card.TFrame')
        content.pack(fill='both', expand=True, padx=20, pady=20)
        
        ttk.Label(content, text=title, style='CardTitle.TLabel').pack(anchor='w')
        ttk.Label(content, text=str(value), font=('Arial', 24, 'bold'), 
                 background='white', foreground=color).pack(anchor='w', pady=(5, 0))
        
        return card
        
    def show_siswa(self):
        """Show siswa management page"""
        # Header
        header_frame = ttk.Frame(self.content_frame, style='Modern.TFrame')
        header_frame.pack(fill='x', pady=(0, 20))
        
        ttk.Label(header_frame, text="👨‍🎓 Manajemen Data Siswa", 
                 style='Title.TLabel').pack(side='left')
        
        # Quick actions
        action_frame = ttk.Frame(header_frame, style='Modern.TFrame')
        action_frame.pack(side='right')
        
        ttk.Button(action_frame, text="📥 Import Excel", 
                  command=self.import_siswa, style='Success.TButton').pack(side='left', padx=5)
        
        # Main content
        main_content = ttk.Frame(self.content_frame, style='Modern.TFrame')
        main_content.pack(fill='both', expand=True)
        
        # Form frame
        form_frame = ttk.LabelFrame(main_content, text="✏️ Form Data Siswa", 
                                  style='Card.TFrame')
        form_frame.pack(fill='x', pady=(0, 20))
        
        # Form inputs
        form_grid = ttk.Frame(form_frame, style='Card.TFrame')
        form_grid.pack(fill='x', padx=20, pady=20)
        
        labels = ["NISN:", "Nama:", "Kelas:", "Jurusan:", "Alamat:", "No. Telp:"]
        self.siswa_entries = {}
        
        for i, label in enumerate(labels):
            ttk.Label(form_grid, text=label, background='white').grid(
                row=i//2, column=(i%2)*2, padx=5, pady=5, sticky='w')
            
            entry = ttk.Entry(form_grid, style='Modern.TEntry', width=25)
            entry.grid(row=i//2, column=(i%2)*2+1, padx=5, pady=5, sticky='ew')
            self.siswa_entries[label[:-1].lower().replace(' ', '_')] = entry
            
            form_grid.columnconfigure((i%2)*2+1, weight=1)
        
        # Buttons
        btn_frame = ttk.Frame(form_frame, style='Card.TFrame')
        btn_frame.pack(fill='x', padx=20, pady=(0, 10))
        
        ttk.Button(btn_frame, text="➕ Tambah", command=self.tambah_siswa, 
                  style='Primary.TButton').pack(side='left', padx=5)
        ttk.Button(btn_frame, text="✏️ Edit", command=self.edit_siswa,
                  style='Secondary.TButton').pack(side='left', padx=5)
        ttk.Button(btn_frame, text="🗑️ Hapus", command=self.hapus_siswa,
                  style='Secondary.TButton').pack(side='left', padx=5)
        ttk.Button(btn_frame, text="🧹 Clear", command=self.clear_siswa,
                  style='Secondary.TButton').pack(side='left', padx=5)
        
        # Data table
        table_frame = ttk.LabelFrame(main_content, text="📋 Data Siswa", 
                                   style='Card.TFrame')
        table_frame.pack(fill='both', expand=True)
        
        columns = ('NISN', 'Nama', 'Kelas', 'Jurusan', 'Alamat', 'No. Telp')
        self.tree_siswa = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.tree_siswa.heading(col, text=col)
            self.tree_siswa.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.tree_siswa.yview)
        self.tree_siswa.configure(yscrollcommand=scrollbar.set)
        
        self.tree_siswa.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        scrollbar.pack(side='right', fill='y', pady=10)
        
        self.tree_siswa.bind('<<TreeviewSelect>>', self.on_siswa_select)
        
    def show_guru(self):
        """Show guru management page"""
        # Similar structure to siswa page but for guru
        header_frame = ttk.Frame(self.content_frame, style='Modern.TFrame')
        header_frame.pack(fill='x', pady=(0, 20))
        
        ttk.Label(header_frame, text="👨‍🏫 Manajemen Data Guru", 
                 style='Title.TLabel').pack(side='left')
        
        action_frame = ttk.Frame(header_frame, style='Modern.TFrame')
        action_frame.pack(side='right')
        
        ttk.Button(action_frame, text="📥 Import Excel", 
                  command=self.import_guru, style='Success.TButton').pack(side='left', padx=5)
        
        main_content = ttk.Frame(self.content_frame, style='Modern.TFrame')
        main_content.pack(fill='both', expand=True)
        
        # Form frame
        form_frame = ttk.LabelFrame(main_content, text="✏️ Form Data Guru", 
                                  style='Card.TFrame')
        form_frame.pack(fill='x', pady=(0, 20))
        
        form_grid = ttk.Frame(form_frame, style='Card.TFrame')
        form_grid.pack(fill='x', padx=20, pady=20)
        
        labels = ["NIP:", "Nama:", "Jabatan:", "No. Telp:"]
        self.guru_entries = {}
        
        for i, label in enumerate(labels):
            ttk.Label(form_grid, text=label, background='white').grid(
                row=i//2, column=(i%2)*2, padx=5, pady=5, sticky='w')
            
            entry = ttk.Entry(form_grid, style='Modern.TEntry', width=25)
            entry.grid(row=i//2, column=(i%2)*2+1, padx=5, pady=5, sticky='ew')
            self.guru_entries[label[:-1].lower().replace(' ', '_')] = entry
            
            form_grid.columnconfigure((i%2)*2+1, weight=1)
        
        # Buttons
        btn_frame = ttk.Frame(form_frame, style='Card.TFrame')
        btn_frame.pack(fill='x', padx=20, pady=(0, 10))
        
        ttk.Button(btn_frame, text="➕ Tambah", command=self.tambah_guru, 
                  style='Primary.TButton').pack(side='left', padx=5)
        ttk.Button(btn_frame, text="✏️ Edit", command=self.edit_guru,
                  style='Secondary.TButton').pack(side='left', padx=5)
        ttk.Button(btn_frame, text="🗑️ Hapus", command=self.hapus_guru,
                  style='Secondary.TButton').pack(side='left', padx=5)
        ttk.Button(btn_frame, text="🧹 Clear", command=self.clear_guru,
                  style='Secondary.TButton').pack(side='left', padx=5)
        
        # Table frame
        table_frame = ttk.LabelFrame(main_content, text="📋 Data Guru", 
                                   style='Card.TFrame')
        table_frame.pack(fill='both', expand=True)
        
        columns = ('NIP', 'Nama', 'Jabatan', 'No. Telp')
        self.tree_guru = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.tree_guru.heading(col, text=col)
            self.tree_guru.column(col, width=150)
        
        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.tree_guru.yview)
        self.tree_guru.configure(yscrollcommand=scrollbar.set)
        
        self.tree_guru.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        scrollbar.pack(side='right', fill='y', pady=10)
        
        self.tree_guru.bind('<<TreeviewSelect>>', self.on_guru_select)
    
    def show_jenis_pelanggaran(self):
        """Show jenis pelanggaran page"""
        # Implementation similar to siswa/guru pages
        pass
    
    def show_transaksi(self):
        """Show transaksi page"""
        # Implementation similar to siswa/guru pages
        pass
    
    def show_laporan(self):
        """Show laporan page"""
        # Implementation similar to siswa/guru pages
        pass
    
    def show_setting(self):
        """Show setting page"""
        # Implementation similar to siswa/guru pages
        pass

    # CRUD Methods (similar to previous implementation but adapted for new UI)
    def load_data(self):
        self.load_siswa()
        self.load_guru()
        self.load_jenis_pelanggaran()
        self.load_transaksi()
        self.load_setting()
        self.load_combobox_data()
    
    def load_siswa(self):
        if hasattr(self, 'tree_siswa'):
            self.tree_siswa.delete(*self.tree_siswa.get_children())
            conn = self.db.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM siswa")
            for row in cursor.fetchall():
                self.tree_siswa.insert('', 'end', values=row)
            conn.close()
    
    def load_guru(self):
        if hasattr(self, 'tree_guru'):
            self.tree_guru.delete(*self.tree_guru.get_children())
            conn = self.db.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM guru")
            for row in cursor.fetchall():
                self.tree_guru.insert('', 'end', values=row)
            conn.close()
    
    def load_recent_transactions(self):
        if hasattr(self, 'recent_tree'):
            self.recent_tree.delete(*self.recent_tree.get_children())
            conn = self.db.get_connection()
            cursor = conn.cursor()
            cursor.execute('''
                SELECT t.id, s.nama, j.nama_pelanggaran, j.point, t.tanggal, g.nama
                FROM transaksi_pelanggaran t
                JOIN siswa s ON t.nisn = s.nisn
                JOIN guru g ON t.nip = g.nip
                JOIN jenis_pelanggaran j ON t.jenis_pelanggaran_id = j.id
                ORDER BY t.tanggal DESC LIMIT 10
            ''')
            for row in cursor.fetchall():
                self.recent_tree.insert('', 'end', values=row)
            conn.close()

    # CRUD operations for Siswa (adapted from previous implementation)
    def tambah_siswa(self):
        nisn = self.siswa_entries['nisn'].get()
        nama = self.siswa_entries['nama'].get()
        kelas = self.siswa_entries['kelas'].get()
        jurusan = self.siswa_entries['jurusan'].get()
        alamat = self.siswa_entries['alamat'].get()
        no_telp = self.siswa_entries['no._telp'].get()
        
        if not nisn or not nama:
            messagebox.showerror("Error", "NISN dan Nama harus diisi!")
            return
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO siswa (nisn, nama, kelas, jurusan, alamat, no_telp) VALUES (?, ?, ?, ?, ?, ?)",
                (nisn, nama, kelas, jurusan, alamat, no_telp)
            )
            conn.commit()
            messagebox.showinfo("Sukses", "Data siswa berhasil ditambahkan!")
            self.load_siswa()
            self.clear_siswa()
            self.load_combobox_data()
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "NISN sudah ada!")
        finally:
            conn.close()

    def edit_siswa(self):
        selected = self.tree_siswa.selection()
        if not selected:
            messagebox.showerror("Error", "Pilih siswa yang akan diedit!")
            return
        
        nisn = self.siswa_entries['nisn'].get()
        nama = self.siswa_entries['nama'].get()
        kelas = self.siswa_entries['kelas'].get()
        jurusan = self.siswa_entries['jurusan'].get()
        alamat = self.siswa_entries['alamat'].get()
        no_telp = self.siswa_entries['no._telp'].get()
        
        if not nisn or not nama:
            messagebox.showerror("Error", "NISN dan Nama harus diisi!")
            return
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "UPDATE siswa SET nama=?, kelas=?, jurusan=?, alamat=?, no_telp=? WHERE nisn=?",
                (nama, kelas, jurusan, alamat, no_telp, nisn)
            )
            conn.commit()
            messagebox.showinfo("Sukses", "Data siswa berhasil diupdate!")
            self.load_siswa()
            self.clear_siswa()
            self.load_combobox_data()
        except Exception as e:
            messagebox.showerror("Error", f"Terjadi kesalahan: {str(e)}")
        finally:
            conn.close()

    def hapus_siswa(self):
        selected = self.tree_siswa.selection()
        if not selected:
            messagebox.showerror("Error", "Pilih siswa yang akan dihapus!")
            return
        
        nisn = self.tree_siswa.item(selected[0])['values'][0]
        
        if messagebox.askyesno("Konfirmasi", f"Apakah Anda yakin menghapus siswa dengan NISN {nisn}?"):
            conn = self.db.get_connection()
            cursor = conn.cursor()
            try:
                cursor.execute("DELETE FROM siswa WHERE nisn=?", (nisn,))
                conn.commit()
                messagebox.showinfo("Sukses", "Data siswa berhasil dihapus!")
                self.load_siswa()
                self.clear_siswa()
                self.load_combobox_data()
            except Exception as e:
                messagebox.showerror("Error", f"Terjadi kesalahan: {str(e)}")
            finally:
                conn.close()

    def clear_siswa(self):
        for entry in self.siswa_entries.values():
            entry.delete(0, tk.END)

    def on_siswa_select(self, event):
        selected = self.tree_siswa.selection()
        if selected:
            data = self.tree_siswa.item(selected[0])['values']
            self.clear_siswa()
            
            entries = ['nisn', 'nama', 'kelas', 'jurusan', 'alamat', 'no._telp']
            for i, entry_key in enumerate(entries):
                self.siswa_entries[entry_key].insert(0, data[i])

    # Similar methods for Guru, Jenis Pelanggaran, etc.
    def tambah_guru(self):
        # Implementation similar to tambah_siswa
        pass

    def edit_guru(self):
        # Implementation similar to edit_siswa
        pass

    def hapus_guru(self):
        # Implementation similar to hapus_siswa
        pass

    def clear_guru(self):
        for entry in self.guru_entries.values():
            entry.delete(0, tk.END)

    def on_guru_select(self, event):
        selected = self.tree_guru.selection()
        if selected:
            data = self.tree_guru.item(selected[0])['values']
            self.clear_guru()
            
            entries = ['nip', 'nama', 'jabatan', 'no._telp']
            for i, entry_key in enumerate(entries):
                self.guru_entries[entry_key].insert(0, data[i])

    def import_siswa(self):
        filename = filedialog.askopenfilename(
            title="Import Data Siswa",
            filetypes=[("Excel files", "*.xlsx")]
        )
        if filename:
            try:
                self.import_export.import_siswa_from_excel(filename)
                messagebox.showinfo("Sukses", "Data siswa berhasil diimport!")
                self.load_siswa()
                self.load_combobox_data()
            except Exception as e:
                messagebox.showerror("Error", f"Gagal import data: {str(e)}")

    def import_guru(self):
        filename = filedialog.askopenfilename(
            title="Import Data Guru",
            filetypes=[("Excel files", "*.xlsx")]
        )
        if filename:
            try:
                self.import_export.import_guru_from_excel(filename)
                messagebox.showinfo("Sukses", "Data guru berhasil diimport!")
                self.load_guru()
                self.load_combobox_data()
            except Exception as e:
                messagebox.showerror("Error", f"Gagal import data: {str(e)}")

    def load_combobox_data(self):
        # Load data untuk combobox (jika ada)
        pass

    def load_jenis_pelanggaran(self):
        pass

    def load_transaksi(self):
        pass

    def load_setting(self):
        pass