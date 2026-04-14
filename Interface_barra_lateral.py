# geral
import tkinter, ttkthemes
from tkinter import ttk

# arquivos do programa
import Sistema_validacao, Sistema_barra_rolagem

class Barra_lateral:
    def __init__(self, root: ttkthemes.ThemedTk, traducao, dados: dict) -> None:

        self.tela_lateral = None
        self.tela_lateral_scroll = None

            # widgets geral
        self.quadro_info_gerais = None
        self.texto_titulo_geral_arquivo = None
        self.texto_geral_arquivo = None
        self.separador_geral = None

        self.texto_titulo_geral_coeficiente_k_maj = None
        self.intvar_geral_coeficiente_k_maj = None
        self.entrada_geral_coeficiente_k_maj = None

        self.texto_titulo_geral_coeficiente_gama_f = None
        self.intvar_geral_coeficiente_gama_f = None
        self.entrada_geral_coeficiente_gama_f = None

        self.texto_titulo_geral_coeficiente_gama_c = None
        self.intvar_geral_coeficiente_gama_c = None
        self.entrada_geral_coeficiente_gama_c = None

        self.texto_titulo_geral_coeficiente_gama_s = None
        self.intvar_geral_coeficiente_gama_s = None
        self.entrada_geral_coeficiente_gama_s = None

            # widgets sapatas
        self.quadro_info_sapatas = None
        self.lista_quadros_sapata = None
        self.lista_titulos_sapata = None
        self.lista_caixas_sapata = None
        self.lista_variaveis_bitola_sapata = None

            # widgets ações
        self.quadro_acoes = None
        self.botao_aplicar_alteracao = None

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
        traduzir = self.tradutor.traduzir                       # .configure(text=traduzir("tela_lateral."))

            # widgets geral
        self.quadro_info_gerais.configure(text=traduzir("tela_lateral.info_nomes"))
        self.texto_titulo_geral_arquivo.configure(text=traduzir("tela_lateral.arquivo"))
        self.texto_geral_arquivo.configure(text=self.dados["info_arquivo"]["nome_do_arquivo"])

        self.texto_titulo_geral_coeficiente_k_maj.configure(text=f"{traduzir("tela_lateral.coeficiente")} {traduzir("tela_lateral.k_maj")}:")
        self.intvar_geral_coeficiente_k_maj.set(self.dados["info_arquivo"]["coeficientes"]["k_maj"])
        self.texto_titulo_geral_coeficiente_gama_f.configure(text=f"{traduzir("tela_lateral.coeficiente")} {traduzir("grego.gamma")}_f:")
        self.intvar_geral_coeficiente_gama_f.set(self.dados["info_arquivo"]["coeficientes"]["gama_f"])
        self.texto_titulo_geral_coeficiente_gama_c.configure(text=f"{traduzir("tela_lateral.coeficiente")} {traduzir("grego.gamma")}_c:")
        self.intvar_geral_coeficiente_gama_c.set(self.dados["info_arquivo"]["coeficientes"]["gama_c"])
        self.texto_titulo_geral_coeficiente_gama_s.configure(text=f"{traduzir("tela_lateral.coeficiente")} {traduzir("grego.gamma")}_s:")
        self.intvar_geral_coeficiente_gama_s.set(self.dados["info_arquivo"]["coeficientes"]["gama_s"])

            # widgets sapatas
        self.quadro_info_sapatas.configure(text=traduzir("tela_lateral.info_sapatas"))
        for i in range(len(self.lista_quadros_sapata)):
            self.lista_quadros_sapata[i].configure(text=self.dados[f"sapata_{i + 1}"]["nome_da_sapata"])
            self.lista_titulos_sapata[i * 4].configure(text=traduzir("tela_lateral.bitola"))
            self.lista_titulos_sapata[i * 4 + 1].configure(text=traduzir("tela_lateral.altura"))
            self.lista_titulos_sapata[i * 4 + 2].configure(text=traduzir("tela_lateral.lado_1"))
            self.lista_titulos_sapata[i * 4 + 3].configure(text=traduzir("tela_lateral.lado_2"))

        self.botao_aplicar_alteracao.configure(text=traduzir("tela_lateral.alteracao"))

    def barra_lateral(self) -> None:
        # define a tela
        self.tela_lateral = tkinter.ttk.Frame(self.root, width=360, padding=5)
        self.tela_lateral.pack(fill='both', side='left')
        self.tela_lateral.pack_propagate(False)

        self.tela_lateral_scroll = Sistema_barra_rolagem.ScrollFrame(self.tela_lateral)
        self.tela_lateral_scroll.pack(fill="both", expand=True)

        # define os widgets de ações
        self.quadro_acoes = tkinter.ttk.Labelframe(self.tela_lateral, padding=5)
        self.quadro_acoes.pack(expand=False, fill='both', side='bottom', anchor="center", ipady=40)

        self.botao_aplicar_alteracao = tkinter.ttk.Button(self.quadro_acoes)
        self.botao_aplicar_alteracao.place(anchor="center", relx=.5, rely=.5, relwidth=0.75)

        # define os widgets de informações
        self.info_geral()
        self.info_sapatas()

    def info_geral(self) -> None:
            # define os widgets de informações gerais
        self.quadro_info_gerais = tkinter.ttk.Labelframe(self.tela_lateral_scroll.inner, padding=5)
        self.quadro_info_gerais.pack(expand=True, fill='both', side='top', anchor='n')
        self.quadro_info_gerais.columnconfigure(1, weight=1)
        self.quadro_info_gerais.columnconfigure(3, weight=1)

        self.texto_titulo_geral_arquivo = tkinter.ttk.Label(self.quadro_info_gerais, padding=2.5)
        self.texto_titulo_geral_arquivo.grid(column=0, row=0, sticky='w')
        self.texto_geral_arquivo = tkinter.ttk.Label(self.quadro_info_gerais)
        self.texto_geral_arquivo.grid(column=1, row=0, columnspan=3, sticky='ew')

        self.separador_geral = tkinter.ttk.Separator(self.quadro_info_gerais)
        self.separador_geral.grid(column=0, row=1, columnspan=4, sticky='ew')

        self.texto_titulo_geral_coeficiente_k_maj = tkinter.ttk.Label(self.quadro_info_gerais, padding=2.5)
        self.texto_titulo_geral_coeficiente_k_maj.grid(column=0, row=2, sticky='w')
        self.intvar_geral_coeficiente_k_maj = tkinter.IntVar()
        self.entrada_geral_coeficiente_k_maj = tkinter.ttk.Entry(self.quadro_info_gerais,
                                                                 textvariable=self.intvar_geral_coeficiente_k_maj, validate='key', validatecommand=(self.numero_para_validar, "%P"), width=8)
        self.entrada_geral_coeficiente_k_maj.grid(column=1, row=2, sticky='w')

        self.texto_titulo_geral_coeficiente_gama_f = tkinter.ttk.Label(self.quadro_info_gerais, padding=2.5)
        self.texto_titulo_geral_coeficiente_gama_f.grid(column=0, row=3, sticky='w')
        self.intvar_geral_coeficiente_gama_f = tkinter.IntVar()
        self.entrada_geral_coeficiente_gama_f = tkinter.ttk.Entry(self.quadro_info_gerais,
                                                                  textvariable=self.intvar_geral_coeficiente_gama_f, validate='key', validatecommand=(self.numero_para_validar, "%P"), width=8)
        self.entrada_geral_coeficiente_gama_f.grid(column=1, row=3, sticky='w')

        self.texto_titulo_geral_coeficiente_gama_c = tkinter.ttk.Label(self.quadro_info_gerais, padding=2.5)
        self.texto_titulo_geral_coeficiente_gama_c.grid(column=2, row=2, sticky='w')
        self.intvar_geral_coeficiente_gama_c = tkinter.IntVar()
        self.entrada_geral_coeficiente_gama_c = tkinter.ttk.Entry(self.quadro_info_gerais,
                                                                  textvariable=self.intvar_geral_coeficiente_gama_c, validate='key', validatecommand=(self.numero_para_validar, "%P"), width=8)
        self.entrada_geral_coeficiente_gama_c.grid(column=3, row=2, sticky='w')

        self.texto_titulo_geral_coeficiente_gama_s = tkinter.ttk.Label(self.quadro_info_gerais, padding=2.5)
        self.texto_titulo_geral_coeficiente_gama_s.grid(column=2, row=3, sticky='w')
        self.intvar_geral_coeficiente_gama_s = tkinter.IntVar()
        self.entrada_geral_coeficiente_gama_s = tkinter.ttk.Entry(self.quadro_info_gerais,
                                                                  textvariable=self.intvar_geral_coeficiente_gama_s, validate='key', validatecommand=(self.numero_para_validar, "%P"), width=8)
        self.entrada_geral_coeficiente_gama_s.grid(column=3, row=3, sticky='w')

    def info_sapatas(self):
        #     # define os widgets de informações das sapatas
        self.quadro_info_sapatas = tkinter.ttk.Labelframe(self.tela_lateral_scroll.inner, padding=5)
        self.quadro_info_sapatas.pack(expand=True, fill='both', side='top', anchor='n')

        self.lista_quadros_sapata: list = []
        self.lista_titulos_sapata: list = []
        self.lista_caixas_sapata: list = []
        self.lista_variaveis_bitola_sapata: list = []
        lista_tamanhos_bitola: list = [6.3, 8.0, 10.0, 12.5, 16.0, 20.0, 25.0, 32.0, 40.0]

        for i in range(1, len(self.dados.keys())):
            labelframe = tkinter.ttk.Labelframe(self.quadro_info_sapatas, padding=5)
            labelframe.pack(expand=True, fill='x', side='top', anchor='n')
            labelframe.columnconfigure(1, weight=1)
            self.lista_quadros_sapata.append(labelframe)

            # definir tamanho da bitola da armadura
            floatvar_bitola = tkinter.DoubleVar()
            self.lista_variaveis_bitola_sapata.append(floatvar_bitola)
            titulo_bitola = tkinter.ttk.Label(labelframe, padding=2.5)
            titulo_bitola.grid(column=0, row=0, sticky='w')
            self.lista_titulos_sapata.append(titulo_bitola)
            caixa_selecao_bitola = tkinter.ttk.Combobox(labelframe, textvariable=floatvar_bitola, values=lista_tamanhos_bitola, state='readonly')
            caixa_selecao_bitola.grid(column=1, row=0, sticky='ew')
            caixa_selecao_bitola.current(2)
            self.lista_caixas_sapata.append(caixa_selecao_bitola)

            # definir tamanho para aumentar a altura da sapata
            intvar_altura = tkinter.IntVar()
            self.lista_variaveis_bitola_sapata.append(intvar_altura)
            titulo_altura = tkinter.ttk.Label(labelframe, padding=2.5)
            titulo_altura.grid(column=0, row=1, sticky='w')
            self.lista_titulos_sapata.append(titulo_altura)
            caixa_girar_altura = tkinter.ttk.Spinbox(labelframe, from_=0, to=200, increment=5, textvariable=intvar_altura, validate='key', validatecommand=(self.numero_para_validar, "%P"))
            caixa_girar_altura.grid(column=1, row=1, sticky='ew')
            caixa_girar_altura.set(0)
            self.lista_caixas_sapata.append(caixa_girar_altura)

            # definir tamanho para aumentar o comprimento do lado 1 da sapata
            intvar_lado_1 = tkinter.IntVar()
            self.lista_variaveis_bitola_sapata.append(intvar_lado_1)
            titulo_lado_1 = tkinter.ttk.Label(labelframe, padding=2.5)
            titulo_lado_1.grid(column=0, row=2, sticky='w')
            self.lista_titulos_sapata.append(titulo_lado_1)
            caixa_girar_lado_1 = tkinter.ttk.Spinbox(labelframe, from_=0, to=200, increment=5, textvariable=intvar_lado_1, validate='key', validatecommand=(self.numero_para_validar, "%P"))
            caixa_girar_lado_1.grid(column=1, row=2, sticky='ew')
            caixa_girar_lado_1.set(0)
            self.lista_caixas_sapata.append(caixa_girar_lado_1)

            # definir tamanho para aumentar o comprimento do lado 1 da sapata
            intvar_lado_2 = tkinter.IntVar()
            self.lista_variaveis_bitola_sapata.append(intvar_lado_2)
            titulo_lado_2 = tkinter.ttk.Label(labelframe, padding=2.5)
            titulo_lado_2.grid(column=0, row=3, sticky='w')
            self.lista_titulos_sapata.append(titulo_lado_2)
            caixa_girar_lado_2 = tkinter.ttk.Spinbox(labelframe, from_=0, to=200, increment=5, textvariable=intvar_lado_2, validate='key', validatecommand=(self.numero_para_validar, "%P"))
            caixa_girar_lado_2.grid(column=1, row=3, sticky='ew')
            caixa_girar_lado_2.set(0)
            self.lista_caixas_sapata.append(caixa_girar_lado_2)