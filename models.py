from dataclasses import dataclass
from datetime import datetime

@dataclass
class Siswa:
    nisn: str
    nama: str
    kelas: str
    jurusan: str
    alamat: str
    no_telp: str

@dataclass
class Guru:
    nip: str
    nama: str
    jabatan: str
    no_telp: str

@dataclass
class JenisPelanggaran:
    id: int
    kode: str
    nama_pelanggaran: str
    point: int
    kategori: str

@dataclass
class TransaksiPelanggaran:
    id: int
    nisn: str
    nip: str
    jenis_pelanggaran_id: int
    tanggal: str
    waktu: str
    keterangan: str

@dataclass
class SettingLembaga:
    id: int
    nama_lembaga: str
    alamat: str
    telepon: str
    email: str
    logo_path: str