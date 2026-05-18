# geral
import ttkthemes, os, sys
from PIL import Image, ImageTk
"""
import tkinter as tk
from tkinter import ttk, font, filedialog, messagebox
from ttkthemes import ThemedTk
import json
"""

# arquivos do programa
import Interface_inicial, Sistema_menu, Sistema_traducao

#Variáveis importantes
""" Listas de unidades
unidade_comprimento = ('m', 'cm', 'mm')
unidade_forca = ('N', 'kN')
unidade_momento = ('N.m', 'kN.m', 'kN.cm')
unidade_tensao = ('MPa', 'kN/cm²', 'kgf/cm²')
unidade_bitola = ('cm', 'mm')"""
unidades_atuais = {"comprimento": "cm", "força": "kN", "momento": "kN.cm", "tensão": "kN/cm²", "área": "cm²", "bitola": "mm", "casas decimais": 4}


def principal() -> None:
    # criar janela
    root = ttkthemes.ThemedTk()
    root.title("SapCalc")
    root.geometry("1080x720+10+10")
    root.resizable(False, False)

    # definir o ícone do app
    def recurso_caminho(caminho):
        # Retorna caminho absoluto, compatível com o executável
        try:
            caminho_base = sys._MEIPASS
        except AttributeError:
            caminho_base = os.path.abspath(".")
        return os.path.join(caminho_base, caminho)
    caminho_imagem = recurso_caminho("icone.png")
    imagem = Image.open(caminho_imagem)
    icone = ImageTk.PhotoImage(imagem)
    root.iconphoto(True, icone)

    # definir outros itens
    tradutor = Sistema_traducao.Tradutor("pt")
    Sistema_menu.barra_de_menu(root, tradutor, True)
    Sistema_menu.estilos(root, True)
    Sistema_menu.unidades(root, True)
    Sistema_menu.reiniciar(root)
    root.bind("<Control-n>", lambda event: Sistema_menu.reiniciar(root))
    root.bind("<Control-N>", lambda event: Sistema_menu.reiniciar(root))
    root.bind("<Control-a>", lambda event: Sistema_menu.carregar(root))
    root.bind("<Control-A>", lambda event: Sistema_menu.carregar(root))

    # rodar continuamente o programa
    root.mainloop()

if __name__ == '__main__':
    principal()

