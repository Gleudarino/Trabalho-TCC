import tkinter as tk
from tkinter import ttk
import Sistema_barra_rolagem

root = tk.Tk()


labelframe = ttk.LabelFrame(root, text="Seção")
labelframe.pack(fill="both", expand=True)

scroll1 = Sistema_barra_rolagem.ScrollFrame(labelframe)
scroll1.pack(fill="both", expand=True)

ttk.Entry(scroll1.inner).pack(fill="both", expand=True)

for i in range(30):
    ttk.Button(scroll1.inner, text=f"Botão {i}").pack()





root.mainloop()