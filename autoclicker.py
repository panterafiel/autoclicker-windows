"""
Autoclicker para Windows 11
----------------------------
- Interfaz gráfica sencilla (tkinter)
- Tecla de activar/desactivar configurable (por defecto F6)
- Velocidad de click configurable (clicks por segundo)
- Hace click izquierdo en la posición actual del ratón

Requisitos (instalar una sola vez):
    pip install keyboard pywin32

Ejecutar:
    python autoclicker.py

NOTA: La librería "keyboard" necesita permisos de administrador en Windows
para detectar teclas globales. Si el hotkey no responde, ejecuta la consola
(CMD / PowerShell) como Administrador y vuelve a lanzar el script.
"""

import threading
import time
import ctypes
import tkinter as tk
from tkinter import ttk, messagebox

import keyboard  # detección global de teclas

# ---------- Click con la API de Windows (rápido y fiable) ----------
MOUSEEVENTF_LEFTDOWN = 0x0002
MOUSEEVENTF_LEFTUP = 0x0004


def click_izquierdo():
    ctypes.windll.user32.mouse_event(MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
    ctypes.windll.user32.mouse_event(MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)


# ---------- Lógica del autoclicker ----------
class AutoClicker:
    def __init__(self):
        self.activo = False
        self.hilo = None
        self.cps = 5.0  # clicks por segundo, valor inicial

    def set_cps(self, cps):
        self.cps = max(0.1, cps)

    def _loop(self):
        intervalo = 1.0 / self.cps
        while self.activo:
            click_izquierdo()
            time.sleep(intervalo)

    def iniciar(self):
        if not self.activo:
            self.activo = True
            self.hilo = threading.Thread(target=self._loop, daemon=True)
            self.hilo.start()

    def detener(self):
        self.activo = False

    def alternar(self):
        if self.activo:
            self.detener()
        else:
            self.iniciar()


clicker = AutoClicker()
hotkey_actual = "f6"


# ---------- Interfaz gráfica ----------
def actualizar_estado_label():
    if clicker.activo:
        estado_label.config(text="Estado: ACTIVADO", foreground="#1a7f37")
    else:
        estado_label.config(text="Estado: DESACTIVADO", foreground="#b91c1c")


def alternar_clicker():
    clicker.alternar()
    # Como esto se llama desde otro hilo (el hotkey), usamos "after" para tocar la GUI
    root.after(0, actualizar_estado_label)


def aplicar_velocidad():
    try:
        cps = float(entry_cps.get())
        if cps <= 0:
            raise ValueError
        clicker.set_cps(cps)
        messagebox.showinfo("Velocidad", f"Velocidad ajustada a {cps} clicks/segundo")
    except ValueError:
        messagebox.showerror("Error", "Introduce un número válido mayor que 0")


def _asignar_hotkey(nueva_tecla):
    global hotkey_actual
    try:
        # Comprobamos que la tecla es válida antes de aplicarla
        keyboard.remove_hotkey(hotkey_actual)
    except (KeyError, ValueError):
        pass
    try:
        keyboard.add_hotkey(nueva_tecla, alternar_clicker)
        hotkey_actual = nueva_tecla
        hotkey_label.config(text=f"Tecla actual: {hotkey_actual.upper()}")
        messagebox.showinfo("Tecla", f"Tecla de activación cambiada a: {hotkey_actual.upper()}")
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo asignar esa tecla.\n{e}")
        # Restauramos la anterior si falla
        keyboard.add_hotkey(hotkey_actual, alternar_clicker)


def detectar_tecla():
    """Escucha la siguiente tecla que el usuario presione y la asigna como hotkey."""
    boton_detectar.config(state="disabled", text="Pulsa una tecla...")

    def escuchar():
        # Bloquea este hilo (no la GUI) hasta que se presione una tecla
        evento = keyboard.read_event(suppress=False)
        while evento.event_type != "down":
            evento = keyboard.read_event(suppress=False)
        tecla_detectada = evento.name
        root.after(0, lambda: _finalizar_deteccion(tecla_detectada))

    threading.Thread(target=escuchar, daemon=True).start()


def _finalizar_deteccion(tecla_detectada):
    boton_detectar.config(state="normal", text="Detectar tecla")
    _asignar_hotkey(tecla_detectada)


def al_cerrar():
    clicker.detener()
    root.destroy()


root = tk.Tk()
root.title("Autoclicker")
root.geometry("360x360")
root.minsize(300, 300)
root.resizable(True, True)

frame = ttk.Frame(root, padding=15)
frame.pack(fill="both", expand=True)

titulo = ttk.Label(frame, text="Autoclicker", font=("Segoe UI", 16, "bold"))
titulo.pack(pady=(0, 10))

# Velocidad
ttk.Label(frame, text="Clicks por segundo (CPS):").pack(anchor="w")
frame_cps = ttk.Frame(frame)
frame_cps.pack(fill="x", pady=(0, 10))
entry_cps = ttk.Entry(frame_cps, width=10)
entry_cps.insert(0, "5")
entry_cps.pack(side="left")
ttk.Button(frame_cps, text="Aplicar", command=aplicar_velocidad).pack(side="left", padx=8)

# Hotkey
ttk.Label(frame, text="Tecla de activar/desactivar:").pack(anchor="w")
frame_hotkey = ttk.Frame(frame)
frame_hotkey.pack(fill="x", pady=(0, 10))
boton_detectar = ttk.Button(frame_hotkey, text="Detectar tecla", command=detectar_tecla)
boton_detectar.pack(side="left")

hotkey_label = ttk.Label(frame, text=f"Tecla actual: {hotkey_actual.upper()}")
hotkey_label.pack(pady=(0, 15))

estado_label = ttk.Label(frame, text="Estado: DESACTIVADO", font=("Segoe UI", 12, "bold"), foreground="#b91c1c")
estado_label.pack(pady=(0, 10))

ttk.Button(frame, text="Activar / Desactivar ahora", command=alternar_clicker).pack(fill="x")

info_label = ttk.Label(
    frame,
    text="El click se hace donde esté el ratón. Colócalo sobre el botón antes de activar.",
    justify="center",
    foreground="gray",
    wraplength=300,
)
info_label.pack(pady=(15, 0), fill="x")


def _al_redimensionar(evento):
    # Ajusta el ancho del texto informativo al ancho actual de la ventana
    if evento.widget == root:
        info_label.config(wraplength=max(200, evento.width - 60))


root.bind("<Configure>", _al_redimensionar)

# Registrar el hotkey inicial
keyboard.add_hotkey(hotkey_actual, alternar_clicker)

root.protocol("WM_DELETE_WINDOW", al_cerrar)
root.mainloop()
