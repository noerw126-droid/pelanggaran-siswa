import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
from modern_gui import ModernPelanggaranApp

def main():
    # Inisialisasi database
    db = Database()
    
    # Membuat aplikasi GUI modern
    root = tk.Tk()
    app = ModernPelanggaranApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()