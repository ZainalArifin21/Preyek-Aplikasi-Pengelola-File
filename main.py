import tkinter as tk
from tkinter import filedialog

gambar_dipilih = []

#Fungsi memilih gambar
def pilih_gambar():
    global gambar_dipilih

    gambar_dipilih = filedialog.askopenfilenames(
        title="Pilih Gambar",
        filetypes=[
            ("File Gambar", "*.png *.jpg *.jpeg *.webp *.bmp")
        ]
    )

    daftar_gambar.delete(0, tk.END)

    for gambar in gambar_dipilih:
        nama_gambar = gambar.split("/")[-1]
        daftar_gambar.insert(tk.END, nama_gambar)

    print(gambar_dipilih)

#Membuat jendela utama
window = tk.Tk()

#Mengatur judul aplikasi
window.title("Image Resizer")

#Mengatur ukuran jendela
window.geometry("600x400")

#Membuat judul aplikasi
judul = tk.Label(
    window,
    text="IMAGE RESIZER",
    font=("Arial", 20, "bold")
)

judul.pack(pady=20)

#Membuat keterangan
keterangan = tk.Label(
    window,
    text="Aplikasi Pengubah Ukuran Gambar",
    font=("Arial", 11)
)

keterangan.pack()

#Membuat tombol pilih gambar 
tombol_pilih = tk.Button(
    window,
    text="Pilih Gambar",
    command=pilih_gambar
)

tombol_pilih.pack(pady=20)

#Membuat Label daftar gambar
label_daftar = tk.Label(
    window,
    text="Gambar yang dipilih:",
    font=("Arial", 11, "bold")
)

label_daftar.pack()

#Membuat daftar gambar
daftar_gambar = tk.Listbox(
    window,
    width=65,
    height=8
)

daftar_gambar.pack(pady=10)

#Menjalankan aplikasi
window.mainloop()
