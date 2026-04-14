# geral
import tkinter as tk
from tkinter import ttk

class ScrollFrame(ttk.Frame):
    def __init__(self, master, orient="vertical", *args, **kwargs):
        super().__init__(master, *args, **kwargs)

        self.canvas = tk.Canvas(self, highlightthickness=0)
        self.scrollbar = ttk.Scrollbar(self, orient=orient)

        if orient == "vertical":
            self.scrollbar.config(command=self.canvas.yview)
            self.canvas.config(yscrollcommand=self.scrollbar.set)
        else:
            self.scrollbar.config(command=self.canvas.xview)
            self.canvas.config(xscrollcommand=self.scrollbar.set)

        # Frame interno
        self.inner = ttk.Frame(self.canvas)

        # Coloca o frame dentro do canvas
        self.window = self.canvas.create_window((0, 0), window=self.inner, anchor="nw")

        # Atualiza área de rolagem
        self.inner.bind("<Configure>", self._on_frame_configure)
        self.inner.bind("<Enter>", self._bind_mousewheel)
        self.inner.bind("<Leave>", self._unbind_mousewheel)

        # Ajusta largura automaticamente
        self.canvas.bind("<Configure>", self._on_canvas_configure)

        # Layout
        if orient == "vertical":
            self.canvas.pack(side="left", fill="both", expand=True)
            self.scrollbar.pack(side="right", fill="y")
        else:
            self.canvas.pack(side="top", fill="both", expand=True)
            self.scrollbar.pack(side="bottom", fill="x")



    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _bind_mousewheel(self, event):
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

    def _unbind_mousewheel(self, event):
        self.canvas.unbind_all("<MouseWheel>")

    def _on_frame_configure(self, event):
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_canvas_configure(self, event):
        self.canvas.itemconfig(self.window, width=event.width)
