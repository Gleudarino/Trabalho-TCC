# geral
import tkinter, ttkthemes
from tkinter import ttk

# arquivos do programa
import Sistema_menu, Sistema_salvar_carregar
import Interface_dados


class Notebook:
    def __init__(self, root: ttkthemes.ThemedTk, traducao, dados: dict) -> None:

        self.notebook = None
        self.lista_abas_notebook = None
        self.lista_interfaces_dados = None

        # inicialização
        self.root = root
        self.dados = dados
        self.tradutor = traducao
        self.root.bind("<Control-s>", lambda event: self.salvar_notebook(), add="+")
        self.root.bind("<Control-s>", lambda event: Sistema_menu.salvar(), add="+")
        self.root.bind("<Control-S>", lambda event: self.salvar_notebook(), add="+")
        self.root.bind("<Control-S>", lambda event: Sistema_menu.salvar(), add="+")
        self.criar_notebook()
        self.criar_dados()


    def criar_notebook (self) -> None:
        self.notebook = tkinter.ttk.Notebook(self.root, padding=5)
        self.notebook.pack(expand=True, fill='both', side='left')

        self.lista_abas_notebook: list = []

        for i in range(1, len(self.dados.keys())):
            frame = tkinter.ttk.Frame(self.notebook)
            self.notebook.add(frame, text=self.dados[f"sapata_{i}"]["nome_da_sapata"])
            self.lista_abas_notebook.append(frame)


    def criar_dados(self) -> None:
        self.lista_interfaces_dados: list = []
        for aba in self.lista_abas_notebook:
            interface_de_dados = Interface_dados.Coleta_de_dados(self.root, aba, self.tradutor, self.dados)
            self.lista_interfaces_dados.append(interface_de_dados)


    def salvar_notebook(self) -> None:
        contador = 1
        for aba_notebook in self.lista_interfaces_dados:
            self.dados[f"sapata_{contador}"].update(aba_notebook.obter_dados())
            contador += 1
        atualizar_infos = Sistema_salvar_carregar
        atualizar_infos.atualizar_dados(self.dados)