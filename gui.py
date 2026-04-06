import tkinter as tk
from tkinter import scrolledtext, filedialog
from logger import start_logger, stop_logger
import os

running = False
log_file_path = None

# ================= FUNCTIONS ================= #

def start_logging():
    global running
    if not running:
        start_logger()
        running = True
        update_status("ACTIVE", "#00ff9c")

        # 🔥 wait and then detect file
        root.after(1000, set_latest_log_file)

def set_latest_log_file():
    global log_file_path

    files = os.listdir("logs")
    files = [f for f in files if f.endswith(".txt")]

    if files:
        files.sort(reverse=True)
        log_file_path = os.path.join("logs", files[0])
        update_logs()

def stop_logging():
    global running
    if running:
        stop_logger()
        running = False
        update_status("STOPPED", "#ff4c4c")

def update_status(text, color):
    status_value.config(text=text, fg=color)

def update_logs():
    if log_file_path and os.path.exists(log_file_path):
        with open(log_file_path, "r", encoding="utf-8") as f:
            content = f.read()

            # 🔒 simple masking
            masked = content.replace("password", "******").replace("pass", "****")

            log_box.delete(1.0, tk.END)
            log_box.insert(tk.END, masked)
            log_box.see(tk.END)

            stats_value.config(text=f"{len(content)} characters")

    if running:
        root.after(500, update_logs)   # 🔥 faster refresh

def clear_logs():
    log_box.delete(1.0, tk.END)
    stats_value.config(text="0 characters")

# 🔍 SEARCH
def search_logs():
    keyword = search_entry.get()

    log_box.tag_remove("highlight", "1.0", tk.END)

    if keyword:
        start_pos = "1.0"
        while True:
            start_pos = log_box.search(keyword, start_pos, stopindex=tk.END)
            if not start_pos:
                break
            end_pos = f"{start_pos}+{len(keyword)}c"
            log_box.tag_add("highlight", start_pos, end_pos)
            start_pos = end_pos

        log_box.tag_config("highlight", background="#ffd60a", foreground="black")

# 📁 EXPORT
def export_logs():
    if log_file_path and os.path.exists(log_file_path):
        save_path = filedialog.asksaveasfilename(defaultextension=".txt")
        if save_path:
            with open(log_file_path, "r", encoding="utf-8") as src:
                with open(save_path, "w", encoding="utf-8") as dst:
                    dst.write(src.read())

# ================= GUI ================= #

def start_gui():
    global root, status_value, log_box, stats_value, search_entry

    root = tk.Tk()
    root.title("System Monitoring Dashboard")
    root.geometry("900x550")
    root.configure(bg="#0d1117")

    # ===== HEADER =====
    tk.Label(
        root,
        text="SYSTEM MONITORING DASHBOARD",
        font=("Consolas", 18, "bold"),
        fg="#58a6ff",
        bg="#0d1117"
    ).pack(pady=10)

    # ===== STATUS + STATS =====
    info_frame = tk.Frame(root, bg="#0d1117")
    info_frame.pack(fill="x", padx=20)

    status_card = tk.Frame(info_frame, bg="#161b22", padx=15, pady=10)
    status_card.pack(side="left", padx=10)

    tk.Label(status_card, text="STATUS", fg="#c9d1d9", bg="#161b22").pack(anchor="w")

    status_value = tk.Label(
        status_card,
        text="STOPPED",
        fg="#ff4c4c",
        bg="#161b22",
        font=("Consolas", 12, "bold")
    )
    status_value.pack(anchor="w")

    stats_card = tk.Frame(info_frame, bg="#161b22", padx=15, pady=10)
    stats_card.pack(side="left", padx=10)

    tk.Label(stats_card, text="LOG SIZE", fg="#c9d1d9", bg="#161b22").pack(anchor="w")

    stats_value = tk.Label(
        stats_card,
        text="0 characters",
        fg="#58a6ff",
        bg="#161b22",
        font=("Consolas", 12, "bold")
    )
    stats_value.pack(anchor="w")

    # ===== CONTROL =====
    control_frame = tk.Frame(root, bg="#0d1117")
    control_frame.pack(pady=10)

    def btn(text, cmd, color):
        return tk.Button(
            control_frame,
            text=text,
            command=cmd,
            bg=color,
            fg="white",
            font=("Consolas", 10, "bold"),
            width=14,
            relief="flat"
        )

    btn("START", start_logging, "#238636").grid(row=0, column=0, padx=5)
    btn("STOP", stop_logging, "#da3633").grid(row=0, column=1, padx=5)
    btn("CLEAR", clear_logs, "#30363d").grid(row=0, column=2, padx=5)
    btn("EXPORT", export_logs, "#1f6feb").grid(row=0, column=3, padx=5)

    # ===== SEARCH =====
    search_frame = tk.Frame(root, bg="#0d1117")
    search_frame.pack(pady=5)

    search_entry = tk.Entry(search_frame, width=30)
    search_entry.pack(side="left", padx=5)

    tk.Button(search_frame, text="SEARCH", command=search_logs).pack(side="left")

    # ===== LOG BOX =====
    log_frame = tk.Frame(root, bg="#0d1117")
    log_frame.pack(fill="both", expand=True, padx=20, pady=10)

    tk.Label(
        log_frame,
        text="LIVE ACTIVITY LOG",
        font=("Consolas", 12, "bold"),
        fg="#c9d1d9",
        bg="#0d1117"
    ).pack(anchor="w")

    log_box = scrolledtext.ScrolledText(
        log_frame,
        bg="#161b22",
        fg="#c9d1d9",
        insertbackground="white",
        font=("Consolas", 10),
        wrap="word"
    )
    log_box.pack(fill="both", expand=True)

    # ===== FOOTER =====
    tk.Label(
        root,
        text="Ethical Monitoring Mode | Educational Use Only",
        font=("Consolas", 8),
        fg="#8b949e",
        bg="#0d1117"
    ).pack(pady=5)

    root.mainloop()