import tkinter as tk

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
    text="Pilih Gambar"
)

tombol_pilih.pack(pady=20)

#Menjalankan aplikasi
window.mainloop()
