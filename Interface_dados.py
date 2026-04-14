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



class Coleta_de_dados:

    def acoes(self):
            # define os widgets de ações
        self.quadro_acoes = tkinter.ttk.Frame(self.tela_lateral)
        self.quadro_acoes.pack(in_=self.tela_lateral, expand=True, fill='both', side='top', anchor='n')

        self.botao_voltar = tkinter.ttk.Button(self.quadro_acoes)
        self.botao_voltar.place(anchor='center', relx=.25, rely=.5, width=70)
        self.botao_avancar = tkinter.ttk.Button(self.quadro_acoes)
        self.botao_avancar.place(anchor='center', relx=.75, rely=.5, width=70)