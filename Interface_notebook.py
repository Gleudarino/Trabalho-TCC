# geral
import tkinter, ttkthemes
from tkinter import ttk

import Interface_resultados
# arquivos do programa
import Sistema_menu, Sistema_salvar_carregar
import Interface_dados

dados_para_salvar = None
lista_interfaces_dados_salvar = None


class Notebook:
    def __init__(self, root: ttkthemes.ThemedTk, traducao, dados: dict) -> None:

        self.notebook = None
        self.lista_abas_notebook: list = []
        self.lista_frame_dados: list = []
        self.lista_interfaces_dados: list = []
        self.lista_frame_resultados: list = []
        self.lista_interfaces_resultados: list = []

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

        for i in range(1, len(self.dados.keys())):
            frame = tkinter.ttk.Frame(self.notebook)
            self.notebook.add(frame, text=self.dados[f"sapata_{i}"]["nome_da_sapata"])
            self.lista_abas_notebook.append(frame)


    def criar_dados(self, indice: int|None = None) -> None:
        global dados_para_salvar, lista_interfaces_dados_salvar
        if indice is None:
            contador_aba = 0
            for aba in self.lista_abas_notebook:
                frame = tkinter.ttk.Frame(aba)
                frame.pack(expand=True, fill="both", side="top", anchor="n")
                self.lista_frame_dados.append(frame)
                self.lista_frame_resultados.append(None)
                self.lista_interfaces_resultados.append(None)

                interface_de_dados = Interface_dados.Coleta_de_dados(self.root, frame, self.tradutor, self.dados, contador_aba, self)
                self.lista_interfaces_dados.append(interface_de_dados)
                contador_aba += 1

        else:
            contador_aba = 0
            self.lista_frame_dados[indice].pack(expand=True, fill="both", side="top", anchor="n")
            for aba in self.lista_abas_notebook:
                if contador_aba == indice:
                    self.lista_frame_resultados[indice].destroy()
                    self.lista_frame_resultados[indice] = None
                    self.lista_interfaces_resultados[indice] = None

                    self.lista_frame_dados[indice].pack(expand=True, fill="both", side="top", anchor="n")
                contador_aba += 1

        dados_para_salvar = self.dados
        lista_interfaces_dados_salvar = self.lista_interfaces_dados


    def criar_resultados(self, indice):
        self.salvar_notebook()
        contador_resultados = 0
        for aba in self.lista_abas_notebook:
            if contador_resultados == indice:
                self.lista_frame_dados[indice].pack_forget()

                frame = tkinter.ttk.Frame(aba)
                frame.pack(expand=True, fill="both", side="top", anchor="n")
                self.lista_frame_resultados[indice] = frame

                interface_de_resultados = Interface_resultados.Mostrar_resultados(self.root, frame, self.tradutor, self.dados, contador_resultados, self)
                self.lista_interfaces_resultados[indice] = interface_de_resultados
            contador_resultados += 1


    def salvar_notebook(self) -> None:
        global dados_para_salvar, lista_interfaces_dados_salvar
        contador = 1
        for aba_notebook in self.lista_interfaces_dados:
            print("DADOS_SAPATA_NOTEBOOK", aba_notebook.obter_dados())
            self.dados[f"sapata_{contador}"].update(aba_notebook.obter_dados())
            contador += 1

        dados_para_salvar = self.dados
        lista_interfaces_dados_salvar = self.lista_interfaces_dados

        atualizar_infos = Sistema_salvar_carregar
        atualizar_infos.atualizar_dados(dados_para_salvar)
        salvar_dados_notebook()

def salvar_dados_notebook():
    global dados_para_salvar, lista_interfaces_dados_salvar

    contador = 1
    for aba_notebook in lista_interfaces_dados_salvar:
        print("DADOS_SAPATA_NOTEBOOK", aba_notebook.obter_dados())
        dados_para_salvar[f"sapata_{contador}"].update(aba_notebook.obter_dados())
        contador += 1
    atualizar_infos = Sistema_salvar_carregar
    atualizar_infos.atualizar_dados(dados_para_salvar)
#