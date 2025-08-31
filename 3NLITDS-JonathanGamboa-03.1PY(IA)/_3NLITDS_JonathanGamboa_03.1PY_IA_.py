#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Conversor de Temperatura - Versión mejorada
Autor: ChatGPT
"""

import tkinter as tk
from tkinter import ttk, messagebox

# --------- Funciones de conversión ----------
def c_to_f(c): return c * 9/5 + 32
def c_to_k(c): return c + 273.15
def f_to_c(f): return (f - 32) * 5/9
def k_to_c(k): return k - 273.15


class Conversor(ttk.Frame):
    def __init__(self, master):
        super().__init__(master, padding=15)
        self.master = master
        self.grid(sticky="nsew")

        self.var_c = tk.StringVar()
        self.var_f = tk.StringVar()
        self.var_k = tk.StringVar()

        self._crear_estilos()
        self._crear_ui()
        self._atajos()

    def _crear_estilos(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("TButton", padding=6, font=("Segoe UI", 10))
        estilo.configure("Title.TLabel", font=("Segoe UI", 15, "bold"))
        estilo.configure("Field.TEntry", font=("Consolas", 12))

    def _crear_ui(self):
        # Título
        ttk.Label(self, text="🌡 Conversor de Temperaturas", style="Title.TLabel")\
            .grid(row=0, column=0, columnspan=3, pady=(0,15))

        # Campos
        self._crear_fila("Celsius (°C):", self.var_c, 1)
        self._crear_fila("Fahrenheit (°F):", self.var_f, 2)
        self._crear_fila("Kelvin (K):", self.var_k, 3)

        # Botones
        ttk.Button(self, text="Convertir", command=self.convertir, style="TButton")\
            .grid(row=4, column=0, pady=12, sticky="ew")
        ttk.Button(self, text="Limpiar", command=self.limpiar)\
            .grid(row=4, column=1, pady=12, sticky="ew", padx=5)
        ttk.Button(self, text="Salir", command=self.master.destroy)\
            .grid(row=4, column=2, pady=12, sticky="ew")

        # Ajustes de columnas
        for i in range(3):
            self.columnconfigure(i, weight=1)

    def _crear_fila(self, texto, variable, fila):
        ttk.Label(self, text=texto).grid(row=fila, column=0, sticky="e", padx=5, pady=5)
        entry = ttk.Entry(self, textvariable=variable, justify="right", width=18, style="Field.TEntry")
        entry.grid(row=fila, column=1, sticky="ew", pady=5)
        ttk.Button(self, text="Copiar", command=lambda: self.copiar(variable))\
            .grid(row=fila, column=2, padx=5)

    # ---------- Funcionalidad ----------
    def convertir(self):
        try:
            if self.var_c.get():
                c = float(self.var_c.get())
                self.var_f.set(f"{c_to_f(c):.2f}")
                self.var_k.set(f"{c_to_k(c):.2f}")
            elif self.var_f.get():
                f = float(self.var_f.get())
                c = f_to_c(f)
                self.var_c.set(f"{c:.2f}")
                self.var_k.set(f"{c_to_k(c):.2f}")
            elif self.var_k.get():
                k = float(self.var_k.get())
                c = k_to_c(k)
                self.var_c.set(f"{c:.2f}")
                self.var_f.set(f"{c_to_f(c):.2f}")
            else:
                messagebox.showwarning("Aviso", "Debes ingresar un valor en un solo campo.")
        except ValueError:
            messagebox.showerror("Error", "Por favor ingresa un número válido.")

    def limpiar(self):
        self.var_c.set("")
        self.var_f.set("")
        self.var_k.set("")

    def copiar(self, variable):
        valor = variable.get()
        if valor:
            self.master.clipboard_clear()
            self.master.clipboard_append(valor)
            messagebox.showinfo("Copiado", f"'{valor}' copiado al portapapeles")

    def _atajos(self):
        self.master.bind("<Return>", lambda e: self.convertir())
        self.master.bind("<Escape>", lambda e: self.limpiar())


# --------- Main ---------
def main():
    root = tk.Tk()
    root.title("Conversor de Temperatura")
    root.geometry("420x250")
    Conversor(root)
    root.mainloop()

if __name__ == "__main__":
    main()

