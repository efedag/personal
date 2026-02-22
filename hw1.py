import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

try:
    import sounddevice as sd
    SOUNDDEVICE_AVAILABLE = True
except ImportError:
    sd = None
    SOUNDDEVICE_AVAILABLE = False

class HomeworkApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sinyal İşleme Ödevi - Grup #")
        self.root.geometry("1100x700")

        # --- 1. PARAMETRE BELİRLEME (TASK 1) ---
        self.f0 = 47
        self.f1, self.f2, self.f3 = self.f0, self.f0 / 2, 10 * self.f0
        self.fs = 8000  # Örnekleme Frekansı (Nyquist > 940 Hz)

        # DTMF Frekans Haritası (TASK 2)
        self.dtmf_freqs = {
            '1': (697, 1209), '2': (697, 1336), '3': (697, 1477), 'A': (697, 1633),
            '4': (770, 1209), '5': (770, 1336), '6': (770, 1477), 'B': (770, 1633),
            '7': (852, 1209), '8': (852, 1336), '9': (852, 1477), 'C': (852, 1633),
            '*': (941, 1209), '0': (941, 1336), '#': (941, 1477), 'D': (941, 1633)
        }

        self.setup_ui()

    def setup_ui(self):
        # Sol Panel: Task 2 (DTMF Klavye)
        left_panel = ttk.LabelFrame(self.root, text="TASK 2: DTMF Klavye")
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, padx=10, pady=10)

        buttons = [
            '1','2','3','A', 
            '4','5','6','B',
            '7','8','9','C', 
            '*','0','#','D'
        ]

        for i, btn in enumerate(buttons):
            b = ttk.Button(left_panel, text=btn, command=lambda x=btn: self.play_dtmf(x))
            b.grid(row=i//4, column=i%4, padx=5, pady=5, sticky="nsew")

        # Sağ Panel: Grafikler
        self.right_panel = ttk.Frame(self.root)
        self.right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Task 1 Butonu
        ttk.Button(left_panel, text="TASK 1 Grafiklerini Göster", 
                   command=self.show_task1_plots).grid(row=4, column=0, columnspan=4, pady=20)

        # Matplotlib Figürü
        self.fig = plt.Figure(figsize=(7, 8), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.right_panel)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        # Klavye kısayolları (üst sıra + gerçek numpad)
        self.bind_keyboard()

    def bind_keyboard(self):
        """Fiziksel klavyeden tuşları DTMF tuşlarına bağla (üst sıra + numpad)."""
        self.root.bind("<Key>", self.on_key_press)

    def on_key_press(self, event):
        # Numpad tuş isimlerini DTMF tuşlarına eşle
        numpad_map = {
            "KP_0": "0",
            "KP_1": "1",
            "KP_2": "2",
            "KP_3": "3",
            "KP_4": "4",
            "KP_5": "5",
            "KP_6": "6",
            "KP_7": "7",
            "KP_8": "8",
            "KP_9": "9",
            "KP_Multiply": "*",  # Numpad'deki * tuşu
        }

        key = None

        # Önce numpad kontrolü (keysym)
        if event.keysym in numpad_map:
            key = numpad_map[event.keysym]
        else:
            # Üst sıra rakamlar ve diğer karakterler (char)
            ch = event.char.upper()
            if ch in self.dtmf_freqs:
                key = ch

        if key in self.dtmf_freqs:
            self.play_dtmf(key)

    def play_dtmf(self, key):
        """Task 2: DTMF Ses Üretimi ve Görselleştirme"""
        duration = 0.3
        t = np.linspace(0, duration, int(self.fs * duration))
        f_low, f_high = self.dtmf_freqs[key]
        
        # Sinyal Sentezi
        signal = 0.5 * (np.sin(2 * np.pi * f_low * t) + np.sin(2 * np.pi * f_high * t))

        if SOUNDDEVICE_AVAILABLE:
            try:
                sd.stop()
                sd.play(signal, self.fs)
            except Exception as e:
                messagebox.showerror("Ses Hatası", f"Ses çalınamadı:\n{e}")
        else:
            messagebox.showwarning(
                "Ses Cihazı Yok",
                "sounddevice modülü bulunamadı.\n\nGrafikler çalışacak ama ses çalınmayacak."
            )

        # Görselleştirme
        self.fig.clear()
        ax = self.fig.add_subplot(111)
        ax.plot(t[:200], signal[:200])  # İlk 200 örnek netlik için
        ax.set_title(f"DTMF Sinyali: {key} Tuşu ({f_low}Hz + {f_high}Hz)")
        ax.set_xlabel("Zaman (s)")
        ax.grid(True)
        self.canvas.draw()

    def show_task1_plots(self):
        """Task 1: f1, f2, f3 ve Toplam Sinyal Grafikleri"""
        t_end = 3 / self.f2  # En düşük frekansın 3 periyodu
        t = np.linspace(0, t_end, int(self.fs * t_end))

        s1 = np.sin(2 * np.pi * self.f1 * t)
        s2 = np.sin(2 * np.pi * self.f2 * t)
        s3 = np.sin(2 * np.pi * self.f3 * t)
        s_sum = s1 + s2 + s3

        self.fig.clear()
        
        # 3 Ayrı Subplot
        axs = self.fig.subplots(4, 1)
        
        data = [(s1, self.f1, 'f1'), (s2, self.f2, 'f2'), (s3, self.f3, 'f3')]
        for i, (sig, freq, name) in enumerate(data):
            axs[i].plot(t, sig)
            axs[i].set_title(f"{name} = {freq} Hz")
            axs[i].grid(True)

        # Toplam Sinyal
        axs[3].plot(t, s_sum, color='red')
        axs[3].set_title("Sinyallerin Toplamı (Sum Signal)")
        axs[3].grid(True)

        self.fig.tight_layout()
        self.canvas.draw()

if __name__ == "__main__":
    root = tk.Tk()
    app = HomeworkApp(root)
    root.mainloop()
