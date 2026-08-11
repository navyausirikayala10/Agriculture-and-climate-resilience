"""
AgriResilience AI — Native Windows Desktop GUI Control Panel
Provides a native desktop window with 1-click server start, status indicators,
and automatic browser dashboard launch.
"""

import os
import sys
import threading
import webbrowser
import tkinter as tk
from tkinter import messagebox, ttk
from app import run_server

class AgriResilienceDesktopApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AgriResilience AI — Desktop Control Center")
        self.root.geometry("620x460")
        self.root.minsize(550, 420)
        self.root.configure(bg="#0B1118")

        # Server Thread State
        self.server_thread = None
        self.port = 8080
        self.is_running = False

        self._build_ui()
        self.start_server_bg()

    def _build_ui(self):
        # Header Banner
        header_frame = tk.Frame(self.root, bg="#121A24", pady=18, padx=20)
        header_frame.pack(fill="x")

        title_label = tk.Label(
            header_frame,
            text="🌱 AgriResilience AI",
            font=("Segoe UI", 20, "bold"),
            fg="#10B981",
            bg="#121A24"
        )
        title_label.pack(anchor="w")

        sub_label = tk.Label(
            header_frame,
            text="Climate-Smart Agronomic Advisory & Real-Time Field Intelligence",
            font=("Segoe UI", 10),
            fg="#9CA3AF",
            bg="#121A24"
        )
        sub_label.pack(anchor="w")

        # Main Body Container
        body_frame = tk.Frame(self.root, bg="#0B1118", padx=24, pady=20)
        body_frame.pack(fill="both", expand=True)

        # Status Box
        self.status_box = tk.Frame(body_frame, bg="#16202E", padx=16, pady=14, relief="ridge", bd=1)
        self.status_box.pack(fill="x", pady=(0, 16))

        self.status_title = tk.Label(
            self.status_box,
            text="● AI Engine & Web Dashboard Status: ACTIVE",
            font=("Segoe UI", 12, "bold"),
            fg="#10B981",
            bg="#16202E"
        )
        self.status_title.pack(anchor="w")

        self.status_url = tk.Label(
            self.status_box,
            text=f"Local URL: http://localhost:{self.port}",
            font=("Consolas", 11),
            fg="#F3F4F6",
            bg="#16202E"
        )
        self.status_url.pack(anchor="w", pady=(4, 0))

        # Features List
        features_frame = tk.Frame(body_frame, bg="#0B1118")
        features_frame.pack(fill="x", pady=6)

        features = [
            "✔ AI Leaf Disease Computer Vision & Heatmap Analyzer",
            "✔ Live Open-Meteo Weather Telemetry & 48-Hour Spray Matrix",
            "✔ Organic, Chemical (Dosage/PPE), & Cultural Prescriptions",
            "✔ Multilingual Audio Advisory (English, Hindi, Spanish, Telugu...)",
            "✔ WhatsApp & Printable Farmer Advisory Card Export"
        ]

        for feat in features:
            f_lbl = tk.Label(features_frame, text=feat, font=("Segoe UI", 9), fg="#9CA3AF", bg="#0B1118")
            f_lbl.pack(anchor="w", pady=2)

        # Action Buttons
        btn_frame = tk.Frame(body_frame, bg="#0B1118")
        btn_frame.pack(fill="x", pady=(16, 0))

        self.btn_open_browser = tk.Button(
            btn_frame,
            text="🚀 Open Web Dashboard",
            font=("Segoe UI", 11, "bold"),
            bg="#10B981",
            fg="#FFFFFF",
            activebackground="#059669",
            activeforeground="#FFFFFF",
            relief="flat",
            padx=18,
            pady=10,
            cursor="hand2",
            command=self.open_browser
        )
        self.btn_open_browser.pack(side="left", padx=(0, 10))

        self.btn_restart = tk.Button(
            btn_frame,
            text="🔄 Reload Dashboard",
            font=("Segoe UI", 10),
            bg="#1E293B",
            fg="#F3F4F6",
            relief="flat",
            padx=14,
            pady=10,
            cursor="hand2",
            command=self.open_browser
        )
        self.btn_restart.pack(side="left")

    def start_server_bg(self):
        if not self.is_running:
            self.server_thread = threading.Thread(target=run_server, args=(self.port,), daemon=True)
            self.server_thread.start()
            self.is_running = True

    def open_browser(self):
        webbrowser.open(f"http://localhost:{self.port}")

def main():
    root = tk.Tk()
    app = AgriResilienceDesktopApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
