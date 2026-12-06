import tkinter as tk
from tkinter import filedialog
from PIL import Image
import os
from tkinter import messagebox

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

def cek_ukuran():
    lebar = input_lebar.get()
    tinggi = input_tinggi.get()

    print("Lebar:", lebar)
    print("Tinggi:", tinggi)

def baca_ukuran_gambar():
    for gambar in gambar_dipilih:
        img = Image.open(gambar)

        lebar_asli, tinggi_asli = img.size

        print("Nama gambar:", gambar.split("/")[-1])
        print("Lebar asli:", lebar_asli)
        print("Tinggi asli:", tinggi_asli)

def resize_gambar():
    #Memeriksa apakah gambar sudah dipilih
    if not gambar_dipilih:
        messagebox.showwarning(
            "Tuan",
            "Silahkan pilih gambar terlebih dahulu!"
        )
        return
    
    #Mengambil input lebar dan tinggi
    try:
        lebar = int(input_lebar.get())
        tinggi = int(input_tinggi.get())

    except ValueError:
        messagebox.showerror(
            "Pengguna yang terhormat",
            "Lebar dan tinggi harus berupa angka"
        )
        return

    #Memeriksa apakah ukuran yang dimasukkan lebih dari nol
    if lebar <= 0 or tinggi <= 0:
        messagebox.showerror(
            "Pengguna yang terhormat",
            "Ukuran gambar harus lebih dari nol"
        )
        return

    #Membuat folder tujuan
    folder_tujuan = "hasil_resize"
    os.makedirs(folder_tujuan, exist_ok=True)

    #Memproses setiap gambar
    for gambar in gambar_dipilih:
        img = Image.open(gambar)

        #Mengambil ukuran asli gambar
        lebar_asli, tinggi_asli = img.size

        #Menghitung skala berdasarkan ukuran yang dimasukkan
        skala = min(
            lebar / lebar_asli,
            tinggi / tinggi_asli
        )

        #Menghitung ukuran baru secara proporsional
        lebar_baru = int(lebar_asli *skala)
        tinggi_baru = int(tinggi_asli *skala)

        #Mengubah ukuran gambar
        gambar_baru = img.resize(
            (lebar_baru, tinggi_baru),
            Image.Resampling.LANCZOS
            )

        nama_gambar = os.path.basename(gambar)

        lokasi_simpan = os.path.join(
            folder_tujuan,
            nama_gambar
        )

        gambar_baru.save(lokasi_simpan)

        print("Berhasil:", nama_gambar)

    messagebox.showinfo(
        "Selamat Tuan",
        "Semua gambar yang dipilih berhasil diubah ukurannya"
    )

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

label_lebar = tk.Label(
    window,
    text="Lebar Gambar (Width):",
    font=("Arial", 10)
)

label_lebar.pack()

input_lebar = tk.Entry(
    window,
    width=20
)
input_lebar.pack(pady=5)

label_tinggi = tk.Label(
    window,
    text="Tinggi Gambar (Heigth):",
    font=("Arial", 10)
)

label_tinggi.pack()

input_tinggi = tk.Entry(
    window,
    width=20
)

input_tinggi.pack(pady=5)

tombol_cek = tk.Button(
    window,
    text="Cek Ukuran", 
    command=cek_ukuran
)

#Menambahkan tombol ukuran
tombol_cek.pack(pady=10) 

tombol_baca = tk.Button(
    window,
    text="Baca Ukuran Gambar",
    command=baca_ukuran_gambar
)

tombol_baca.pack(pady=10)

#Menambahkan tombol mengubah ukuran
tombol_resize = tk.Button(
    window,
    text="Ubah Ukuran Gambar",
    command=resize_gambar
)

tombol_resize.pack(pady=10)

#Menjalankan aplikasi
window.mainloop()
