import tkinter as tk
from tkinter import filedialog

gambar_dipilih = []

#Membuat jendela utama
def pilih_gambar():
    global gambar_dipilih

    gambar_dipilih = filedialog.askopenfilenames(
        title="Pilih Gambar",
        filetypes=[
            ("File Gambar", "*.png *.jpg *.jpeg *.webp *.bmp")
        ]
    )

    print(gambar_dipilih)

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

#Menjalankan aplikasi
window.mainloop()
