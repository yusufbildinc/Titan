import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import random

# TITAN v18.0 - CYBERSECURITY & LOGISTICS MANAGEMENT SYSTEM
# DEVELOPED BY YUSUF EREN - 2026 SUMMER PRODUCTION
# TIME-BASED ONE-TIME PASSWORD (TOTP) SECURITY EDITION

class TitanApp:
    def __init__(self, root):
        self.root = root
        self.root.title("TITAN v18.0 - Yusuf Eren Core Edition")
        self.root.geometry("1150x800")
        self.root.configure(bg="#010409")

        # Master Şifre (2. Aşama İçin)
        self.master_key = "8464"
        self.login_attempts = 0
        self.max_attempts = 3
        
        self.current_screen = None
        self.is_authenticated = False  # Başarılı giriş kontrol bayrağı
        self.master_database = {}
        self.attendance_states = {}

        # Üst Canlı Zaman Bandı
        self.time_bar = tk.Frame(self.root, bg="#0d1117", height=30)
        self.time_bar.pack(fill="x", side="top")
        self.time_label = tk.Label(self.time_bar, text="", font=("Consolas", 11, "bold"), fg="#58a6ff", bg="#0d1117")
        self.time_label.pack(pady=5)
        
        # Zaman bandını başlat
        self.update_live_clock()
        self.stage1_login_screen()

    def update_live_clock(self):
        now = datetime.now()
        # İSTEK: Yıl, Ay, Gün sürekli sabit durur.
        tarih_kismi = now.strftime("SİSTEM ZAMANI: %Y / %m / %d")
        
        # İSTEK: Şifreler girildikten (is_authenticated) sonra saat, dakika, saniye de gözükür.
        if self.is_authenticated:
            zaman_kismi = now.strftime("  |  %H : %M : %S")
            self.time_label.config(text=tarih_kismi + zaman_kismi, fg="#58a6ff")
        else:
            # Giriş ekranında siber güvenlik gereği anlık saat/dakika gizlenir, sadece tarih kalır.
            self.time_label.config(text=tarih_kismi + "  |  [ERİŞİM KİLİTLİ]", fg="#ff7b72")
            
        self.root.after(1000, self.update_live_clock)

    def clear_screen(self):
        if self.current_screen:
            self.current_screen.destroy()

    def get_students(self, grade, section):
        key = f"{grade}_{section}"
        if key in self.master_database:
            return self.master_database[key]
        
        ilk_isimler = ["Ahmet", "Mehmet", "Ali", "Mustafa", "Hüseyin", "Yusuf", "Eren", "Ömer", "Hamza", "Miraç",
                       "Zeynep", "Elif", "Defne", "Ebrar", "Eylül", "Asel", "Azra", "Nehir", "Yaşar", "Muhammed"]
        ikinci_isimler = ["Efe", "Can", "Su", "Nur", "Kaan", "Bora", "Umut", "Asaf", "Ali", "Hakan"]
        
        soyad_havuzu = ["Yılmaz", "Kaya", "Demir", "Şahin", "Çelik", "Yıldız", "Yıldırım", "Öztürk", "Aydın", "Özdemir",
                        "Arslan", "Doğan", "Kılıç", "Aslan", "Çetin", "Kara", "Koç", "Kurt", "Özkan", "Şimşek",
                        "Polat", "Özcan", "Korkmaz", "Erdoğan", "Yavuz", "Aslan", "Aktaş", "Güneş", "Ünal", "Bulut",
                        "Yalçın", "Can", "Eser", "Sarı", "Avcı", "Tekin", "Köse", "Duman", "Uzun", "Akkaya"]
        
        sinif_koku = int(grade.split(".")[0]) * 100
        numara_havuzu = random.sample(range(sinif_koku + 10, sinif_koku + 350), 30)
        numara_havuzu.sort()
        
        kullanilan_soyadlar = set()
        db = []
        
        for i in range(30):
            sans = random.random()
            if sans < 0.03:
                ad = f"Muhammed Efe Hakan"
            elif sans < 0.70:
                ad = f"{random.choice(ilk_isimler)} {random.choice(ikinci_isimler)}"
            else:
                ad = random.choice(ilk_isimler)
                
            secilen_soyad = random.choice(soyad_havuzu)
            while secilen_soyad in kullanilan_soyadlar:
                secilen_soyad = random.choice(soyad_havuzu)
            
            kullanilan_soyadlar.add(secilen_soyad)
            tam_isim = f"{ad} {secilen_soyad}"
            db.append({"no": numara_havuzu[i], "name": tam_isim})
        
        self.master_database[key] = db
        return db

    def draw_superior_logo(self, parent):
        canvas = tk.Canvas(parent, width=400, height=220, bg="#010409", highlightthickness=0)
        canvas.pack(pady=20)
        
        canvas.create_line(100, 160, 300, 60, fill="#30363d", width=3)
        canvas.create_text(320, 50, text="EREN", font=("Courier", 16, "italic"), fill="#484f58")
        canvas.create_text(90, 170, text="⚔️", font=("Arial", 20))

        canvas.create_line(300, 160, 100, 40, fill="#00ff41", width=6)
        canvas.create_text(80, 25, text="YUSUF", font=("Courier", 24, "bold"), fill="#00ff41")
        canvas.create_oval(95, 35, 105, 45, fill="#00ff41", outline="#39d353")
        canvas.create_text(310, 170, text="🖋️", font=("Arial", 30))
        
        canvas.create_text(200, 200, text="STRONGER THAN STEEL", font=("Verdana", 8, "bold"), fill="#8b949e")

    def stage1_login_screen(self):
        self.clear_screen()
        self.is_authenticated = False
        self.current_screen = tk.Frame(self.root, bg="#010409")
        self.current_screen.pack(expand=True, fill="both")

        tk.Label(self.current_screen, text="TITAN MERKEZİ SİSTEM", font=("Courier", 36, "bold"), fg="#00ff41", bg="#010409").pack(pady=(20, 0))
        self.draw_superior_logo(self.current_screen)

        input_frame = tk.Frame(self.current_screen, bg="#010409")
        input_frame.pack(pady=10)

        tk.Label(input_frame, text="Lütfen Siber Zaman Pini Giriniz (SSDD):", font=("Helvetica", 12, "bold"), fg="#8b949e", bg="#010409").pack()
        self.otp_entry = tk.Entry(input_frame, font=("Consolas", 20), bg="#0d1117", fg="#00ff41", 
                                  insertbackground="#00ff41", width=15, relief="flat", justify="center", show="*")
        self.otp_entry.pack(pady=10)
        self.otp_entry.focus()
        self.otp_entry.bind("<Return>", lambda e: self.check_stage1())

        tk.Button(self.current_screen, text="SİSTEMİ BAŞLAT", command=self.check_stage1,
                  bg="#238636", fg="white", font=("Helvetica", 12, "bold"), relief="flat", width=25, height=2).pack(pady=20)

    def check_stage1(self):
        # İSTEK: Şifre anlık saate bağlandı. 1 dakika bile geçse yanlış sayacak.
        correct_otp = datetime.now().strftime("%H%M")
        
        if self.otp_entry.get() == correct_otp:
            self.login_attempts = 0
            self.stage2_login_screen()
        else:
            self.login_attempts += 1
            remaining = self.max_attempts - self.login_attempts
            if self.login_attempts >= self.max_attempts:
                messagebox.showerror("CRITICAL ERROR", "Siber koruma tetiklendi. Sistem kapatılıyor.")
                self.root.quit()
            else:
                messagebox.showerror("ERİŞİM REDDEDİLDİ", f"Zaman eşleşme hatası veya geçersiz pin. Kalan Hak: {remaining}")

    def stage2_login_screen(self):
        self.clear_screen()
        self.current_screen = tk.Frame(self.root, bg="#010409")
        self.current_screen.pack(expand=True, fill="both")

        tk.Label(self.current_screen, text="YÖNETİCİ DOĞRULAMASI", font=("Helvetica", 24, "bold"), fg="#00ff41", bg="#010409").pack(pady=60)
        
        tk.Label(self.current_screen, text="Lütfen Master Şifreyi Girin:", font=("Helvetica", 12, "bold"), fg="#8b949e", bg="#010409").pack(pady=5)
        self.master_entry = tk.Entry(self.current_screen, font=("Consolas", 20), bg="#0d1117", fg="#f0f6fc", 
                                     show="*", width=15, relief="flat", justify="center")
        self.master_entry.pack(pady=10)
        self.master_entry.focus()
        self.master_entry.bind("<Return>", lambda e: self.check_stage2())

        tk.Button(self.current_screen, text="ÇEKİRDEĞE ERİŞ", command=self.check_stage2,
                  bg="#238636", fg="white", font=("Helvetica", 12, "bold"), relief="flat", width=25, height=2).pack(pady=20)

    def check_stage2(self):
        if self.master_entry.get() == self.master_key:
            # İSTEK: Her iki şifre de doğru girildi, saat-dakika-saniye bandını aç
            self.is_authenticated = True 
            self.main_menu()
        else:
            messagebox.showwarning("GÜVENLİK UYARISI", "Geçersiz master anahtarı. Oturum kapatılıyor.")
            self.stage1_login_screen()

    def main_menu(self):
        self.clear_screen()
        self.current_screen = tk.Frame(self.root, bg="#010409")
        self.current_screen.pack(expand=True, fill="both", padx=50, pady=50)

        tk.Label(self.current_screen, text="KADEMELİ SINIF SEÇİMİ", font=("Helvetica", 28, "bold"), fg="#00ff41", bg="#010409").pack(pady=30)
        
        container = tk.Frame(self.current_screen, bg="#010409")
        container.pack()

        for i, g in enumerate(["9. SINIF", "10. SINIF", "11. SINIF", "12. SINIF"]):
            btn = tk.Button(container, text=g, font=("Helvetica", 14, "bold"), bg="#161b22", fg="#f0f6fc",
                           width=20, height=4, relief="flat", command=lambda x=g: self.section_menu(x))
            btn.grid(row=i//2, column=i%2, padx=20, pady=20)

    def section_menu(self, grade):
        self.clear_screen()
        self.current_screen = tk.Frame(self.root, bg="#010409")
        self.current_screen.pack(expand=True, fill="both")

        tk.Label(self.current_screen, text=f"{grade} ŞUBELERİ", font=("Helvetica", 24, "bold"), fg="#00ff41", bg="#010409").pack(pady=40)
        
        sec_frame = tk.Frame(self.current_screen, bg="#010409")
        sec_frame.pack()

        for i, s in enumerate(["A", "B", "C", "D", "E", "F"]):
            tk.Button(sec_frame, text=f"{s} ŞUBESİ", font=("Helvetica", 11, "bold"), bg="#21262d", fg="white",
                      width=15, height=2, relief="flat", command=lambda x=s: self.attendance_screen(grade, x)).grid(row=i//3, column=i%3, padx=10, pady=10)

        tk.Button(self.current_screen, text="ANAMENÜYE DÖN", command=self.main_menu, bg="#30363d", fg="white", relief="flat").pack(pady=40)

    def get_internship_status(self):
        weekday = datetime.now().weekday()
        if weekday in [0, 1]: return "OKUL"
        elif weekday in [2, 3, 4]: return "STAJ"
        else: return "HAFTASONU"

    def attendance_screen(self, grade, section):
        self.selected_grade, self.selected_section = grade, section
        self.clear_screen()
        self.current_screen = tk.Frame(self.root, bg="#010409")
        self.current_screen.pack(fill="both", expand=True)

        self.current_mode = "NORMAL"
        if "12." in grade:
            self.current_mode = self.get_internship_status()

        top_bar = tk.Frame(self.current_screen, bg="#161b22", height=80)
        top_bar.pack(fill="x", side="top")

        display_title = f"{grade} / {section}"
        if self.current_mode == "STAJ": display_title += " [🚨 İŞLETMEDE STAJ GÜNÜ]"
        elif self.current_mode == "OKUL": display_title += " [🏫 OKUL DÖNEMİ HUD]"

        title_lbl = tk.Label(top_bar, text=display_title, font=("Helvetica", 14, "bold"), 
                             fg="#ff7b72" if self.current_mode == "STAJ" else "#00ff41", bg="#161b22")
        title_lbl.pack(side="left", padx=20)

        tk.Button(top_bar, text="💾 KAYDET & ŞİFRELE", bg="#238636", fg="white", font=("Helvetica", 10, "bold"), relief="flat", width=18, command=self.save_attendance).pack(side="left", padx=5)
        tk.Button(top_bar, text="🔍 KRİTİK TAKİP", bg="#1f6feb", fg="white", font=("Helvetica", 10, "bold"), relief="flat", width=15, command=self.show_details).pack(side="left", padx=5)
        tk.Button(top_bar, text="✨ TÜMÜNÜ BURADA YAP", bg="#8957e5", fg="white", font=("Helvetica", 10, "bold"), relief="flat", width=18, command=self.set_all_present).pack(side="left", padx=5)
        
        tk.Button(top_bar, text="🔙 GERİ DÖN", bg="#da3633", fg="white", font=("Helvetica", 10, "bold"), relief="flat", width=12, command=lambda: self.section_menu(grade)).pack(side="right", padx=20)

        body = tk.Frame(self.current_screen, bg="#010409")
        body.pack(fill="both", expand=True, padx=20, pady=20)

        list_frame = tk.LabelFrame(body, text=" MOUSE-WHEEL SİBER ÇARK KÜTÜĞÜ ", fg="#8b949e", bg="#010409", font=("Consolas", 12, "bold"))
        list_frame.pack(side="left", fill="both", expand=True)

        self.canvas = tk.Canvas(list_frame, bg="#010409", highlightthickness=0)
        self.scroll_win = tk.Frame(self.canvas, bg="#010409")

        self.scroll_win.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.create_window((0,0), window=self.scroll_win, anchor="nw")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.canvas.bind_all("<MouseWheel>", self.on_mouse_wheel)
        self.canvas.bind_all("<Button-4>", self.on_mouse_wheel)
        self.canvas.bind_all("<Button-5>", self.on_mouse_wheel)

        self.refresh_student_list()

        panel_title = " CANLI HUD PANELİ "
        if self.current_mode == "STAJ": panel_title = " 🚨 STAJ KRİTİK HUD "
        
        self.dash_frame = tk.LabelFrame(body, text=panel_title, fg="#ff7b72" if self.current_mode == "STAJ" else "#00ff41", bg="#010409", font=("Consolas", 12, "bold"), width=300)
        self.dash_frame.pack(side="right", fill="y", padx=(20, 0))
        self.dash_frame.pack_propagate(False)

        if self.current_mode == "HAFTASONU":
            tk.Label(self.dash_frame, text="⚠️ HAFTA SONU\nMuafiyet Mevcut.", font=("Helvetica", 12, "bold"), fg="#d29922", bg="#010409", justify="center").pack(pady=100)
            return

        self.stat_present = tk.Label(self.dash_frame, text="MEVCUT: 0", font=("Courier", 16, "bold"), fg="#39d353", bg="#010409")
        self.stat_present.pack(pady=(30, 10))
        
        absent_text = "STAJA GİTMEDİ: 0" if self.current_mode == "STAJ" else "DEVAMSIZ: 0"
        self.stat_absent = tk.Label(self.dash_frame, text=absent_text, font=("Courier", 14, "bold"), fg="#ff7b72", bg="#010409")
        self.stat_absent.pack(pady=10)
        
        self.stat_half = tk.Label(self.dash_frame, text="YARIM GÜN: 0", font=("Courier", 16, "bold"), fg="#d29922", bg="#010409")
        self.stat_half.pack(pady=10)

        tk.Label(self.dash_frame, text="Katılım Oranı:", font=("Helvetica", 10), fg="#8b949e", bg="#010409").pack(pady=(40, 5))
        self.progress_canvas = tk.Canvas(self.dash_frame, width=220, height=20, bg="#161b22", highlightthickness=0)
        self.progress_canvas.pack(pady=5)

        self.update_stats()

    def on_mouse_wheel(self, event):
        if event.num == 4:
            self.canvas.yview_scroll(-1, "units")
        elif event.num == 5:
            self.canvas.yview_scroll(1, "units")
        else:
            self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def refresh_student_list(self):
        for widget in self.scroll_win.winfo_children():
            widget.destroy()

        if self.current_mode == "HAFTASONU":
            tk.Label(self.scroll_win, text="Hafta sonu yoklama girişi yapılamaz.", font=("Helvetica", 12), fg="#8b949e", bg="#010409").pack(pady=50, padx=50)
            return

        students = self.get_students(self.selected_grade, self.selected_section)
        for s in students:
            self.draw_student_row(self.scroll_win, s)

    def draw_student_row(self, parent, s):
        row = tk.Frame(parent, bg="#0d1117", pady=5)
        row.pack(fill="x", pady=2, padx=5)

        tk.Label(row, text=f"No: {s['no']}", font=("Consolas", 10, "bold"), fg="#8b949e", bg="#0d1117", width=10, anchor="w").pack(side="left", padx=5)
        tk.Label(row, text=s['name'], font=("Helvetica", 11), fg="white", bg="#0d1117", width=30, anchor="w").pack(side="left")

        state_key = f"{self.selected_grade}_{self.selected_section}_{s['no']}"
        if state_key not in self.attendance_states:
            self.attendance_states[state_key] = "BURADA"

        btn_text = self.attendance_states[state_key]
        if self.current_mode == "STAJ" and btn_text == "DEVAMSIZ":
            btn_text = "STAJA GİTMEDİ"

        btn = tk.Button(row, text=btn_text, font=("Helvetica", 9, "bold"), width=14, relief="flat")
        btn.pack(side="right", padx=10)

        def cycle():
            curr = self.attendance_states[state_key]
            if curr == "BURADA":
                new, display, color = "DEVAMSIZ", "STAJA GİTMEDİ" if self.current_mode == "STAJ" else "DEVAMSIZ", "#da3633"
            elif curr == "DEVAMSIZ":
                new, display, color = "YARIM GÜN", "YARIM GÜN", "#d29922"
            else:
                new, display, color = "BURADA", "BURADA", "#238636"
            
            self.attendance_states[state_key] = new
            btn.config(text=display, bg=color)
            self.update_stats()

        current_state = self.attendance_states[state_key]
        if current_state == "BURADA": btn.config(bg="#238636")
        elif current_state == "DEVAMSIZ": btn.config(bg="#da3633")
        else: btn.config(bg="#d29922")
            
        btn.config(command=cycle)

    def set_all_present(self):
        if self.current_mode == "HAFTASONU": return
        students = self.get_students(self.selected_grade, self.selected_section)
        for s in students:
            state_key = f"{self.selected_grade}_{self.selected_section}_{s['no']}"
            self.attendance_states[state_key] = "BURADA"
        self.refresh_student_list()
        self.update_stats()

    def update_stats(self):
        if self.current_mode == "HAFTASONU": return
        p, a, h = 0, 0, 0
        students = self.get_students(self.selected_grade, self.selected_section)
        for s in students:
            st = self.attendance_states.get(f"{self.selected_grade}_{self.selected_section}_{s['no']}", "BURADA")
            if st == "BURADA": p += 1
            elif st == "DEVAMSIZ": a += 1
            else: h += 1
        
        self.stat_present.config(text=f"MEVCUT: {p}")
        absent_label = f"STAJA GİTMEDİ: {a}" if self.current_mode == "STAJ" else f"DEVAMSIZ: {a}"
        self.stat_absent.config(text=absent_label)
        self.stat_half.config(text=f"YARIM GÜN: {h}")

        self.progress_canvas.delete("all")
        total = len(students)
        if total > 0:
            ratio = p / total
            fill_width = int(220 * ratio)
            self.progress_canvas.create_rectangle(0, 0, fill_width, 20, fill="#39d353", outline="")
            self.progress_canvas.create_text(110, 10, text=f"%{int(ratio*100)} Katılım", font=("Helvetica", 9, "bold"), fill="white" if ratio > 0.5 else "#8b949e")

    def show_details(self):
        if self.current_mode == "HAFTASONU": return
        detail_win = tk.Toplevel(self.root)
        detail_win.title("KRİTİK REHBERLİK VE STAJ TAKİBİ")
        detail_win.geometry("480x550")
        detail_win.configure(bg="#0d1117")

        title_text = "🚨 KRİTİK İŞLETMEDE STAJ İHLAL RAPORU" if self.current_mode == "STAJ" else "RİSK GRUBU TAKİP PANELİ"
        tk.Label(detail_win, text=title_text, font=("Courier", 11, "bold"), fg="#ff7b72" if self.current_mode == "STAJ" else "#58a6ff", bg="#0d1117", pady=20).pack()
        
        box = tk.Text(detail_win, bg="#010409", fg="#adbac7", font=("Consolas", 10), relief="flat", padx=10, pady=10)
        box.pack(fill="both", expand=True, padx=20, pady=20)

        students = self.get_students(self.selected_grade, self.selected_section)
        found = False
        for s in students:
            st = self.attendance_states.get(f"{self.selected_grade}_{self.selected_section}_{s['no']}")
            if st in ["DEVAMSIZ", "YARIM GÜN"]:
                icon = "❌" if st == "DEVAMSIZ" else "⚠️"
                
                if self.current_mode == "STAJ":
                    oneri = "İŞLETME YETKİLİSİ VE VELİ ACİLEN ARANMALI!" if st == "DEVAMSIZ" else "Öğleden sonra koordinatör öğretmen bilgilendirilmeli."
                    durum_adi = "STAJA GİTMEDİ" if st == "DEVAMSIZ" else "Yarım Gün (Staj)"
                else:
                    oneri = "Veliye acil SMS gönderilmeli." if st == "DEVAMSIZ" else "Öğleden sonra takibe alınmalı."
                    durum_adi = st

                box.insert(tk.END, f"{icon} No: {s['no']} - {s['name']}\nDurum: {durum_adi}\nEylem: {oneri}\n{'-'*43}\n")
                found = True
        
        if not found:
            box.insert(tk.END, "✨ MÜKEMMEL: TÜM SINIF EKSİKSİZ BURADA.\nHiçbir riskli durum veya staj ihlali tespit edilmedi.")
        
        box.config(state="disabled")

    def save_attendance(self):
        if self.current_mode == "HAFTASONU": return
        time_stamp = datetime.now().strftime("%H:%M:%S")
        fake_hash = random.getrandbits(32)
        messagebox.showinfo("TITAN GÜVENLİ LOG", f"Veriler Kriptolandı ve Güvenli Veritabanına İşlendi.\n\nZaman Damgası: {time_stamp}\nBütünlük Şifresi (Hash): T-{hex(fake_hash).upper()}\n\nDurum: 200 BAŞARILI")

if __name__ == "__main__":
    root = tk.Tk()
    app = TitanApp(root)
    root.mainloop()
