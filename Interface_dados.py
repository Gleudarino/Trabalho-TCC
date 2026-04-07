# geral
import tkinter, ttkthemes
from tkinter import ttk

# arquivos do programa
import Sistema_validacao


def tela_de_dados(root: ttkthemes.ThemedTk, dados: dict) -> None:
    # definir atalhos e configurações
    # root.bind("<Return>", lambda event: avancar())
    # root.bind("<KP_Enter>", lambda event: avancar())


    # define a tela
    tela_dados = tkinter.ttk.Frame(root)
    tela_dados.pack(expand=True, fill='both', side='left')

    #define o texto de entrada
    tela_saudacao = tkinter.ttk.Frame(tela_dados)
    tela_saudacao.place(relx=0.5, rely=0.5, anchor='s')

    #linha da saudação
    saudacao_texto = tkinter.ttk.Label(tela_saudacao, text='Bem-vindo(a) a tela de dados!')
    saudacao_texto.pack(fill='x', expand=True)
    saudacao_separador = tkinter.ttk.Separator(tela_saudacao, orient="horizontal")
    saudacao_separador.pack(fill='x', expand=True)
    saudacao_texto2 = tkinter.ttk.Label(tela_saudacao, text='\n')
    saudacao_texto2.pack(fill='x', expand=True)