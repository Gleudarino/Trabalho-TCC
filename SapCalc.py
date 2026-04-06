#Geral
import tkinter as tk
from tkinter import ttk, font, filedialog, messagebox
from ttkthemes import ThemedTk
import json
import os
import sys
#Para ícone
from PIL import Image, ImageTk

#Arquivos do programa


#Variáveis importantes
root = None
arquivo_dados = None
caminho_arquivo_salvo = None
""" Listas de unidades
unidade_comprimento = ('m', 'cm', 'mm')
unidade_forca = ('N', 'kN')
unidade_momento = ('N.m', 'kN.m', 'kN.cm')
unidade_tensao = ('MPa', 'kN/cm²', 'kgf/cm²')
unidade_bitola = ('cm', 'mm')"""
unidades_atuais = {"comprimento": "cm", "força": "kN", "momento": "kN.cm", "tensão": "kN/cm²", "área": "cm²", "bitola": "mm", "casas decimais": 4}


def principal() -> None:
    # criar janela
    root = ThemedTk()
    root.title("SapCalc")
    root.geometry("1280x720+10+10")
    root.resizable(False, False)

    # definir o ícone do app
    def recurso_caminho(caminho):
        """Retorna caminho absoluto, compatível com o executável"""
        try:
            caminho_base = sys._MEIPASS
        except AttributeError:
            caminho_base = os.path.abspath(".")
        return os.path.join(caminho_base, caminho)
    caminho_imagem = recurso_caminho("icone.png")
    imagem = Image.open(caminho_imagem)
    icone = ImageTk.PhotoImage(imagem)
    root.iconphoto(True, icone)

    #Roda continuamente o programa
    root.mainloop()

if __name__ == '__main__':
    principal()

