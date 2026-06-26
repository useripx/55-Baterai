import psutil
import time
import tkinter as tk
from tkinter import messagebox

# Membuat daftar persentase baterai yang sudah diberi notifikasi
notified_levels = []

def cek_baterai():
    battery = psutil.sensors_battery()
    percent = battery.percent
    status = "Mengisi" if battery.power_plugged else "Tidak Mengisi"
    
    # Kondisi untuk menampilkan notifikasi pada level tertentu
    for level in [80, 90, 95, 100]:
        if percent >= level and level not in notified_levels and battery.power_plugged:
            notified_levels.append(level)
            show_notification(f"Pengisian telah mencapai {level}%. Silahkan cabut charger anda.")
    
    # Mengatur teks label untuk ditampilkan pada GUI
    status_text = f"Persentase Baterai: {percent}%\nStatus: {status}"
    label.config(text=status_text)
    
    # Memeriksa kembali setiap 5 detik
    window.after(5000, cek_baterai)

def show_notification(message):
    messagebox.showinfo("Notifikasi Baterai", message)

# Membuat jendela GUI dengan Tkinter
window = tk.Tk()
window.title("Monitor Baterai")
window.geometry("300x100")

label = tk.Label(window, text="", font=("Arial", 12))
label.pack(pady=20)

cek_baterai()
window.mainloop()
