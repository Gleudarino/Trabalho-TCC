# geral
import tkinter, ttkthemes
from tkinter import ttk

# arquivos do programa
import Sistema_validacao

class Barra_lateral:
    def __init__(self, root: ttkthemes.ThemedTk, traducao, dados: dict) -> None:

        # inicialização
        self.root = root
        self.dados = dados
        self.texto_para_validar = self.root.register(Sistema_validacao.validar_texto)
        self.numero_para_validar = self.root.register(Sistema_validacao.validar_numero)
        self.tradutor = traducao
        self.tradutor.registrar(self.atualizar_texto)
        self.barra_lateral()
        self.atualizar_texto()


    def atualizar_texto(self) -> None:
        traduzir = self.tradutor.traduzir

        # .configure(text=traduzir("tela_lateral."))
        self.quadro_info_nomes.configure(text=traduzir("tela_lateral.info_nomes"))
        self.texto_titulo_info_arquivo.configure(text=traduzir("tela_lateral.arquivo"))


    def barra_lateral(self) -> None:
        # define a tela
        self.tela_lateral = tkinter.ttk.Frame(self.root)
        self.tela_lateral.pack(expand=True, fill='y', side='left')

        # define os widgets de informaçõese dos nomes
        self.quadro_info_nomes = tkinter.ttk.Labelframe(self.tela_lateral)
        self.quadro_info_nomes.pack(in_=self.tela_lateral, expand=True, fill='x', side='top', anchor='n')

        self.texto_titulo_info_arquivo = tkinter.ttk.Label(self.quadro_info_nomes)
        self.texto_titulo_info_arquivo.grid(column=0, row=0, sticky='w')
        self.texto_info_arquivo = tkinter.ttk.Label(self.quadro_info_nomes)
        self.texto_info_arquivo.grid(column=1, row=0, sticky='ew')
        self.separador_info = tkinter.ttk.Separator(self.quadro_info_nomes)
        self.separador_info.grid(column=0, row=1, columnspan=2, sticky='ew')
        self.lista_titulo_nome_sapata: list = []
        self.lista_nome_sapata: list = []
        self.criar_caixas_de_texto()


    def criar_caixas_de_texto(self) -> None:
        for i in range(1, len(self.dados.keys())):
            contador_row = i + 1
            texto_titulo_nome_sapata = tkinter.ttk.Label(self.quadro_info_nomes)
            texto_titulo_nome_sapata.grid(column=0, row=contador_row, sticky='w')
            self.lista_titulo_nome_sapata.append(texto_titulo_nome_sapata)

            texto_nome_sapata = tkinter.ttk.Label(self.quadro_info_nomes)
            texto_nome_sapata.grid(column=1, row=contador_row, sticky='ew')
            self.lista_nome_sapata.append(texto_nome_sapata)

        self.atualizar_texto()
