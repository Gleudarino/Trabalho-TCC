# geral
import tkinter, ttkthemes
from tkinter import ttk

# arquivos do programa
import Sistema_validacao, Sistema_barra_rolagem, Sistema_menu, Sistema_salvar_carregar

dados = None
trad = None
doublevar_geral_coeficiente_k_maj = None
doublevar_geral_coeficiente_gama_f = None
doublevar_geral_coeficiente_gama_c = None
doublevar_geral_coeficiente_gama_s = None
lista_variaveis_bitola_sapata = None


class Barra_lateral:
    def __init__(self, root: ttkthemes.ThemedTk, traducao, dados: dict) -> None:
        global trad

        self.tela_lateral = None
        self.tela_lateral_scroll = None

        # widgets geral
        self.quadro_info_gerais = None
        self.texto_titulo_geral_arquivo = None
        self.texto_geral_arquivo = None
        self.separador_geral = None

        self.texto_titulo_geral_coeficiente_k_maj = None
        self.entrada_geral_coeficiente_k_maj = None
        self.texto_titulo_geral_coeficiente_gama_f = None
        self.entrada_geral_coeficiente_gama_f = None
        self.texto_titulo_geral_coeficiente_gama_c = None
        self.entrada_geral_coeficiente_gama_c = None
        self.texto_titulo_geral_coeficiente_gama_s = None
        self.entrada_geral_coeficiente_gama_s = None

        self.doublevar_geral_coeficiente_k_maj = None
        self.doublevar_geral_coeficiente_gama_f = None
        self.doublevar_geral_coeficiente_gama_c = None
        self.doublevar_geral_coeficiente_gama_s = None

        # widgets sapatas
        self.quadro_info_sapatas = None
        self.lista_rigidez = None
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
        trad = self.tradutor
        self.tradutor.registrar(self.atualizar_texto)
        self.root.bind("<Control-s>", lambda event: self.salvar_lateral())
        self.root.bind("<Control-S>", lambda event: self.salvar_lateral())
        self.barra_lateral()
        self.atualizar_texto()
        self.carregar_lateral()
        self.salvar_lateral()


    def atualizar_texto(self) -> None:
        traduzir = self.tradutor.traduzir                       # .configure(text=traduzir("tela_lateral."))

        try:
            # widgets geral
            self.quadro_info_gerais.configure(text=traduzir("tela_lateral.info_nomes"))
            self.texto_titulo_geral_arquivo.configure(text=traduzir("tela_lateral.arquivo"))
            self.texto_geral_arquivo.configure(text=self.dados["info_arquivo"]["nome_do_arquivo"])

            self.texto_titulo_geral_coeficiente_k_maj.configure(text=f"{traduzir("tela_lateral.coeficiente")} {traduzir("tela_lateral.k_maj")}:")
            self.texto_titulo_geral_coeficiente_gama_f.configure(text=f"{traduzir("tela_lateral.coeficiente")} {traduzir("grego.gamma")}_f:")
            self.texto_titulo_geral_coeficiente_gama_c.configure(text=f"{traduzir("tela_lateral.coeficiente")} {traduzir("grego.gamma")}_c:")
            self.texto_titulo_geral_coeficiente_gama_s.configure(text=f"{traduzir("tela_lateral.coeficiente")} {traduzir("grego.gamma")}_s:")

            self.doublevar_geral_coeficiente_k_maj.set(self.dados["info_arquivo"]["coeficientes"]["k_maj"])
            self.doublevar_geral_coeficiente_gama_f.set(self.dados["info_arquivo"]["coeficientes"]["gama_f"])
            self.doublevar_geral_coeficiente_gama_c.set(self.dados["info_arquivo"]["coeficientes"]["gama_c"])
            self.doublevar_geral_coeficiente_gama_s.set(self.dados["info_arquivo"]["coeficientes"]["gama_s"])

            # widgets sapatas
            self.quadro_info_sapatas.configure(text=traduzir("tela_lateral.info_sapatas"))
            for i in range(len(self.lista_quadros_sapata)):
                self.lista_quadros_sapata[i].configure(text=self.dados[f"sapata_{i + 1}"]["nome_da_sapata"])

                self.lista_rigidez = [traduzir("tela_lateral.rigido"), traduzir("tela_lateral.flexivel")]
                self.lista_caixas_sapata[i * 5]["values"] = self.lista_rigidez
                self.lista_caixas_sapata[i * 5].current(0)

                self.lista_titulos_sapata[i * 5].configure(text=traduzir("tela_lateral.rigidez"))
                self.lista_titulos_sapata[i * 5 + 1].configure(text=traduzir("tela_lateral.bitola"))
                self.lista_titulos_sapata[i * 5 + 2].configure(text=traduzir("tela_lateral.altura"))
                self.lista_titulos_sapata[i * 5 + 3].configure(text=traduzir("tela_lateral.lado_1"))
                self.lista_titulos_sapata[i * 5 + 4].configure(text=traduzir("tela_lateral.lado_2"))

            self.botao_aplicar_alteracao.configure(text=traduzir("tela_lateral.alteracao"))

        except KeyError as erro:
            pass


    def barra_lateral(self) -> None:
        # define a tela
        self.tela_lateral = tkinter.ttk.Frame(self.root, width=360, padding=5)
        self.tela_lateral.pack(fill='both', side='left')
        self.tela_lateral.pack_propagate(False)

        self.tela_lateral_scroll = Sistema_barra_rolagem.ScrollFrame(self.tela_lateral)
        self.tela_lateral_scroll.pack(fill="both", expand=True)

        # define os widgets de ações
        self.quadro_acoes = tkinter.ttk.Frame(self.tela_lateral, relief="groove", borderwidth=1, padding=5)
        self.quadro_acoes.pack(expand=False, fill='both', side='bottom', anchor="center", ipady=40, pady=8)

        self.botao_aplicar_alteracao = tkinter.ttk.Button(self.quadro_acoes, command=lambda: self.salvar_lateral())
        self.botao_aplicar_alteracao.place(anchor="center", relx=.5, rely=.5, relwidth=0.75)

        # define os widgets de informações
        self.info_geral()
        self.info_sapatas()


    def info_geral(self) -> None:
        # define os widgets de informações gerais
        self.quadro_info_gerais = ttk.Labelframe(self.tela_lateral_scroll.inner, padding=5)
        self.quadro_info_gerais.pack(expand=True, fill="both", side="top", anchor="n")

        # configuração das colunas
        self.quadro_info_gerais.columnconfigure(0, weight=0)
        self.quadro_info_gerais.columnconfigure(1, weight=1)
        self.quadro_info_gerais.columnconfigure(2, weight=0)
        self.quadro_info_gerais.columnconfigure(3, weight=1)
        padx = 5
        pady = 3

        # variáveis
        self.doublevar_geral_coeficiente_k_maj = tkinter.DoubleVar()
        self.doublevar_geral_coeficiente_gama_f = tkinter.DoubleVar()
        self.doublevar_geral_coeficiente_gama_c = tkinter.DoubleVar()
        self.doublevar_geral_coeficiente_gama_s = tkinter.DoubleVar()

        # arquivo
        self.texto_titulo_geral_arquivo = ttk.Label(self.quadro_info_gerais)
        self.texto_titulo_geral_arquivo.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
        self.texto_geral_arquivo = ttk.Label(self.quadro_info_gerais)
        self.texto_geral_arquivo.grid(column=1, row=0, columnspan=3, sticky="ew", padx=padx, pady=pady)

        # separador
        self.separador_geral = ttk.Separator(self.quadro_info_gerais)
        self.separador_geral.grid(column=0, row=1, columnspan=4, sticky="ew", padx=padx, pady=8)

        # K_maj
        self.texto_titulo_geral_coeficiente_k_maj = ttk.Label(self.quadro_info_gerais)
        self.texto_titulo_geral_coeficiente_k_maj.grid(column=0, row=2, sticky="w", padx=padx, pady=pady)
        self.entrada_geral_coeficiente_k_maj = ttk.Entry(self.quadro_info_gerais, textvariable=self.doublevar_geral_coeficiente_k_maj, validate="key", validatecommand=(self.numero_para_validar, "%P"), width=8)
        self.entrada_geral_coeficiente_k_maj.grid(column=1, row=2, sticky="w", padx=padx, pady=pady)

        # gama_f
        self.texto_titulo_geral_coeficiente_gama_f = ttk.Label(self.quadro_info_gerais)
        self.texto_titulo_geral_coeficiente_gama_f.grid(column=0, row=3, sticky="w", padx=padx, pady=pady)
        self.entrada_geral_coeficiente_gama_f = ttk.Entry(self.quadro_info_gerais, textvariable=self.doublevar_geral_coeficiente_gama_f, validate="key", validatecommand=(self.numero_para_validar, "%P"), width=8)
        self.entrada_geral_coeficiente_gama_f.grid(column=1, row=3, sticky="w", padx=padx, pady=pady)

        # gama_c
        self.texto_titulo_geral_coeficiente_gama_c = ttk.Label(self.quadro_info_gerais)
        self.texto_titulo_geral_coeficiente_gama_c.grid(column=2, row=2, sticky="w", padx=padx, pady=pady)
        self.entrada_geral_coeficiente_gama_c = ttk.Entry(self.quadro_info_gerais, textvariable=self.doublevar_geral_coeficiente_gama_c, validate="key", validatecommand=(self.numero_para_validar, "%P"), width=8)
        self.entrada_geral_coeficiente_gama_c.grid(column=3, row=2, sticky="w", padx=padx, pady=pady)

        # gama_s
        self.texto_titulo_geral_coeficiente_gama_s = ttk.Label(self.quadro_info_gerais)
        self.texto_titulo_geral_coeficiente_gama_s.grid(column=2, row=3, sticky="w", padx=padx, pady=pady)
        self.entrada_geral_coeficiente_gama_s = ttk.Entry(self.quadro_info_gerais, textvariable=self.doublevar_geral_coeficiente_gama_s, validate="key", validatecommand=(self.numero_para_validar, "%P"), width=8)
        self.entrada_geral_coeficiente_gama_s.grid(column=3, row=3, sticky="w", padx=padx, pady=pady)


    def info_sapatas(self):
        # define os widgets de informações das sapatas
        self.quadro_info_sapatas = ttk.Labelframe(self.tela_lateral_scroll.inner, padding=5)
        self.quadro_info_sapatas.pack(expand=True, fill="both", side="top", anchor="n")

        # listas
        self.lista_quadros_sapata: list = []
        self.lista_titulos_sapata: list = []
        self.lista_caixas_sapata: list = []
        self.lista_variaveis_bitola_sapata: list = []
        self.lista_rigidez: list = [0, 1]
        lista_tamanhos_bitola: list = [6.3, 8.0, 10.0, 12.5, 16.0, 20.0, 25.0, 32.0, 40.0]
        padx = 5
        pady = 3
        width = 8

        for i in range(1, len(self.dados.keys())):
            labelframe = ttk.Labelframe(self.quadro_info_sapatas, padding=5)
            labelframe.pack(expand=True, fill="x", side="top", anchor="n")

            # configuração das colunas
            labelframe.columnconfigure(0, weight=1)
            labelframe.columnconfigure(1, weight=0)
            self.lista_quadros_sapata.append(labelframe)

            # rigidez
            stringvar_rigidez = tkinter.StringVar()
            self.lista_variaveis_bitola_sapata.append(stringvar_rigidez)
            titulo_rigidez = ttk.Label(labelframe)
            titulo_rigidez.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
            self.lista_titulos_sapata.append(titulo_rigidez)
            caixa_selecao_rigidez = ttk.Combobox(labelframe, textvariable=stringvar_rigidez, values=self.lista_rigidez, state="readonly", width=width)
            caixa_selecao_rigidez.grid(column=1, row=0, sticky="ew", padx=padx, pady=pady)
            caixa_selecao_rigidez.current(0)
            self.lista_caixas_sapata.append(caixa_selecao_rigidez)

            # bitola
            doublevar_bitola = tkinter.DoubleVar()
            self.lista_variaveis_bitola_sapata.append(doublevar_bitola)
            titulo_bitola = ttk.Label(labelframe)
            titulo_bitola.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)
            self.lista_titulos_sapata.append(titulo_bitola)
            caixa_selecao_bitola = ttk.Combobox(labelframe, textvariable=doublevar_bitola, values=lista_tamanhos_bitola, state="readonly", width=width)
            caixa_selecao_bitola.grid(column=1, row=1, sticky="ew", padx=padx, pady=pady)
            caixa_selecao_bitola.current(2)
            self.lista_caixas_sapata.append(caixa_selecao_bitola)

            # altura
            intvar_altura = tkinter.IntVar()
            self.lista_variaveis_bitola_sapata.append(intvar_altura)
            titulo_altura = ttk.Label(labelframe)
            titulo_altura.grid(column=0, row=2, sticky="w", padx=padx, pady=pady)
            self.lista_titulos_sapata.append(titulo_altura)
            caixa_girar_altura = ttk.Spinbox(labelframe, from_=0, to=200, increment=5, textvariable=intvar_altura, validate="key", validatecommand=(self.numero_para_validar, "%P"), width=width)
            caixa_girar_altura.grid(column=1, row=2, sticky="ew", padx=padx, pady=pady)
            caixa_girar_altura.set(0)
            self.lista_caixas_sapata.append(caixa_girar_altura)

            # lado 1
            intvar_lado_1 = tkinter.IntVar()
            self.lista_variaveis_bitola_sapata.append(intvar_lado_1)
            titulo_lado_1 = ttk.Label(labelframe)
            titulo_lado_1.grid(column=0, row=3, sticky="w", padx=padx, pady=pady)
            self.lista_titulos_sapata.append(titulo_lado_1)
            caixa_girar_lado_1 = ttk.Spinbox(labelframe, from_=0, to=200, increment=5, textvariable=intvar_lado_1, validate="key", validatecommand=(self.numero_para_validar, "%P"), width=width)
            caixa_girar_lado_1.grid(column=1, row=3, sticky="ew", padx=padx, pady=pady)
            caixa_girar_lado_1.set(0)
            self.lista_caixas_sapata.append(caixa_girar_lado_1)

            # lado 2
            intvar_lado_2 = tkinter.IntVar()
            self.lista_variaveis_bitola_sapata.append(intvar_lado_2)
            titulo_lado_2 = ttk.Label(labelframe)
            titulo_lado_2.grid(column=0, row=4, sticky="w", padx=padx, pady=pady)
            self.lista_titulos_sapata.append(titulo_lado_2)
            caixa_girar_lado_2 = ttk.Spinbox(labelframe, from_=0, to=200, increment=5, textvariable=intvar_lado_2, validate="key", validatecommand=(self.numero_para_validar, "%P"), width=width)
            caixa_girar_lado_2.grid(column=1, row=4, sticky="ew", padx=padx, pady=pady)
            caixa_girar_lado_2.set(0)
            self.lista_caixas_sapata.append(caixa_girar_lado_2)

    def carregar_lateral(self):
        try:
            self.doublevar_geral_coeficiente_k_maj.set(self.dados["info_arquivo"]["coeficientes"]['k_maj'])
            self.doublevar_geral_coeficiente_gama_f.set(self.dados["info_arquivo"]["coeficientes"]['gama_f'])
            self.doublevar_geral_coeficiente_gama_c.set(self.dados["info_arquivo"]["coeficientes"]['gama_c'])
            self.doublevar_geral_coeficiente_gama_s.set(self.dados["info_arquivo"]["coeficientes"]['gama_s'])

            contador = 0
            traduzir = self.tradutor.traduzir
            for i in range(1, len(self.dados.keys())):
                if self.dados[f"sapata_{i}"]["rigidez"] == True:
                    self.lista_variaveis_bitola_sapata[0 + contador].set(traduzir("tela_lateral.rigido"))
                else:
                    self.lista_variaveis_bitola_sapata[0 + contador].set(traduzir("tela_lateral.flexivel"))

                self.lista_variaveis_bitola_sapata[1 + contador].set(self.dados[f"sapata_{i}"]["bitola_sapata"])
                self.lista_variaveis_bitola_sapata[2 + contador].set(self.dados[f"sapata_{i}"]["aumentar_altura"])
                self.lista_variaveis_bitola_sapata[3 + contador].set(self.dados[f"sapata_{i}"]["aumentar_lado_1"])
                self.lista_variaveis_bitola_sapata[4 + contador].set(self.dados[f"sapata_{i}"]["aumentar_lado_2"])

                contador += 5

        except KeyError as erro:
            pass


    def salvar_lateral(self) -> None:
        global dados, doublevar_geral_coeficiente_k_maj, doublevar_geral_coeficiente_gama_f, \
            doublevar_geral_coeficiente_gama_c, doublevar_geral_coeficiente_gama_s, lista_variaveis_bitola_sapata

        dados = self.dados
        doublevar_geral_coeficiente_k_maj = self.doublevar_geral_coeficiente_k_maj
        doublevar_geral_coeficiente_gama_f = self.doublevar_geral_coeficiente_gama_f
        doublevar_geral_coeficiente_gama_c = self.doublevar_geral_coeficiente_gama_c
        doublevar_geral_coeficiente_gama_s = self.doublevar_geral_coeficiente_gama_s
        lista_variaveis_bitola_sapata = self.lista_variaveis_bitola_sapata
        
        novos_dados: dict = {
            "k_maj": self.doublevar_geral_coeficiente_k_maj.get(),
            "gama_f": self.doublevar_geral_coeficiente_gama_f.get(),
            "gama_c": self.doublevar_geral_coeficiente_gama_c.get(),
            "gama_s": self.doublevar_geral_coeficiente_gama_s.get()
        }
        self.dados["info_arquivo"]["coeficientes"].update(novos_dados)

        contador = 0
        traduzir = self.tradutor.traduzir
        for i in range(1, len(self.dados.keys())):
            # print(i)
            if self.lista_variaveis_bitola_sapata[0 + contador].get() == traduzir("tela_lateral.rigido"):
                var_rigidez = True
            else:
                var_rigidez = False

            novos_dados_sapata = {
                "rigidez": var_rigidez,
                "bitola_sapata": self.lista_variaveis_bitola_sapata[1 + contador].get(),
                "aumentar_altura": self.lista_variaveis_bitola_sapata[2 + contador].get(),
                "aumentar_lado_1": self.lista_variaveis_bitola_sapata[3 + contador].get(),
                "aumentar_lado_2": self.lista_variaveis_bitola_sapata[4 + contador].get(),
            }
            self.dados[f"sapata_{i}"].update(novos_dados_sapata)
            contador += 5

        atualizar_infos = Sistema_salvar_carregar
        atualizar_infos.atualizar_dados(self.dados)
        salvar_dados_lateral()



def salvar_dados_lateral():
        global dados, trad, doublevar_geral_coeficiente_k_maj, doublevar_geral_coeficiente_gama_f, \
            doublevar_geral_coeficiente_gama_c, doublevar_geral_coeficiente_gama_s, lista_variaveis_bitola_sapata

        novos_dados: dict = {
            "k_maj": doublevar_geral_coeficiente_k_maj.get(),
            "gama_f": doublevar_geral_coeficiente_gama_f.get(),
            "gama_c": doublevar_geral_coeficiente_gama_c.get(),
            "gama_s": doublevar_geral_coeficiente_gama_s.get()
        }
        dados["info_arquivo"]["coeficientes"].update(novos_dados)

        contador = 0
        traduzir = trad.traduzir
        for i in range(1, len(dados.keys())):
            # print(i)
            if lista_variaveis_bitola_sapata[0 + contador].get() == traduzir("tela_lateral.rigido"):
                var_rigidez = True
            else:
                var_rigidez = False

            novos_dados_sapata = {
                "rigidez": var_rigidez,
                "bitola_sapata": lista_variaveis_bitola_sapata[1 + contador].get(),
                "aumentar_altura": lista_variaveis_bitola_sapata[2 + contador].get(),
                "aumentar_lado_1": lista_variaveis_bitola_sapata[3 + contador].get(),
                "aumentar_lado_2": lista_variaveis_bitola_sapata[4 + contador].get(),
            }
            dados[f"sapata_{i}"].update(novos_dados_sapata)
            contador += 5

        atualizar_infos = Sistema_salvar_carregar
        atualizar_infos.atualizar_dados(dados)