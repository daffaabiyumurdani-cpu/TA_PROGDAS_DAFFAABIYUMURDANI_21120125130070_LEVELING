import tkinter as tk
from tkinter import messagebox
import random


class Misi:
    def __init__(self, nama, tipe, xp_reward):
        self.nama = nama
        self.tipe = tipe
        self.xp_reward = xp_reward

    def __str__(self):
        return f"[{self.tipe}] {self.nama} (XP: {self.xp_reward})"

# Utama
class LogikaMisi:
    def __init__(self):
        self.level = 1
        self.xp = 0
        self.xp_to_next_level = 100
        self.misi_hari_ini = None
        
        self.daftar_misi_belajar = [
            Misi("Belajar bahasa asing 1 jam", "Belajar", 70),
            Misi("Membaca 1 bab buku non-fiksi", "Belajar", 40),
            Misi("Menonton tutorial coding 30 menit", "Belajar", 50),
            Misi("Menonton budak", "Belajar", 1),
        ]
        
        self.daftar_olahraga = ["Push-up", "Squat"]

    def _hitung_repetisi_olahraga(self):
        """Menghitung jumlah pengulangan olahraga berdasarkan level."""
        current_level = self.level
        if current_level <= 5:
            return 20
        elif current_level <= 10:
            return 50
        elif current_level <= 15:
            return 80
        else:
            return current_level * 5

    def _get_misi_olahraga_dinamis(self):
        """Membuat Misi Olah Raga baru yang disesuaikan Level (Push-up atau Squat)."""
        
        jenis_olahraga = random.choice(self.daftar_olahraga)
        
        repetisi = self._hitung_repetisi_olahraga()
        
        nama_misi = f"Lakukan {jenis_olahraga} sebanyak {repetisi} kali"
        xp_reward = repetisi + 20
        
        return Misi(nama_misi, "Olah Raga", xp_reward)

    def get_misi_baru(self):
        """Memilih misi secara acak (Olah Raga Dinamis atau Belajar Statis)."""
        if random.choice([True, False]):
            self.misi_hari_ini = self._get_misi_olahraga_dinamis()
        else:
            self.misi_hari_ini = random.choice(self.daftar_misi_belajar)
        
        return self.misi_hari_ini

    def tambah_xp(self, jumlah_xp):
        """Menambahkan XP dan mengecek level up. Mengembalikan pesan notifikasi."""
        self.xp += jumlah_xp
        level_up_message = ""
        
        while self.xp >= self.xp_to_next_level:
            self.xp -= self.xp_to_next_level
            self.level += 1
            self.xp_to_next_level = int(self.xp_to_next_level * 1.2)
            
            level_up_message += f"LEVEL UP! Anda sekarang Level {self.level}! "
            level_up_message += f"XP untuk Level berikutnya: {self.xp_to_next_level}.\n"
        
        return level_up_message

    def selesaikan_misi(self):
        """Logika menyelesaikan misi. Mengembalikan pesan notifikasi."""
        if self.misi_hari_ini is None:
            return "Tidak ada misi yang tersedia untuk diselesaikan.", False
        
        hadiah_xp = self.misi_hari_ini.xp_reward
        nama_misi = self.misi_hari_ini.nama
        self.misi_hari_ini = None
        
        pesan_xp = self.tambah_xp(hadiah_xp)
        
        pesan_utama = f"Selamat! Anda menyelesaikan misi: {nama_misi}.\n"
        pesan_utama += f"Anda mendapatkan {hadiah_xp} XP.\n"
        pesan_utama += pesan_xp
        
        return pesan_utama, True

    def reset_status_total(self):
        """Meriset Level, XP, dan XP target ke status awal."""
        self.level = 1
        self.xp = 0
        self.xp_to_next_level = 100
        self.misi_hari_ini = None
        
        return "Status akun direset ke Level 1 dengan 0 XP."

# GUI
class AplikasiMisiHarian:
    def __init__(self, master):
        self.master = master
        master.title("Misi Harian & Level")
        master.geometry("500x380")
        master.config(bg="#f0f0f0")

        self.logika = LogikaMisi()

        # Font
        self.font_status = ("Helvetica", 12, "bold")
        self.font_misi = ("Helvetica", 14)
        self.font_judul = ("Helvetica", 16, "bold")

        # Status
        self.frame_status = tk.Frame(master, padx=10, pady=10, bg="#dddddd", relief=tk.RIDGE, borderwidth=2)
        self.frame_status.pack(pady=10, fill='x', padx=10)

        tk.Label(self.frame_status, text="🌟 Status Akun 🌟", font=self.font_judul, bg="#dddddd").pack()
        
        self.label_level = tk.Label(self.frame_status, text="", font=self.font_status, bg="#dddddd")
        self.label_level.pack(pady=2)
        
        self.label_xp = tk.Label(self.frame_status, text="", font=self.font_status, bg="#dddddd")
        self.label_xp.pack(pady=2)

        # Misi
        self.frame_misi = tk.Frame(master, padx=10, pady=10, bg="#ffffff", relief=tk.GROOVE, borderwidth=1)
        self.frame_misi.pack(pady=10, padx=10, fill='x')

        tk.Label(self.frame_misi, text="📝 Misi Hari Ini:", font=self.font_misi).pack()
        self.label_misi = tk.Label(self.frame_misi, text="Silakan ambil misi baru!", font=self.font_misi, fg="#0056b3", wraplength=450, bg="#ffffff")
        self.label_misi.pack(pady=5)

        # Tombol
        self.frame_aksi = tk.Frame(master, pady=5, bg="#f0f0f0")
        self.frame_aksi.pack(pady=10)

        self.btn_ambil_misi = tk.Button(self.frame_aksi, text="Ambil Misi Baru 🔄", command=self.ambil_misi, bg="#4CAF50", fg="white", font=("Helvetica", 10, "bold"))
        self.btn_ambil_misi.pack(side=tk.LEFT, padx=5)

        self.btn_selesai = tk.Button(self.frame_aksi, text="Selesaikan Misi ✅", command=self.selesaikan_misi, bg="#008CBA", fg="white", font=("Helvetica", 10, "bold"), state=tk.DISABLED)
        self.btn_selesai.pack(side=tk.LEFT, padx=5)

        self.btn_reset = tk.Button(self.frame_aksi, text="Reset Hari ⏩", command=self.reset_hari, bg="#ff9800", fg="white", font=("Helvetica", 10, "bold"))
        self.btn_reset.pack(side=tk.LEFT, padx=5)
        
        self.btn_reset_total = tk.Button(self.frame_aksi, text="Reset Level/XP 💀", command=self.reset_total_status, bg="#f44336", fg="white", font=("Helvetica", 10, "bold"))
        self.btn_reset_total.pack(side=tk.LEFT, padx=5)


        self.update_status_gui()
        self.ambil_misi()

    def update_status_gui(self):
        """Memperbarui label Level dan XP di GUI."""
        self.label_level.config(text=f"Level: {self.logika.level}")
        self.label_xp.config(text=f"XP: {self.logika.xp} / {self.logika.xp_to_next_level}")

    def ambil_misi(self):
        """Logika tombol Ambil Misi Baru."""
        if self.logika.misi_hari_ini is not None:
            messagebox.showinfo("Informasi", "Anda sudah memiliki misi hari ini!")
            return

        misi_baru = self.logika.get_misi_baru()
        self.label_misi.config(text=str(misi_baru))
        self.btn_selesai.config(state=tk.NORMAL)
        messagebox.showinfo("Misi Baru", f"Misi harian Anda: {misi_baru.nama}")

    def selesaikan_misi(self):
        """Logika tombol Selesaikan Misi."""
        pesan, berhasil = self.logika.selesaikan_misi()
        
        if berhasil:
            self.label_misi.config(text="Misi selesai! Silakan ambil misi baru.", fg="green")
            self.btn_selesai.config(state=tk.DISABLED)
            messagebox.showinfo("Misi Selesai!", pesan)
        else:
            self.label_misi.config(text=pesan, fg="red")
            messagebox.showerror("Gagal", pesan)

        self.update_status_gui()

    def reset_hari(self):
        self.logika.misi_hari_ini = None
        self.label_misi.config(text="Hari direset! Ambil misi baru.", fg="#0056b3")
        self.btn_selesai.config(state=tk.DISABLED)
        messagebox.showinfo("Reset Hari", "Simulasi hari berikutnya. Misi direset!")
        self.update_status_gui()
        
    def reset_total_status(self):
        """Logika tombol Reset Level/XP."""
        konfirmasi = messagebox.askyesno(
            "Konfirmasi Reset Total",
            "Apakah Anda yakin ingin mereset Level dan XP Anda sepenuhnya? Data Anda akan hilang."
        )
        
        if konfirmasi:
            pesan_reset = self.logika.reset_status_total()
            self.label_misi.config(text="Status Akun direset! Ambil misi baru.", fg="#f44336")
            self.btn_selesai.config(state=tk.DISABLED)
            messagebox.showinfo("Reset Selesai", pesan_reset)
            self.update_status_gui()


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiMisiHarian(root)
    root.mainloop()