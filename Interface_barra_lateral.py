# geral
import tkinter, ttkthemes
from tkinter import ttk

# arquivos do programa
import Sistema_validacao

class Barra_lateral:
    def __init__(self, root: ttkthemes.ThemedTk, traducao, dados: dict) -> None:

        self.tela_lateral = None
        self.quadro_info_gerais = None
        self.texto_titulo_geral_arquivo = None
        self.texto_geral_arquivo = None
        self.separador_geral = None
        self.lista_titulo_nome_sapata = None
        self.lista_nome_sapata = None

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
        self.quadro_info_gerais.configure(text=traduzir("tela_lateral.info_nomes"))
        self.texto_titulo_geral_arquivo.configure(text=traduzir("tela_lateral.arquivo"))
        self.texto_geral_arquivo.configure(text=self.dados["nome_do_arquivo"])

        for i in range(len(self.lista_titulo_nome_sapata)):
            self.lista_titulo_nome_sapata[i].configure(text=f"{traduzir("tela_lateral.sapata")} {str(i + 1)}:")
            self.lista_nome_sapata[i].configure(text=f"{self.dados[f"sapata_{i + 1}"]["nome_da_sapata"]}")


    def barra_lateral(self) -> None:
        # define a tela
        self.tela_lateral = tkinter.ttk.Frame(self.root)
        self.tela_lateral.pack(expand=True, fill='y', side='left')

        # define os widgets de informações gerais
        self.quadro_info_gerais = tkinter.ttk.Labelframe(self.tela_lateral)
        self.quadro_info_gerais.pack(in_=self.tela_lateral, expand=True, fill='x', side='top', anchor='n')

        self.texto_titulo_geral_arquivo = tkinter.ttk.Label(self.quadro_info_gerais)
        self.texto_titulo_geral_arquivo.grid(column=0, row=0, sticky='w')
        self.texto_geral_arquivo = tkinter.ttk.Label(self.quadro_info_gerais)
        self.texto_geral_arquivo.grid(column=1, row=0, sticky='ew')

        self.separador_geral = tkinter.ttk.Separator(self.quadro_info_gerais)
        self.separador_geral.grid(column=0, row=1, columnspan=2, sticky='ew')

        self.texto_titulo_geral_coeficiente_k_maj = tkinter.ttk.Label(self.quadro_info_gerais)
        self.texto_titulo_geral_coeficiente_k_maj.grid(column=0, row=2, sticky='w')
        self.intvar_geral_coeficiente_k_maj = tkinter.IntVar()
        self.entrada_geral_coeficiente_k_maj = tkinter.ttk.Entry(self.quadro_info_gerais, textvariable=self.intvar_geral_coeficiente_k_maj, validate='key', validatecommand=(self.numero_para_validar, "%P"), width=5)
        self.entrada_geral_coeficiente_k_maj.grid(column=1, row=2, columnspan=2, sticky='w')

        self.texto_titulo_geral_coeficiente_gama_f = tkinter.ttk.Label(self.quadro_info_gerais)
        self.texto_titulo_geral_coeficiente_gama_f.grid(column=0, row=3, sticky='w')
        self.intvar_geral_coeficiente_gama_f = tkinter.IntVar()
        self.entrada_geral_coeficiente_gama_f = tkinter.ttk.Entry(self.quadro_info_gerais, textvariable=self.intvar_geral_coeficiente_gama_f, validate='key', validatecommand=(self.numero_para_validar, "%P"), width=5)
        self.entrada_geral_coeficiente_gama_f.grid(column=1, row=3, columnspan=2, sticky='w')

        self.texto_titulo_geral_coeficiente_gama_c = tkinter.ttk.Label(self.quadro_info_gerais)
        self.texto_titulo_geral_coeficiente_gama_c.grid(column=0, row=4, sticky='w')
        self.intvar_geral_coeficiente_gama_c = tkinter.IntVar()
        self.entrada_geral_coeficiente_gama_c = tkinter.ttk.Entry(self.quadro_info_gerais, textvariable=self.intvar_geral_coeficiente_gama_c, validate='key', validatecommand=(self.numero_para_validar, "%P"), width=5)
        self.entrada_geral_coeficiente_gama_c.grid(column=1, row=4, columnspan=2, sticky='w')

        self.texto_titulo_geral_coeficiente_gama_s = tkinter.ttk.Label(self.quadro_info_gerais)
        self.texto_titulo_geral_coeficiente_gama_s.grid(column=0, row=5, sticky='w')
        self.intvar_geral_coeficiente_gama_s = tkinter.IntVar()
        self.entrada_geral_coeficiente_gama_s = tkinter.ttk.Entry(self.quadro_info_gerais, textvariable=self.intvar_geral_coeficiente_gama_s, validate='key', validatecommand=(self.numero_para_validar, "%P"), width=5)
        self.entrada_geral_coeficiente_gama_s.grid(column=1, row=5, columnspan=2, sticky='w')




        self.lista_titulo_nome_sapata: list = []
        self.lista_nome_sapata: list = []
        # self.criar_caixas_de_texto()

        # define os widgets de informações das sapatas
        self.quadro_info_sapatas = tkinter.ttk.Labelframe(self.tela_lateral)
        self.quadro_info_sapatas.pack(in_=self.tela_lateral, expand=True, fill='x', side='top', anchor='n')



    def criar_caixas_de_texto(self) -> None:
        for i in range(1, len(self.dados.keys())):
            contador_row = i + 1
            texto_titulo_nome_sapata = tkinter.ttk.Label(self.quadro_info_gerais)
            texto_titulo_nome_sapata.grid(column=0, row=contador_row, sticky='w')
            self.lista_titulo_nome_sapata.append(texto_titulo_nome_sapata)

            texto_nome_sapata = tkinter.ttk.Label(self.quadro_info_gerais)
            texto_nome_sapata.grid(column=1, row=contador_row, sticky='ew')
            self.lista_nome_sapata.append(texto_nome_sapata)

