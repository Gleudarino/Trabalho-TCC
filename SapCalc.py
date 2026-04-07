# geral
import tkinter
import ttkthemes

# para ícone
import os
import sys
from PIL import Image, ImageTk
"""
import tkinter as tk
from tkinter import ttk, font, filedialog, messagebox
from ttkthemes import ThemedTk
import json
"""
# arquivos do programa
import Interface_inicial, Configuracao_menus, Salvar_carregar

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
    root.geometry("1280x720+10+10")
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
    Configuracao_menus.barra_de_menu(root)
    Configuracao_menus.estilos(root, True)
    Configuracao_menus.unidades(root, True)

    #definir os atalhos
    root.bind("<Control-s>", lambda event: Salvar_carregar.salvar(False))
    root.bind("<Control-S>", lambda event: Salvar_carregar.salvar(False))
    #root.bind("<Return>", lambda event: avancar(root))
    #root.bind("<KP_Enter>", lambda event: avancar(root))

    def inicio() -> None:
        Interface_inicial.tela_de_inicio(root)

    # rodar continuamente o programa
    inicio()
    root.mainloop()

if __name__ == '__main__':
    principal()

