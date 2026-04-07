# geral
import tkinter
from tkinter import ttk

# arquivos do programa
import Configuracao_menus


def tela_de_dados(root, dados: dict) -> None:
    global nome_arquivo, quanto_sapata, tela_inicial

    #define a tela
    tela_inicial = tkinter.ttk.Frame(root)
    tela_inicial.pack(expand=True, fill='both')

    #define o texto de entrada
    tela_saudacao = tkinter.ttk.Frame(tela_inicial)
    tela_saudacao.place(relx=0.5, rely=0.5, anchor='s')

    #linha da saudação
    saudacao_texto = tkinter.ttk.Label(tela_saudacao, text='Bem-vindo(a) a tela de dados!')
    saudacao_texto.pack(fill='x', expand=True)
    saudacao_separador = tkinter.ttk.Separator(tela_saudacao, orient="horizontal")
    saudacao_separador.pack(fill='x', expand=True)
    saudacao_texto2 = tkinter.ttk.Label(tela_saudacao, text='\n')
    saudacao_texto2.pack(fill='x', expand=True)