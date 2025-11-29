import tkinter as tk
from tkinter import messagebox
import ctypes
import os 
import subprocess
import sys

# --- KONFIGURASI ---
HOSTS_PATH = r"C:\Windows\System32\drivers\etc\hosts"
REDIRECT_IP = "127.0.0.1"

# Daftar website blokir
WEBSITE_LIST = [
    "www.pornhub.com", "pornhub.com",
    "www.xnxx.com", "xnxx.com",
    "www.x.com", "x.com"
    "supjav.com"
    "supjav.net"
    "supjav.org"
    "supjav.org",
    "Eporner.com",
    "Eporner.net",
    "Eporner.org",
    "Eporner.org",
    "erome.com",
    "erome.net",
    "erome.org",
    "erome.org",
    "xhamster.com",
    "xhamster.net",
    "xhamster.org",
    "xhamster.org",
    "xvideos.com",
    "xvideos.net",
    "xvideos.org",
    "xvideos.org",
    "hitomi.la",
    "doujindesu.com",
    "doujindesu.net",
    "doujindesu.org",
    "doujindesu.org",
    "hentaihaven.com",
    "hentaihaven.net",
    "hentaihaven.org",
    "hentaihaven.org",
    "nhentai.net",
    "nhentai.org",
    "nhentai.org",
    "kemono.su",
    "kemono.su",
    "kemono.cr",
    "coomer.st",
    "x.com/home"
    "x.com/home"
    "x.com/home",
    "twitter.com", 
    "www.twitter.com", 
    "mobile.twitter.com", 
    "api.twitter.com",
    "x.com", 
    "www.x.com",
    "mobile.x.com",
    "api.x.com",
    "x.com/home",
    "x.com/home",
    "mobile.twitter.com",
    "api.twitter.com",
    "pbs.twimg.com",   # Server gambar twitter
    "video.twimg.com", # Server video twitter
    "abs.twimg.com",
    "t.co",
]

# --- TEKS SUMPAH / TANTANGAN ---
# User harus mengetik ini PERSIS sama (termasuk titik koma dan kapital)
# Ini dibagi menjadi 5 bagian pendek agar muat dalam logika "5 paragraf"
TEKS_TANTANGAN = (
    "One iconic example of poetry inspired by the Crusades is \n"
    "Song of Roland. This medieval epic recounts the heroic deeds \n"
    "of Roland, a Frankish knight, and his companions as they defend \n"
    "the city of Roncesvaux from the Saracen invaders. The poem is \n"
    "known for its vivid imagery, emotional intensity, and the use of \n"
    "metaphors and allegories to convey complex themes. The Song of \n"
    "Roland has been a source of inspiration for many poets and artists \n"
    "throughout history, and is considered one of the greatest works of \n"
    "medieval literature."
    "Another example is the epic poem Beowulf, which tells the story of \n"
    "a Geatish hero who travels to Denmark to help King Hrothgar fight \n"
    "a monster known as Grendel. The poem is known for its use of alliterative \n"
    "language, vivid descriptions, and the exploration of themes such as \n"
    "courage, loyalty, and the struggle between good and evil. Beowulf is \n"
    "considered one of the oldest surviving works of English literature, and \n"
    "is a significant part of the epic tradition of Old English poetry."
)



def setup_autostart():
    """Mengatur Task Scheduler agar aplikasi berjalan saat startup"""
    if not is_admin():
        messagebox.showerror("Error", "Harap jalankan sebagai Administrator untuk mengatur Auto-Start!")
        return

    # Mendapatkan path lengkap ke script Python saat ini (penting!)
   # Ganti baris ini di setup_autostart:
    python_exe = sys.executable.replace('python.exe', 'pythonw.exe') 
    script_path = os.path.abspath(sys.argv[0]) 
    # Perintah schtasks untuk membuat tugas:
    command = f'schtasks /create /tn "StrictFocusBlocker" /tr "{python_exe} {script_path}" /sc onlogon /rl highest /f'
    
    try:
        # Menjalankan perintah di Command Prompt
        subprocess.run(command, check=True, shell=True, capture_output=True)
        messagebox.showinfo("Setup Sukses", "✅ Aplikasi sekarang akan berjalan otomatis saat kamu login. Tugas telah dibuat di Task Scheduler!")
    except subprocess.CalledProcessError as e:
        # Jika gagal, tampilkan pesan error detail
        error_output = e.stderr.decode() if e.stderr else "Kesalahan tidak diketahui."
        messagebox.showerror("Setup Gagal", f"Gagal membuat Task Scheduler. Pastikan Python terinstal di PATH. Error: {error_output}")

# Waktu tantangan dalam detik (60 detik = 1 menit)
WAKTU_BATAS = 60 



# --- LOGIKA UTAMA ---

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def start_blocking(silent=False):
    """Mengaktifkan blokir di hosts file"""
    if not is_admin():
        messagebox.showerror("Error", "Harap jalankan sebagai Administrator!")
        return

    try:
        with open(HOSTS_PATH, 'r+') as file:
            content = file.read()
            for site in WEBSITE_LIST:
                if site not in content:
                    file.write(REDIRECT_IP + " " + site + "\n")
                    file.write("::1 " + site + "\n")
        
        lbl_status.config(text="Status: DIBLOKIR (AMAN)", fg="green")
        btn_start.config(state=tk.DISABLED)
        btn_stop.config(state=tk.NORMAL)
        messagebox.showinfo("Sukses", "Mode Fokus Aktif!")
    except Exception as e:
        messagebox.showerror("Error", f"Gagal: {e}")
        
        
def auto_start_and_hide():
    """Mengaktifkan blokir, tampil sebentar, lalu sembunyi"""
    
    # 1. Mulai Blokir (mode silent agar tidak ada popup message)
    start_blocking(silent=True)
    
    # 2. Tampilkan jendela utama sebentar
    root.deiconify() # Tampilkan dari keadaan tersembunyi
    
    # 3. Setelah 5 detik, sembunyikan jendela utama
    # Ini memberikan waktu 5 detik bagi user untuk melihat status awal
    root.after(5000, root.withdraw)

def open_challenge_window():
    """Membuka jendela tantangan mengetik dengan fitur anti-copy paste"""
    
    challenge_win = tk.Toplevel(root)
    challenge_win.title("Tantangan Komitmen")
    challenge_win.geometry("600x500")
    
    # Variabel Timer
    sisa_waktu = WAKTU_BATAS
    
    # --- UI Tantangan ---
    tk.Label(challenge_win, text=f"KETIK TEKS DI BAWAH INI DALAM {WAKTU_BATAS} DETIK!", 
             fg="red", font=("Arial", 12, "bold")).pack(pady=10)
    
    # Menampilkan teks yang harus disalin (Read Only)
    lbl_target = tk.Text(challenge_win, height=6, width=70, font=("Consolas", 10))
    lbl_target.insert(tk.END, TEKS_TANTANGAN)
    lbl_target.config(state=tk.DISABLED) # Agar tidak bisa diedit user
    lbl_target.pack(pady=5)
    
    # === ANTI-COPY PADA TEKS TARGET (Tidak bisa dicopy dari sini) ===
    lbl_target.bind('<Control-c>', disable_copy_paste)
    lbl_target.bind('<Control-x>', disable_copy_paste)
    lbl_target.bind('<Control-a>', disable_copy_paste)
    # Menonaktifkan klik kanan (menu copy/paste)
    lbl_target.bind('<Button-3>', disable_copy_paste) 
    
    tk.Label(challenge_win, text="Ketik ulang persis di sini:", font=("Arial", 10)).pack(pady=5)
    
    # Input user
    txt_input = tk.Text(challenge_win, height=6, width=70, font=("Consolas", 10))
    txt_input.pack(pady=5)
    txt_input.focus_set() 

    # === ANTI-PASTE PADA KOTAK INPUT (Tidak bisa paste ke sini) ===
    txt_input.bind('<Control-v>', disable_copy_paste) 
    txt_input.bind('<Button-3>', disable_copy_paste) # Menonaktifkan klik kanan di input
    
    # Label Timer
    lbl_timer = tk.Label(challenge_win, text=f"Waktu: {sisa_waktu}", font=("Arial", 20, "bold"), fg="red")
    lbl_timer.pack(pady=10)

    # --- Logika Timer & Pengecekan (Sama seperti sebelumnya) ---
    
    def check_result():
        # ... (Logika check_result tetap sama) ...
        user_text = txt_input.get("1.0", tk.END).strip()
        target_text = TEKS_TANTANGAN.strip()
        
        if user_text == target_text:
            perform_unblock()
            challenge_win.destroy()
        else:
            messagebox.showerror("GAGAL", "Teks tidak sama persis! Perhatikan huruf besar/kecil dan tanda baca.")

    def update_timer():
        nonlocal sisa_waktu
        if sisa_waktu > 0:
            sisa_waktu -= 1
            lbl_timer.config(text=f"Waktu: {sisa_waktu}")
            challenge_win.after(1000, update_timer)
        else:
            challenge_win.destroy()
            messagebox.showwarning("WAKTU HABIS", "Anda gagal. Blokir tetap aktif. Coba lagi nanti.")

    # Tombol Submit
    btn_submit = tk.Button(challenge_win, text="Selesai & Buka Blokir", command=check_result, bg="blue", fg="white")
    btn_submit.pack(pady=10)

    # Jalankan timer
    update_timer()

def perform_unblock():
    """Fungsi asli pembuka blokir (hanya dipanggil jika tantangan sukses)"""
    try:
        with open(HOSTS_PATH, 'r+') as file:
            lines = file.readlines()
            file.seek(0)
            for line in lines:
                if not any(site in line for site in WEBSITE_LIST):
                    file.write(line)
            file.truncate()
            
        lbl_status.config(text="Status: BEBAS (TIDAK AKTIF)", fg="red")
        btn_start.config(state=tk.NORMAL)
        btn_stop.config(state=tk.DISABLED)
        messagebox.showinfo("Berhasil", "Tantangan selesai. Blokir dibuka.")
    except Exception as e:
        messagebox.showerror("Error", f"Gagal mengubah file: {e}")
        
# Fungsi untuk menghentikan event seperti Ctrl+C atau Ctrl+V
def disable_copy_paste(event):
    """Fungsi untuk menghentikan event seperti Ctrl+C atau Ctrl+V"""
    return 'break'

# --- TAMPILAN UTAMA (MAIN WINDOW) ---

root = tk.Tk()
root.title("Strict Focus Blocker")
root.geometry("400x250")

lbl_title = tk.Label(root, text="Pengontrol Diri", font=("Helvetica", 16, "bold"))
lbl_title.pack(pady=20)

lbl_status = tk.Label(root, text="Status: MENUNGGU", font=("Helvetica", 10))
lbl_status.pack(pady=5)

btn_start = tk.Button(root, text="Kunci Akses (Mulai)", command=start_blocking, bg="green", fg="white", width=20)
btn_start.pack(pady=10)

# Tombol Stop memicu Tantangan, bukan langsung unblock
btn_stop = tk.Button(root, text="Buka Blokir (Tantangan)", command=open_challenge_window, bg="red", fg="white", width=20)
btn_stop.config(state=tk.DISABLED)
btn_stop.pack(pady=10)
# --- TAMPILAN UTAMA (MAIN WINDOW) ---
# ... (kode sebelumnya) ...

btn_start = tk.Button(root, text="Kunci Akses (Mulai)", command=start_blocking, bg="green", fg="white", width=20)
btn_start.pack(pady=10)

# Tambahkan tombol baru untuk mengatur autostart
btn_autostart = tk.Button(root, text="SETEL AUTO-START (WAJIB)", command=setup_autostart, bg="#FFD700", fg="black", width=30)
btn_autostart.pack(pady=10) # <-- BARIS BARU INI

# Tombol Stop
btn_stop = tk.Button(root, text="Buka Blokir (Tantangan)", command=open_challenge_window, bg="red", fg="white", width=20)
# ... (kode selanjutnya) ...


if not is_admin():
    messagebox.showwarning("Admin Required", "Jalankan sebagai Administrator!")
    

root.withdraw() 
# Cek Admin saat aplikasi mulai
if not is_admin():
    messagebox.showwarning("Peringatan", "Aplikasi ini butuh akses Administrator agar berfungsi!")
else:
    # Jika Admin, jalankan auto-block dan hide (setelah 100ms)
    root.after(100, auto_start_and_hide)

root.mainloop()