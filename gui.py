import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from database import Database
from reports import ReportGenerator
from import_export import ImportExport
from settings import SettingsManager
import os

class AplikasiPelanggaran:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pelanggaran Siswa")
        self.root.geometry("1200x700")
        
        self.db = Database()
        self.report_generator = ReportGenerator(self.db)
        self.import_export = ImportExport(self.db)
        self.settings_manager = SettingsManager(self.db)
        
        self.setup_ui()
        self.load_data()
    
    def setup_ui(self):
        # Notebook (Tab)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Tab Siswa
        self.tab_siswa = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_siswa, text="Data Siswa")
        self.setup_tab_siswa()
        
        # Tab Guru
        self.tab_guru = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_guru, text="Data Guru")
        self.setup_tab_guru()
        
        # Tab Jenis Pelanggaran
        self.tab_jenis = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_jenis, text="Jenis Pelanggaran")
        self.setup_tab_jenis()
        
        # Tab Transaksi Pelanggaran
        self.tab_transaksi = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_transaksi, text="Transaksi Pelanggaran")
        self.setup_tab_transaksi()
        
        # Tab Laporan
        self.tab_laporan = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_laporan, text="Laporan")
        self.setup_tab_laporan()
        
        # Tab Setting
        self.tab_setting = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_setting, text="Setting Lembaga")
        self.setup_tab_setting()
    
    def setup_tab_siswa(self):
        # Frame input
        frame_input = ttk.LabelFrame(self.tab_siswa, text="Input Data Siswa")
        frame_input.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(frame_input, text="NISN:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.entry_nisn = ttk.Entry(frame_input)
        self.entry_nisn.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(frame_input, text="Nama:").grid(row=0, column=2, padx=5, pady=5, sticky='w')
        self.entry_nama_siswa = ttk.Entry(frame_input)
        self.entry_nama_siswa.grid(row=0, column=3, padx=5, pady=5)
        
        ttk.Label(frame_input, text="Kelas:").grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.entry_kelas = ttk.Entry(frame_input)
        self.entry_kelas.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(frame_input, text="Jurusan:").grid(row=1, column=2, padx=5, pady=5, sticky='w')
        self.entry_jurusan = ttk.Entry(frame_input)
        self.entry_jurusan.grid(row=1, column=3, padx=5, pady=5)
        
        ttk.Label(frame_input, text="Alamat:").grid(row=2, column=0, padx=5, pady=5, sticky='w')
        self.entry_alamat_siswa = ttk.Entry(frame_input)
        self.entry_alamat_siswa.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Label(frame_input, text="No. Telp:").grid(row=2, column=2, padx=5, pady=5, sticky='w')
        self.entry_telp_siswa = ttk.Entry(frame_input)
        self.entry_telp_siswa.grid(row=2, column=3, padx=5, pady=5)
        
        # Frame button
        frame_button = ttk.Frame(self.tab_siswa)
        frame_button.pack(fill='x', padx=10, pady=5)
        
        ttk.Button(frame_button, text="Tambah", command=self.tambah_siswa).pack(side='left', padx=5)
        ttk.Button(frame_button, text="Edit", command=self.edit_siswa).pack(side='left', padx=5)
        ttk.Button(frame_button, text="Hapus", command=self.hapus_siswa).pack(side='left', padx=5)
        ttk.Button(frame_button, text="Clear", command=self.clear_siswa).pack(side='left', padx=5)
        ttk.Button(frame_button, text="Import Excel", command=self.import_siswa).pack(side='left', padx=5)
        
        # Treeview
        frame_tree = ttk.Frame(self.tab_siswa)
        frame_tree.pack(fill='both', expand=True, padx=10, pady=5)
        
        columns = ('NISN', 'Nama', 'Kelas', 'Jurusan', 'Alamat', 'No. Telp')
        self.tree_siswa = ttk.Treeview(frame_tree, columns=columns, show='headings')
        
        for col in columns:
            self.tree_siswa.heading(col, text=col)
            self.tree_siswa.column(col, width=100)
        
        scrollbar = ttk.Scrollbar(frame_tree, orient='vertical', command=self.tree_siswa.yview)
        self.tree_siswa.configure(yscrollcommand=scrollbar.set)
        
        self.tree_siswa.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.tree_siswa.bind('<<TreeviewSelect>>', self.on_siswa_select)
    
    def setup_tab_guru(self):
        # Frame input
        frame_input = ttk.LabelFrame(self.tab_guru, text="Input Data Guru")
        frame_input.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(frame_input, text="NIP:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.entry_nip = ttk.Entry(frame_input)
        self.entry_nip.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(frame_input, text="Nama:").grid(row=0, column=2, padx=5, pady=5, sticky='w')
        self.entry_nama_guru = ttk.Entry(frame_input)
        self.entry_nama_guru.grid(row=0, column=3, padx=5, pady=5)
        
        ttk.Label(frame_input, text="Jabatan:").grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.entry_jabatan = ttk.Entry(frame_input)
        self.entry_jabatan.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(frame_input, text="No. Telp:").grid(row=1, column=2, padx=5, pady=5, sticky='w')
        self.entry_telp_guru = ttk.Entry(frame_input)
        self.entry_telp_guru.grid(row=1, column=3, padx=5, pady=5)
        
        # Frame button
        frame_button = ttk.Frame(self.tab_guru)
        frame_button.pack(fill='x', padx=10, pady=5)
        
        ttk.Button(frame_button, text="Tambah", command=self.tambah_guru).pack(side='left', padx=5)
        ttk.Button(frame_button, text="Edit", command=self.edit_guru).pack(side='left', padx=5)
        ttk.Button(frame_button, text="Hapus", command=self.hapus_guru).pack(side='left', padx=5)
        ttk.Button(frame_button, text="Clear", command=self.clear_guru).pack(side='left', padx=5)
        ttk.Button(frame_button, text="Import Excel", command=self.import_guru).pack(side='left', padx=5)
        
        # Treeview
        frame_tree = ttk.Frame(self.tab_guru)
        frame_tree.pack(fill='both', expand=True, padx=10, pady=5)
        
        columns = ('NIP', 'Nama', 'Jabatan', 'No. Telp')
        self.tree_guru = ttk.Treeview(frame_tree, columns=columns, show='headings')
        
        for col in columns:
            self.tree_guru.heading(col, text=col)
            self.tree_guru.column(col, width=150)
        
        scrollbar = ttk.Scrollbar(frame_tree, orient='vertical', command=self.tree_guru.yview)
        self.tree_guru.configure(yscrollcommand=scrollbar.set)
        
        self.tree_guru.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.tree_guru.bind('<<TreeviewSelect>>', self.on_guru_select)
    
    def setup_tab_jenis(self):
        # Frame input
        frame_input = ttk.LabelFrame(self.tab_jenis, text="Input Jenis Pelanggaran")
        frame_input.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(frame_input, text="Kode:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.entry_kode = ttk.Entry(frame_input)
        self.entry_kode.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(frame_input, text="Nama Pelanggaran:").grid(row=0, column=2, padx=5, pady=5, sticky='w')
        self.entry_nama_pelanggaran = ttk.Entry(frame_input)
        self.entry_nama_pelanggaran.grid(row=0, column=3, padx=5, pady=5)
        
        ttk.Label(frame_input, text="Point:").grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.entry_point = ttk.Entry(frame_input)
        self.entry_point.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(frame_input, text="Kategori:").grid(row=1, column=2, padx=5, pady=5, sticky='w')
        self.combo_kategori = ttk.Combobox(frame_input, values=["Ringan", "Sedang", "Berat"])
        self.combo_kategori.grid(row=1, column=3, padx=5, pady=5)
        
        # Frame button
        frame_button = ttk.Frame(self.tab_jenis)
        frame_button.pack(fill='x', padx=10, pady=5)
        
        ttk.Button(frame_button, text="Tambah", command=self.tambah_jenis).pack(side='left', padx=5)
        ttk.Button(frame_button, text="Edit", command=self.edit_jenis).pack(side='left', padx=5)
        ttk.Button(frame_button, text="Hapus", command=self.hapus_jenis).pack(side='left', padx=5)
        ttk.Button(frame_button, text="Clear", command=self.clear_jenis).pack(side='left', padx=5)
        
        # Treeview
        frame_tree = ttk.Frame(self.tab_jenis)
        frame_tree.pack(fill='both', expand=True, padx=10, pady=5)
        
        columns = ('ID', 'Kode', 'Nama Pelanggaran', 'Point', 'Kategori')
        self.tree_jenis = ttk.Treeview(frame_tree, columns=columns, show='headings')
        
        for col in columns:
            self.tree_jenis.heading(col, text=col)
            self.tree_jenis.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(frame_tree, orient='vertical', command=self.tree_jenis.yview)
        self.tree_jenis.configure(yscrollcommand=scrollbar.set)
        
        self.tree_jenis.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.tree_jenis.bind('<<TreeviewSelect>>', self.on_jenis_select)
    
    def setup_tab_transaksi(self):
        # Frame input
        frame_input = ttk.LabelFrame(self.tab_transaksi, text="Input Transaksi Pelanggaran")
        frame_input.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(frame_input, text="Siswa (NISN):").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.combo_siswa = ttk.Combobox(frame_input)
        self.combo_siswa.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(frame_input, text="Guru (NIP):").grid(row=0, column=2, padx=5, pady=5, sticky='w')
        self.combo_guru = ttk.Combobox(frame_input)
        self.combo_guru.grid(row=0, column=3, padx=5, pady=5)
        
        ttk.Label(frame_input, text="Jenis Pelanggaran:").grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.combo_jenis_pelanggaran = ttk.Combobox(frame_input)
        self.combo_jenis_pelanggaran.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(frame_input, text="Tanggal:").grid(row=1, column=2, padx=5, pady=5, sticky='w')
        self.entry_tanggal = ttk.Entry(frame_input)
        self.entry_tanggal.grid(row=1, column=3, padx=5, pady=5)
        
        ttk.Label(frame_input, text="Waktu:").grid(row=2, column=0, padx=5, pady=5, sticky='w')
        self.entry_waktu = ttk.Entry(frame_input)
        self.entry_waktu.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Label(frame_input, text="Keterangan:").grid(row=2, column=2, padx=5, pady=5, sticky='w')
        self.entry_keterangan = ttk.Entry(frame_input)
        self.entry_keterangan.grid(row=2, column=3, padx=5, pady=5)
        
        # Frame button
        frame_button = ttk.Frame(self.tab_transaksi)
        frame_button.pack(fill='x', padx=10, pady=5)
        
        ttk.Button(frame_button, text="Tambah", command=self.tambah_transaksi).pack(side='left', padx=5)
        ttk.Button(frame_button, text="Edit", command=self.edit_transaksi).pack(side='left', padx=5)
        ttk.Button(frame_button, text="Hapus", command=self.hapus_transaksi).pack(side='left', padx=5)
        ttk.Button(frame_button, text="Clear", command=self.clear_transaksi).pack(side='left', padx=5)
        
        # Treeview
        frame_tree = ttk.Frame(self.tab_transaksi)
        frame_tree.pack(fill='both', expand=True, padx=10, pady=5)
        
        columns = ('ID', 'NISN', 'NIP', 'Jenis Pelanggaran', 'Tanggal', 'Waktu', 'Keterangan')
        self.tree_transaksi = ttk.Treeview(frame_tree, columns=columns, show='headings')
        
        for col in columns:
            self.tree_transaksi.heading(col, text=col)
            self.tree_transaksi.column(col, width=100)
        
        scrollbar = ttk.Scrollbar(frame_tree, orient='vertical', command=self.tree_transaksi.yview)
        self.tree_transaksi.configure(yscrollcommand=scrollbar.set)
        
        self.tree_transaksi.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.tree_transaksi.bind('<<TreeviewSelect>>', self.on_transaksi_select)
    
    def setup_tab_laporan(self):
        # Frame filter
        frame_filter = ttk.LabelFrame(self.tab_laporan, text="Filter Laporan")
        frame_filter.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(frame_filter, text="Periode:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.combo_periode = ttk.Combobox(frame_filter, values=["Harian", "Mingguan", "Bulanan", "Tahunan"])
        self.combo_periode.grid(row=0, column=1, padx=5, pady=5)
        self.combo_periode.set("Harian")
        
        ttk.Label(frame_filter, text="Tanggal Mulai:").grid(row=0, column=2, padx=5, pady=5, sticky='w')
        self.entry_tgl_mulai = ttk.Entry(frame_filter)
        self.entry_tgl_mulai.grid(row=0, column=3, padx=5, pady=5)
        
        ttk.Label(frame_filter, text="Tanggal Selesai:").grid(row=0, column=4, padx=5, pady=5, sticky='w')
        self.entry_tgl_selesai = ttk.Entry(frame_filter)
        self.entry_tgl_selesai.grid(row=0, column=5, padx=5, pady=5)
        
        # Frame button
        frame_button = ttk.Frame(self.tab_laporan)
        frame_button.pack(fill='x', padx=10, pady=5)
        
        ttk.Button(frame_button, text="Tampilkan Laporan", command=self.tampilkan_laporan).pack(side='left', padx=5)
        ttk.Button(frame_button, text="Export PDF", command=self.export_pdf).pack(side='left', padx=5)
        ttk.Button(frame_button, text="Rekapitulasi", command=self.tampilkan_rekapitulasi).pack(side='left', padx=5)
        
        # Treeview laporan
        frame_tree = ttk.Frame(self.tab_laporan)
        frame_tree.pack(fill='both', expand=True, padx=10, pady=5)
        
        columns = ('ID', 'NISN', 'Nama Siswa', 'Kelas', 'Jenis Pelanggaran', 'Point', 'Tanggal', 'Guru')
        self.tree_laporan = ttk.Treeview(frame_tree, columns=columns, show='headings')
        
        for col in columns:
            self.tree_laporan.heading(col, text=col)
            self.tree_laporan.column(col, width=100)
        
        scrollbar = ttk.Scrollbar(frame_tree, orient='vertical', command=self.tree_laporan.yview)
        self.tree_laporan.configure(yscrollcommand=scrollbar.set)
        
        self.tree_laporan.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
    
    def setup_tab_setting(self):
        # Frame input
        frame_input = ttk.LabelFrame(self.tab_setting, text="Setting Lembaga")
        frame_input.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(frame_input, text="Nama Lembaga:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.entry_nama_lembaga = ttk.Entry(frame_input)
        self.entry_nama_lembaga.grid(row=0, column=1, padx=5, pady=5, sticky='ew')
        
        ttk.Label(frame_input, text="Alamat:").grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.entry_alamat_lembaga = ttk.Entry(frame_input)
        self.entry_alamat_lembaga.grid(row=1, column=1, padx=5, pady=5, sticky='ew')
        
        ttk.Label(frame_input, text="Telepon:").grid(row=2, column=0, padx=5, pady=5, sticky='w')
        self.entry_telepon_lembaga = ttk.Entry(frame_input)
        self.entry_telepon_lembaga.grid(row=2, column=1, padx=5, pady=5, sticky='ew')
        
        ttk.Label(frame_input, text="Email:").grid(row=3, column=0, padx=5, pady=5, sticky='w')
        self.entry_email_lembaga = ttk.Entry(frame_input)
        self.entry_email_lembaga.grid(row=3, column=1, padx=5, pady=5, sticky='ew')
        
        ttk.Label(frame_input, text="Logo:").grid(row=4, column=0, padx=5, pady=5, sticky='w')
        self.entry_logo_path = ttk.Entry(frame_input)
        self.entry_logo_path.grid(row=4, column=1, padx=5, pady=5, sticky='ew')
        ttk.Button(frame_input, text="Browse", command=self.browse_logo).grid(row=4, column=2, padx=5, pady=5)
        
        # Frame button
        frame_button = ttk.Frame(self.tab_setting)
        frame_button.pack(fill='x', padx=10, pady=5)
        
        ttk.Button(frame_button, text="Simpan Setting", command=self.simpan_setting).pack(side='left', padx=5)
        
        frame_input.columnconfigure(1, weight=1)
    
    def browse_logo(self):
        filename = filedialog.askopenfilename(
            title="Pilih Logo",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.gif *.bmp")]
        )
        if filename:
            self.entry_logo_path.delete(0, tk.END)
            self.entry_logo_path.insert(0, filename)
    
    def load_data(self):
        self.load_siswa()
        self.load_guru()
        self.load_jenis_pelanggaran()
        self.load_transaksi()
        self.load_setting()
        self.load_combobox_data()
    
    def load_siswa(self):
        self.tree_siswa.delete(*self.tree_siswa.get_children())
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM siswa")
        for row in cursor.fetchall():
            self.tree_siswa.insert('', 'end', values=row)
        conn.close()
    
    def load_guru(self):
        self.tree_guru.delete(*self.tree_guru.get_children())
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM guru")
        for row in cursor.fetchall():
            self.tree_guru.insert('', 'end', values=row)
        conn.close()
    
    def load_jenis_pelanggaran(self):
        self.tree_jenis.delete(*self.tree_jenis.get_children())
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM jenis_pelanggaran")
        for row in cursor.fetchall():
            self.tree_jenis.insert('', 'end', values=row)
        conn.close()
    
    def load_transaksi(self):
        self.tree_transaksi.delete(*self.tree_transaksi.get_children())
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT t.id, t.nisn, t.nip, j.nama_pelanggaran, t.tanggal, t.waktu, t.keterangan
            FROM transaksi_pelanggaran t
            JOIN jenis_pelanggaran j ON t.jenis_pelanggaran_id = j.id
        ''')
        for row in cursor.fetchall():
            self.tree_transaksi.insert('', 'end', values=row)
        conn.close()
    
    def load_setting(self):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM setting_lembaga WHERE id = 1")
        row = cursor.fetchone()
        if row:
            self.entry_nama_lembaga.delete(0, tk.END)
            self.entry_nama_lembaga.insert(0, row[1] or "")
            self.entry_alamat_lembaga.delete(0, tk.END)
            self.entry_alamat_lembaga.insert(0, row[2] or "")
            self.entry_telepon_lembaga.delete(0, tk.END)
            self.entry_telepon_lembaga.insert(0, row[3] or "")
            self.entry_email_lembaga.delete(0, tk.END)
            self.entry_email_lembaga.insert(0, row[4] or "")
            self.entry_logo_path.delete(0, tk.END)
            self.entry_logo_path.insert(0, row[5] or "")
        conn.close()
    
    def load_combobox_data(self):
        # Load data untuk combobox di transaksi
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        # Siswa
        cursor.execute("SELECT nisn FROM siswa")
        siswa_list = [row[0] for row in cursor.fetchall()]
        self.combo_siswa['values'] = siswa_list
        
        # Guru
        cursor.execute("SELECT nip FROM guru")
        guru_list = [row[0] for row in cursor.fetchall()]
        self.combo_guru['values'] = guru_list
        
        # Jenis Pelanggaran
        cursor.execute("SELECT id, nama_pelanggaran FROM jenis_pelanggaran")
        jenis_list = [f"{row[0]} - {row[1]}" for row in cursor.fetchall()]
        self.combo_jenis_pelanggaran['values'] = jenis_list
        
        conn.close()
    
    # CRUD Operations untuk Siswa
    def tambah_siswa(self):
        nisn = self.entry_nisn.get()
        nama = self.entry_nama_siswa.get()
        kelas = self.entry_kelas.get()
        jurusan = self.entry_jurusan.get()
        alamat = self.entry_alamat_siswa.get()
        no_telp = self.entry_telp_siswa.get()
        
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
        
        nisn = self.entry_nisn.get()
        nama = self.entry_nama_siswa.get()
        kelas = self.entry_kelas.get()
        jurusan = self.entry_jurusan.get()
        alamat = self.entry_alamat_siswa.get()
        no_telp = self.entry_telp_siswa.get()
        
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
        self.entry_nisn.delete(0, tk.END)
        self.entry_nama_siswa.delete(0, tk.END)
        self.entry_kelas.delete(0, tk.END)
        self.entry_jurusan.delete(0, tk.END)
        self.entry_alamat_siswa.delete(0, tk.END)
        self.entry_telp_siswa.delete(0, tk.END)
    
    def on_siswa_select(self, event):
        selected = self.tree_siswa.selection()
        if selected:
            data = self.tree_siswa.item(selected[0])['values']
            self.entry_nisn.delete(0, tk.END)
            self.entry_nisn.insert(0, data[0])
            self.entry_nama_siswa.delete(0, tk.END)
            self.entry_nama_siswa.insert(0, data[1])
            self.entry_kelas.delete(0, tk.END)
            self.entry_kelas.insert(0, data[2])
            self.entry_jurusan.delete(0, tk.END)
            self.entry_jurusan.insert(0, data[3])
            self.entry_alamat_siswa.delete(0, tk.END)
            self.entry_alamat_siswa.insert(0, data[4])
            self.entry_telp_siswa.delete(0, tk.END)
            self.entry_telp_siswa.insert(0, data[5])
    
    # CRUD Operations untuk Guru (similar pattern)
    def tambah_guru(self):
        nip = self.entry_nip.get()
        nama = self.entry_nama_guru.get()
        jabatan = self.entry_jabatan.get()
        no_telp = self.entry_telp_guru.get()
        
        if not nip or not nama:
            messagebox.showerror("Error", "NIP dan Nama harus diisi!")
            return
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO guru (nip, nama, jabatan, no_telp) VALUES (?, ?, ?, ?)",
                (nip, nama, jabatan, no_telp)
            )
            conn.commit()
            messagebox.showinfo("Sukses", "Data guru berhasil ditambahkan!")
            self.load_guru()
            self.clear_guru()
            self.load_combobox_data()
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "NIP sudah ada!")
        finally:
            conn.close()
    
    def edit_guru(self):
        selected = self.tree_guru.selection()
        if not selected:
            messagebox.showerror("Error", "Pilih guru yang akan diedit!")
            return
        
        nip = self.entry_nip.get()
        nama = self.entry_nama_guru.get()
        jabatan = self.entry_jabatan.get()
        no_telp = self.entry_telp_guru.get()
        
        if not nip or not nama:
            messagebox.showerror("Error", "NIP dan Nama harus diisi!")
            return
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "UPDATE guru SET nama=?, jabatan=?, no_telp=? WHERE nip=?",
                (nama, jabatan, no_telp, nip)
            )
            conn.commit()
            messagebox.showinfo("Sukses", "Data guru berhasil diupdate!")
            self.load_guru()
            self.clear_guru()
            self.load_combobox_data()
        except Exception as e:
            messagebox.showerror("Error", f"Terjadi kesalahan: {str(e)}")
        finally:
            conn.close()
    
    def hapus_guru(self):
        selected = self.tree_guru.selection()
        if not selected:
            messagebox.showerror("Error", "Pilih guru yang akan dihapus!")
            return
        
        nip = self.tree_guru.item(selected[0])['values'][0]
        
        if messagebox.askyesno("Konfirmasi", f"Apakah Anda yakin menghapus guru dengan NIP {nip}?"):
            conn = self.db.get_connection()
            cursor = conn.cursor()
            try:
                cursor.execute("DELETE FROM guru WHERE nip=?", (nip,))
                conn.commit()
                messagebox.showinfo("Sukses", "Data guru berhasil dihapus!")
                self.load_guru()
                self.clear_guru()
                self.load_combobox_data()
            except Exception as e:
                messagebox.showerror("Error", f"Terjadi kesalahan: {str(e)}")
            finally:
                conn.close()
    
    def clear_guru(self):
        self.entry_nip.delete(0, tk.END)
        self.entry_nama_guru.delete(0, tk.END)
        self.entry_jabatan.delete(0, tk.END)
        self.entry_telp_guru.delete(0, tk.END)
    
    def on_guru_select(self, event):
        selected = self.tree_guru.selection()
        if selected:
            data = self.tree_guru.item(selected[0])['values']
            self.entry_nip.delete(0, tk.END)
            self.entry_nip.insert(0, data[0])
            self.entry_nama_guru.delete(0, tk.END)
            self.entry_nama_guru.insert(0, data[1])
            self.entry_jabatan.delete(0, tk.END)
            self.entry_jabatan.insert(0, data[2])
            self.entry_telp_guru.delete(0, tk.END)
            self.entry_telp_guru.insert(0, data[3])
    
    # CRUD Operations untuk Jenis Pelanggaran
    def tambah_jenis(self):
        kode = self.entry_kode.get()
        nama_pelanggaran = self.entry_nama_pelanggaran.get()
        point = self.entry_point.get()
        kategori = self.combo_kategori.get()
        
        if not all([kode, nama_pelanggaran, point, kategori]):
            messagebox.showerror("Error", "Semua field harus diisi!")
            return
        
        try:
            point = int(point)
        except ValueError:
            messagebox.showerror("Error", "Point harus berupa angka!")
            return
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO jenis_pelanggaran (kode, nama_pelanggaran, point, kategori) VALUES (?, ?, ?, ?)",
                (kode, nama_pelanggaran, point, kategori)
            )
            conn.commit()
            messagebox.showinfo("Sukses", "Jenis pelanggaran berhasil ditambahkan!")
            self.load_jenis_pelanggaran()
            self.clear_jenis()
            self.load_combobox_data()
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Kode sudah ada!")
        finally:
            conn.close()
    
    def edit_jenis(self):
        selected = self.tree_jenis.selection()
        if not selected:
            messagebox.showerror("Error", "Pilih jenis pelanggaran yang akan diedit!")
            return
        
        jenis_id = self.tree_jenis.item(selected[0])['values'][0]
        kode = self.entry_kode.get()
        nama_pelanggaran = self.entry_nama_pelanggaran.get()
        point = self.entry_point.get()
        kategori = self.combo_kategori.get()
        
        if not all([kode, nama_pelanggaran, point, kategori]):
            messagebox.showerror("Error", "Semua field harus diisi!")
            return
        
        try:
            point = int(point)
        except ValueError:
            messagebox.showerror("Error", "Point harus berupa angka!")
            return
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "UPDATE jenis_pelanggaran SET kode=?, nama_pelanggaran=?, point=?, kategori=? WHERE id=?",
                (kode, nama_pelanggaran, point, kategori, jenis_id)
            )
            conn.commit()
            messagebox.showinfo("Sukses", "Jenis pelanggaran berhasil diupdate!")
            self.load_jenis_pelanggaran()
            self.clear_jenis()
            self.load_combobox_data()
        except Exception as e:
            messagebox.showerror("Error", f"Terjadi kesalahan: {str(e)}")
        finally:
            conn.close()
    
    def hapus_jenis(self):
        selected = self.tree_jenis.selection()
        if not selected:
            messagebox.showerror("Error", "Pilih jenis pelanggaran yang akan dihapus!")
            return
        
        jenis_id = self.tree_jenis.item(selected[0])['values'][0]
        
        if messagebox.askyesno("Konfirmasi", "Apakah Anda yakin menghapus jenis pelanggaran ini?"):
            conn = self.db.get_connection()
            cursor = conn.cursor()
            try:
                cursor.execute("DELETE FROM jenis_pelanggaran WHERE id=?", (jenis_id,))
                conn.commit()
                messagebox.showinfo("Sukses", "Jenis pelanggaran berhasil dihapus!")
                self.load_jenis_pelanggaran()
                self.clear_jenis()
                self.load_combobox_data()
            except Exception as e:
                messagebox.showerror("Error", f"Terjadi kesalahan: {str(e)}")
            finally:
                conn.close()
    
    def clear_jenis(self):
        self.entry_kode.delete(0, tk.END)
        self.entry_nama_pelanggaran.delete(0, tk.END)
        self.entry_point.delete(0, tk.END)
        self.combo_kategori.set('')
    
    def on_jenis_select(self, event):
        selected = self.tree_jenis.selection()
        if selected:
            data = self.tree_jenis.item(selected[0])['values']
            self.entry_kode.delete(0, tk.END)
            self.entry_kode.insert(0, data[1])
            self.entry_nama_pelanggaran.delete(0, tk.END)
            self.entry_nama_pelanggaran.insert(0, data[2])
            self.entry_point.delete(0, tk.END)
            self.entry_point.insert(0, data[3])
            self.combo_kategori.set(data[4])
    
    # CRUD Operations untuk Transaksi Pelanggaran
    def tambah_transaksi(self):
        nisn = self.combo_siswa.get()
        nip = self.combo_guru.get()
        jenis_text = self.combo_jenis_pelanggaran.get()
        tanggal = self.entry_tanggal.get()
        waktu = self.entry_waktu.get()
        keterangan = self.entry_keterangan.get()
        
        if not all([nisn, nip, jenis_text, tanggal, waktu]):
            messagebox.showerror("Error", "Semua field harus diisi!")
            return
        
        # Extract jenis_pelanggaran_id from combobox text
        try:
            jenis_pelanggaran_id = int(jenis_text.split(' - ')[0])
        except (ValueError, IndexError):
            messagebox.showerror("Error", "Format jenis pelanggaran tidak valid!")
            return
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO transaksi_pelanggaran (nisn, nip, jenis_pelanggaran_id, tanggal, waktu, keterangan) VALUES (?, ?, ?, ?, ?, ?)",
                (nisn, nip, jenis_pelanggaran_id, tanggal, waktu, keterangan)
            )
            conn.commit()
            messagebox.showinfo("Sukses", "Transaksi pelanggaran berhasil ditambahkan!")
            self.load_transaksi()
            self.clear_transaksi()
        except Exception as e:
            messagebox.showerror("Error", f"Terjadi kesalahan: {str(e)}")
        finally:
            conn.close()
    
    def edit_transaksi(self):
        selected = self.tree_transaksi.selection()
        if not selected:
            messagebox.showerror("Error", "Pilih transaksi yang akan diedit!")
            return
        
        transaksi_id = self.tree_transaksi.item(selected[0])['values'][0]
        nisn = self.combo_siswa.get()
        nip = self.combo_guru.get()
        jenis_text = self.combo_jenis_pelanggaran.get()
        tanggal = self.entry_tanggal.get()
        waktu = self.entry_waktu.get()
        keterangan = self.entry_keterangan.get()
        
        if not all([nisn, nip, jenis_text, tanggal, waktu]):
            messagebox.showerror("Error", "Semua field harus diisi!")
            return
        
        try:
            jenis_pelanggaran_id = int(jenis_text.split(' - ')[0])
        except (ValueError, IndexError):
            messagebox.showerror("Error", "Format jenis pelanggaran tidak valid!")
            return
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "UPDATE transaksi_pelanggaran SET nisn=?, nip=?, jenis_pelanggaran_id=?, tanggal=?, waktu=?, keterangan=? WHERE id=?",
                (nisn, nip, jenis_pelanggaran_id, tanggal, waktu, keterangan, transaksi_id)
            )
            conn.commit()
            messagebox.showinfo("Sukses", "Transaksi pelanggaran berhasil diupdate!")
            self.load_transaksi()
            self.clear_transaksi()
        except Exception as e:
            messagebox.showerror("Error", f"Terjadi kesalahan: {str(e)}")
        finally:
            conn.close()
    
    def hapus_transaksi(self):
        selected = self.tree_transaksi.selection()
        if not selected:
            messagebox.showerror("Error", "Pilih transaksi yang akan dihapus!")
            return
        
        transaksi_id = self.tree_transaksi.item(selected[0])['values'][0]
        
        if messagebox.askyesno("Konfirmasi", "Apakah Anda yakin menghapus transaksi ini?"):
            conn = self.db.get_connection()
            cursor = conn.cursor()
            try:
                cursor.execute("DELETE FROM transaksi_pelanggaran WHERE id=?", (transaksi_id,))
                conn.commit()
                messagebox.showinfo("Sukses", "Transaksi pelanggaran berhasil dihapus!")
                self.load_transaksi()
                self.clear_transaksi()
            except Exception as e:
                messagebox.showerror("Error", f"Terjadi kesalahan: {str(e)}")
            finally:
                conn.close()
    
    def clear_transaksi(self):
        self.combo_siswa.set('')
        self.combo_guru.set('')
        self.combo_jenis_pelanggaran.set('')
        self.entry_tanggal.delete(0, tk.END)
        self.entry_waktu.delete(0, tk.END)
        self.entry_keterangan.delete(0, tk.END)
    
    def on_transaksi_select(self, event):
        selected = self.tree_transaksi.selection()
        if selected:
            data = self.tree_transaksi.item(selected[0])['values']
            self.combo_siswa.set(data[1])
            self.combo_guru.set(data[2])
            self.combo_jenis_pelanggaran.set(data[3])
            self.entry_tanggal.delete(0, tk.END)
            self.entry_tanggal.insert(0, data[4])
            self.entry_waktu.delete(0, tk.END)
            self.entry_waktu.insert(0, data[5])
            self.entry_keterangan.delete(0, tk.END)
            self.entry_keterangan.insert(0, data[6])
    
    # Laporan dan Rekapitulasi
    def tampilkan_laporan(self):
        periode = self.combo_periode.get()
        tgl_mulai = self.entry_tgl_mulai.get()
        tgl_selesai = self.entry_tgl_selesai.get()
        
        self.tree_laporan.delete(*self.tree_laporan.get_children())
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        query = '''
            SELECT t.id, s.nisn, s.nama, s.kelas, j.nama_pelanggaran, j.point, t.tanggal, g.nama
            FROM transaksi_pelanggaran t
            JOIN siswa s ON t.nisn = s.nisn
            JOIN guru g ON t.nip = g.nip
            JOIN jenis_pelanggaran j ON t.jenis_pelanggaran_id = j.id
        '''
        
        params = []
        if tgl_mulai and tgl_selesai:
            query += " WHERE t.tanggal BETWEEN ? AND ?"
            params = [tgl_mulai, tgl_selesai]
        
        cursor.execute(query, params)
        for row in cursor.fetchall():
            self.tree_laporan.insert('', 'end', values=row)
        
        conn.close()
    
    def tampilkan_rekapitulasi(self):
        periode = self.combo_periode.get()
        tgl_mulai = self.entry_tgl_mulai.get()
        tgl_selesai = self.entry_tgl_selesai.get()
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        query = '''
            SELECT s.nisn, s.nama, s.kelas, COUNT(t.id) as jumlah_pelanggaran, SUM(j.point) as total_point
            FROM siswa s
            LEFT JOIN transaksi_pelanggaran t ON s.nisn = t.nisn
            LEFT JOIN jenis_pelanggaran j ON t.jenis_pelanggaran_id = j.id
        '''
        
        params = []
        if tgl_mulai and tgl_selesai:
            query += " WHERE t.tanggal BETWEEN ? AND ?"
            params = [tgl_mulai, tgl_selesai]
        
        query += " GROUP BY s.nisn, s.nama, s.kelas ORDER BY total_point DESC"
        
        cursor.execute(query, params)
        results = cursor.fetchall()
        conn.close()
        
        # Tampilkan rekapitulasi di messagebox
        rekapitulasi = "REKAPITULASI PELANGGARAN SISWA\n"
        rekapitulasi += "=" * 50 + "\n"
        rekapitulasi += "NISN\tNama\tKelas\tJumlah\tTotal Point\n"
        rekapitulasi += "-" * 50 + "\n"
        
        for row in results:
            rekapitulasi += f"{row[0]}\t{row[1]}\t{row[2]}\t{row[3]}\t{row[4] or 0}\n"
        
        messagebox.showinfo("Rekapitulasi", rekapitulasi)
    
    def export_pdf(self):
        filename = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")]
        )
        if filename:
            self.report_generator.generate_pdf_report(filename)
            messagebox.showinfo("Sukses", f"Laporan berhasil diexport ke {filename}")
    
    # Import Data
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
    
    # Setting Lembaga
    def simpan_setting(self):
        nama_lembaga = self.entry_nama_lembaga.get()
        alamat = self.entry_alamat_lembaga.get()
        telepon = self.entry_telepon_lembaga.get()
        email = self.entry_email_lembaga.get()
        logo_path = self.entry_logo_path.get()
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('''
                UPDATE setting_lembaga 
                SET nama_lembaga=?, alamat=?, telepon=?, email=?, logo_path=?
                WHERE id=1
            ''', (nama_lembaga, alamat, telepon, email, logo_path))
            conn.commit()
            messagebox.showinfo("Sukses", "Setting lembaga berhasil disimpan!")
        except Exception as e:
            messagebox.showerror("Error", f"Terjadi kesalahan: {str(e)}")
        finally:
            conn.close()