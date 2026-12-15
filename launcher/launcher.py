"""
Blade and Sorcery Archipelago Launcher
"""

import json
import os
import shutil
import subprocess
import sys
import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog

VERSION = "0.1.0"

# ── Paths ────────────────────────────────────────────────────────────────────

STEAM_COMMON = [
    Path(r"C:\Program Files (x86)\Steam\steamapps\common\Blade & Sorcery"),
    Path(r"C:\Program Files\Steam\steamapps\common\Blade & Sorcery"),
    Path(r"D:\SteamLibrary\steamapps\common\Blade & Sorcery"),
    Path(r"E:\SteamLibrary\steamapps\common\Blade & Sorcery"),
]

AP_WORLDS = [
    Path(r"C:\ProgramData\Archipelago\custom_worlds"),
    Path(os.path.expandvars(r"%LOCALAPPDATA%\Archipelago\custom_worlds")),
    Path(os.path.expandvars(r"%APPDATA%\Archipelago\custom_worlds")),
]

BAS_MODS = Path(os.path.expandvars(
    r"%USERPROFILE%\Documents\My Games\BladeAndSorcery\Mods"
))

MOD_NAME = "Archipelago"

MOD_DLLS = [
    "BASArchipelago.dll", "Archipelago.MultiClient.Net.dll", "0Harmony.dll",
    "Mono.Cecil.dll", "Mono.Cecil.Mdb.dll", "Mono.Cecil.Pdb.dll",
    "Mono.Cecil.Rocks.dll", "MonoMod.Backports.dll", "MonoMod.Core.dll",
    "MonoMod.Iced.dll", "MonoMod.ILHelpers.dll", "MonoMod.RuntimeDetour.dll",
    "MonoMod.Utils.dll", "Newtonsoft.Json.dll", "System.ValueTuple.dll",
]

EXTRA_FILES = ["manifest.json", "archipelago_config.json"]


def find_bas():
    for p in STEAM_COMMON:
        if (p / "BladeAndSorcery.exe").exists():
            return p
    return None


def find_ap_worlds():
    for p in AP_WORLDS:
        if p.exists():
            return p
    return None


def payload_dir():
    if getattr(sys, "frozen", False):
        return Path(sys._MEIPASS) / "payload"
    return Path(__file__).parent / "payload"


def install_apworld(ap_dir, log):
    src = payload_dir() / "blade_and_sorcery.apworld"
    if not src.exists():
        log("  apworld not found in payload", "error")
        return False
    shutil.copy2(src, ap_dir / "blade_and_sorcery.apworld")
    log("  Installed apworld", "ok")
    return True


def install_mod(log):
    mod_dir = BAS_MODS / MOD_NAME
    mod_dir.mkdir(parents=True, exist_ok=True)
    pay = payload_dir()
    for f in MOD_DLLS:
        src = pay / f
        if src.exists():
            shutil.copy2(src, mod_dir / f)
    for f in EXTRA_FILES:
        src = pay / f
        dst = mod_dir / f
        if src.exists() and not dst.exists():
            shutil.copy2(src, dst)
    log("  Installed mod files", "ok")
    return True


def save_config(server, port, slot):
    mod_dir = BAS_MODS / MOD_NAME
    mod_dir.mkdir(parents=True, exist_ok=True)
    cfg = {
        "server": server or "localhost",
        "port": int(port) if port.isdigit() else 38281,
        "slot_name": slot or "Player1",
    }
    with open(mod_dir / "archipelago_config.json", "w") as f:
        json.dump(cfg, f, indent=2)


def load_config():
    cfg_path = BAS_MODS / MOD_NAME / "archipelago_config.json"
    if cfg_path.exists():
        try:
            with open(cfg_path) as f:
                return json.load(f)
        except Exception:
            pass
    return {"server": "localhost", "port": 38281, "slot_name": "Player1"}


# ── Theme ────────────────────────────────────────────────────────────────────

FONT = "Segoe UI"

# Warm dark palette — nothing like the BOTW blue/gold map look
BG       = "#181818"
SURFACE  = "#242424"
SURFACE2 = "#2e2e2e"
BORDER   = "#3a3a3a"
PRIMARY  = "#c45c3c"      # warm orange-red
PRIMARY_H = "#d9735a"
TEXT_W   = "#f0f0f0"
TEXT_M   = "#b0b0b0"
TEXT_D   = "#707070"
GREEN    = "#5cb85c"
YELLOW   = "#e8a838"
RED      = "#d04040"


# ── Rounded frame helper (top-level frames with a coloured top strip) ────────

class Card(tk.Frame):
    def __init__(self, parent, title, **kw):
        super().__init__(parent, bg=SURFACE, highlightbackground=BORDER,
                         highlightthickness=1, **kw)
        bar = tk.Frame(self, bg=PRIMARY, height=3)
        bar.pack(fill="x")
        tk.Label(self, text=title, font=(FONT, 11, "bold"),
                 fg=TEXT_W, bg=SURFACE, anchor="w").pack(
            fill="x", padx=14, pady=(10, 4))


class StatusDot(tk.Canvas):
    def __init__(self, parent, **kw):
        super().__init__(parent, width=10, height=10, bg=SURFACE,
                         highlightthickness=0, **kw)
        self._dot = self.create_oval(1, 1, 9, 9, fill=TEXT_D, outline="")

    def set(self, colour):
        self.itemconfigure(self._dot, fill=colour)


# ── App ──────────────────────────────────────────────────────────────────────

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("B&S Archipelago")
        self.configure(bg=BG)
        self.resizable(False, False)
        self.geometry("520x600")
        try:
            self.iconbitmap(default="")
        except Exception:
            pass

        self.bas_path = find_bas()
        self.ap_path = find_ap_worlds()

        self._build()
        self._refresh()

    def _build(self):
        # ── Header (just text, no images) ────────────────────────────────
        hdr = tk.Frame(self, bg=BG)
        hdr.pack(fill="x", padx=20, pady=(20, 12))
        tk.Label(hdr, text="B&S", font=(FONT, 26, "bold"),
                 fg=PRIMARY, bg=BG).pack(side="left")
        tk.Label(hdr, text="  Archipelago", font=(FONT, 26),
                 fg=TEXT_W, bg=BG).pack(side="left")
        tk.Label(hdr, text=f"v{VERSION}", font=(FONT, 9),
                 fg=TEXT_D, bg=BG).pack(side="left", padx=(8, 0), pady=(12, 0))

        # ── Status card ──────────────────────────────────────────────────
        sc = Card(self, "Status")
        sc.pack(fill="x", padx=20, pady=(0, 10))
        grid = tk.Frame(sc, bg=SURFACE)
        grid.pack(fill="x", padx=14, pady=(0, 12))

        self.dots = {}
        self.lbls = {}
        for i, (key, label) in enumerate([
            ("bas", "Blade & Sorcery"),
            ("ap", "Archipelago"),
            ("mod", "Mod installed"),
        ]):
            d = StatusDot(grid)
            d.grid(row=i, column=0, padx=(0, 8), pady=3)
            tk.Label(grid, text=label, font=(FONT, 10), fg=TEXT_M,
                     bg=SURFACE, anchor="w").grid(
                row=i, column=1, sticky="w", pady=3)
            v = tk.Label(grid, text="—", font=(FONT, 10), fg=TEXT_D,
                         bg=SURFACE, anchor="e")
            v.grid(row=i, column=2, sticky="e", pady=3, padx=(30, 0))
            self.dots[key] = d
            self.lbls[key] = v
        grid.columnconfigure(2, weight=1)

        # ── Connection card ──────────────────────────────────────────────
        cc = Card(self, "Connection")
        cc.pack(fill="x", padx=20, pady=(0, 10))
        fields = tk.Frame(cc, bg=SURFACE)
        fields.pack(fill="x", padx=14, pady=(0, 14))

        cfg = load_config()
        self.ent_server = self._entry(fields, "Server", cfg.get("server", "localhost"), 0)
        self.ent_port = self._entry(fields, "Port", str(cfg.get("port", 38281)), 1)
        self.ent_slot = self._entry(fields, "Slot name", cfg.get("slot_name", "Player1"), 2)

        # ── Buttons ──────────────────────────────────────────────────────
        btns = tk.Frame(self, bg=BG)
        btns.pack(fill="x", padx=20, pady=(4, 10))

        self.btn_setup = self._btn(btns, "Set Up", self._on_setup)
        self.btn_setup.pack(side="left", expand=True, fill="x", padx=(0, 5))
        self.btn_play = self._btn(btns, "Play", self._on_play)
        self.btn_play.pack(side="left", expand=True, fill="x", padx=(5, 0))

        # ── Log ──────────────────────────────────────────────────────────
        log_frame = tk.Frame(self, bg=SURFACE, highlightbackground=BORDER,
                             highlightthickness=1)
        log_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        self.log_box = tk.Text(
            log_frame, bg=SURFACE, fg=TEXT_D, font=("Consolas", 9),
            bd=0, highlightthickness=0, state="disabled", wrap="word",
            padx=10, pady=8,
        )
        self.log_box.pack(fill="both", expand=True)
        self.log_box.tag_configure("ok", foreground=GREEN)
        self.log_box.tag_configure("error", foreground=RED)
        self.log_box.tag_configure("warn", foreground=YELLOW)
        self.log_box.tag_configure("info", foreground=TEXT_M)

    def _entry(self, parent, label, default, row):
        tk.Label(parent, text=label, font=(FONT, 9), fg=TEXT_D,
                 bg=SURFACE).grid(row=row, column=0, sticky="w", pady=3)
        e = tk.Entry(parent, font=(FONT, 10), bg=SURFACE2, fg=TEXT_W,
                     bd=0, highlightthickness=1, highlightcolor=PRIMARY,
                     highlightbackground=BORDER, insertbackground=TEXT_W,
                     width=32)
        e.insert(0, default)
        e.grid(row=row, column=1, sticky="ew", padx=(10, 0), pady=3)
        parent.columnconfigure(1, weight=1)
        return e

    def _btn(self, parent, text, cmd):
        b = tk.Button(parent, text=text, font=(FONT, 11, "bold"),
                      bg=PRIMARY, fg="white", activebackground=PRIMARY_H,
                      activeforeground="white", bd=0, pady=10,
                      cursor="hand2", command=cmd)
        b.bind("<Enter>", lambda e, b=b: b.configure(bg=PRIMARY_H))
        b.bind("<Leave>", lambda e, b=b: b.configure(bg=PRIMARY))
        return b

    # ── Status ───────────────────────────────────────────────────────────

    def _refresh(self):
        self.bas_path = self.bas_path or find_bas()
        self.ap_path = self.ap_path or find_ap_worlds()
        mod_ok = (BAS_MODS / MOD_NAME / "BASArchipelago.dll").exists()

        def _set(key, found, label_yes, label_no="Not found"):
            self.dots[key].set(GREEN if found else YELLOW)
            self.lbls[key].configure(
                text=label_yes if found else label_no,
                fg=GREEN if found else YELLOW)

        _set("bas", self.bas_path, "Found")
        _set("ap", self.ap_path, "Found")
        _set("mod", mod_ok, "Installed", "Not installed")

    # ── Log ──────────────────────────────────────────────────────────────

    def _log(self, msg, tag="info"):
        self.log_box.configure(state="normal")
        self.log_box.insert("end", msg + "\n", tag)
        self.log_box.see("end")
        self.log_box.configure(state="disabled")

    # ── Actions ──────────────────────────────────────────────────────────

    def _on_setup(self):
        def run():
            self._log("Setting up...", "info")

            if not self.bas_path:
                p = filedialog.askdirectory(title="Select Blade & Sorcery folder")
                if p and (Path(p) / "BladeAndSorcery.exe").exists():
                    self.bas_path = Path(p)
                    self._log(f"  B&S: {p}", "ok")
                else:
                    self._log("  Cancelled — need B&S path", "error")
                    return

            if not self.ap_path:
                p = filedialog.askdirectory(title="Select Archipelago custom_worlds folder")
                if p:
                    self.ap_path = Path(p)
                else:
                    self._log("  Skipping apworld install", "warn")

            if self.ap_path:
                install_apworld(self.ap_path, self._log)

            install_mod(self._log)
            save_config(self.ent_server.get(), self.ent_port.get(), self.ent_slot.get())
            self._log("  Saved config", "ok")
            self._log("Done!", "ok")
            self.after(0, self._refresh)

        threading.Thread(target=run, daemon=True).start()

    def _on_play(self):
        mod_dir = BAS_MODS / MOD_NAME
        if mod_dir.exists():
            save_config(self.ent_server.get(), self.ent_port.get(), self.ent_slot.get())

        self._log("Launching via Steam...", "info")
        try:
            os.startfile("steam://rungameid/629730")
        except Exception:
            if self.bas_path:
                subprocess.Popen([str(self.bas_path / "BladeAndSorcery.exe")])
            else:
                self._log("  Could not launch — B&S not found", "error")


def main():
    App().mainloop()


if __name__ == "__main__":
    main()
