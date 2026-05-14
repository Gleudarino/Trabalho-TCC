# geral
import tkinter, ttkthemes
from tkinter import ttk
import copy
from math import pi, atan, degrees, radians, sin, cos, tan, isclose

import matplotlib.pyplot as plt
from PIL import Image, ImageTk


# arquivos do programa
import Sistema_barra_rolagem
import Equacoes_Bastos

# variáveis globais
decimal: int = 4


def aprox_valor(valor: float) -> float:
    if isinstance(valor, float):
        valor_arredondado = round(valor, decimal)
        tolerancia = float("1e-" + str(decimal))
        if isclose(valor, valor_arredondado, abs_tol=tolerancia):
            return valor_arredondado
    return valor


class Mostrar_resultados:
    def __init__(self, root: ttkthemes.ThemedTk, aba_notebook: tkinter.ttk.Frame, traducao, dados: dict, indice_aba,
                 classe_notebook) -> None:

        # geral
        self.tela_resultados = None
        self.tela_lateral_scroll = None
        self.quadro_acoes = None
        self.botao_voltar = None


        # inicialização
        self.root = root
        self.aba_notebook = aba_notebook
        self.dados_originais = dados
        self.dados = copy.deepcopy(self.dados_originais)     # dados com unidades convertidas
        self.indice_aba = indice_aba
        self.indice_sapata = self.indice_aba + 1
        self.classe_notebook = classe_notebook
        self.equacoes = Equacoes_Bastos.Sapata_Isolada()
        self.tradutor = traducao
        self.tradutor.registrar(self.atualizar_texto)
        self.unidades = {"comprimento": "cm", "carga": "kN", "momento": "kN.cm", "tensão": "kN/cm²",
                    "área": "cm²", "bitola": "mm", "casas decimais": 4}

        self.converter_dados()

        # region variáveis da coleta de dados e barra lateral
        # coeficientes
        self.k_maj = self.dados["info_arquivo"]["coeficientes"]["k_maj"]
        self.gama_f = self.dados["info_arquivo"]["coeficientes"]["gama_f"]
        self.gama_c = self.dados["info_arquivo"]["coeficientes"]["gama_c"]
        self.gama_s = self.dados["info_arquivo"]["coeficientes"]["gama_s"]
        self.rigidez = self.dados[f"sapata_{self.indice_sapata}"]["rigidez"]                        # True ou False
        self.bitola_sapata = self.dados[f"sapata_{self.indice_sapata}"]["bitola_sapata"]            # mm
        self.aumentar_altura = self.dados[f"sapata_{self.indice_sapata}"]["aumentar_altura"]        # cm
        self.aumentar_lado_1 = self.dados[f"sapata_{self.indice_sapata}"]["aumentar_lado_1"]        # cm
        self.aumentar_lado_2 = self.dados[f"sapata_{self.indice_sapata}"]["aumentar_lado_2"]        # cm
        # pilar
        self.a = self.dados[f"sapata_{self.indice_sapata}"]["a"]                                    # cm
        self.b = self.dados[f"sapata_{self.indice_sapata}"]["b"]                                    # cm
        self.pilar_bitola = self.dados[f"sapata_{self.indice_sapata}"]["pilar_bitola"]              # mm
        # cargas
        self.opcao_carga_normal = self.dados[f"sapata_{self.indice_sapata}"]["opcao_radiobutton"]   # 1 (dividida) ou 2 (única)
        self.N_gk = self.dados[f"sapata_{self.indice_sapata}"]["N_gk"]                              # kN
        self.N_qk = self.dados[f"sapata_{self.indice_sapata}"]["N_qk"]                              # kN
        self.N_k = self.dados[f"sapata_{self.indice_sapata}"]["N_k"]                                # kN
        self.M_a = self.dados[f"sapata_{self.indice_sapata}"]["M_a"]                                # kN.cm
        self.M_b = self.dados[f"sapata_{self.indice_sapata}"]["M_b"]                                # kN.cm
        # materiais
        self.concreto = int(self.dados[f"sapata_{self.indice_sapata}"]["concreto"][1:])             # número inteiro
        self.f_ctd = aprox_valor((0.21 / self.gama_c) * (self.concreto ** (2 / 3))/10)
        self.f_cd = aprox_valor(self.concreto / self.gama_c)
        self.aco = int(self.dados[f"sapata_{self.indice_sapata}"]["aco"][3:])                       # número inteiro
        self.f_yd = aprox_valor(self.aco / self.gama_s)
        self.R_dsolo = self.dados[f"sapata_{self.indice_sapata}"]["R_dsolo"]                        # kN/cm²
        # outros
        self.cobrimento = self.dados[f"sapata_{self.indice_sapata}"]["cobrimento"]                  # cm
        self.bf = self.dados[f"sapata_{self.indice_sapata}"]["bf"]                                  # cm
        self.balanco_igual = self.dados[f"sapata_{self.indice_sapata}"]["balanco"]                  # True ou False
        self.R = self.dados[f"sapata_{self.indice_sapata}"]["R"]
        # endregion

        # base da sapata
        self.tela_resultados_base = None
        self.quadro_base_carga_vertical = None
        self.texto_titulo_base_carga_vertical = None
        self.texto_base_carga_vertical_equacao = None
        self.separador_base_1 = None
        self.quadro_base_estimativa_area = None
        self.texto_titulo_base_estimativa_area = None
        self.texto_base_estimativa_area_equacao = None
        self.quadro_base_lado_2_sapata = None
        self.texto_titulo_base_lado_2_sapata = None
        self.texto_base_lado_2_sapata_equacao = None
        self.separador_base_2 = None
        self.quadro_base_lado_1_sapata = None
        self.texto_titulo_base_lado_1_sapata = None
        self.texto_base_lado_1_sapata_equacao = None
        self.separador_base_3 = None
        self.quadro_base_area_sapata = None
        self.texto_titulo_base_area_sapata = None
        self.texto_base_area_sapata_equacao = None
        self.separador_base_4 = None
        self.quadro_base_abas_sapata = None
        self.texto_titulo_base_abas_sapata = None
        self.texto_base_abas_sapata_equacao = None
        self.texto_base_abas_sapata_equacao_2 = None
        self.separador_base_5 = None

        self.N_sk = 0
        self.S_est = 0
        self.S_sap = 0
        self.B = 0
        self.tentativa_area = 0
        self.A = 0
        self.c_a = 0
        self.c_b = 0

        self.converter_dados()
        self.resolver_sapata()
        self.tela_de_resultados()
        self.atualizar_texto()


    def converter_dados(self):
        """Converte dados da sapata de unidades dos dados para unidades usada para cálculo."""

        # lista de unidades                                                     # unidades adotadas
        comprimento = ('m', 'cm', 'mm')                                 # cm
        carga = ('N', 'kN')                                             # kN
        momento = ('N.m', 'kN.m', 'kN.cm')                              # kN.cm
        tensao = ('MPa', 'kN/cm²', 'kgf/cm²')                           # kN/cm2
        bitola = ('cm', 'mm')                                           # mm (permanente)

        unidades = {"comprimento": "cm", "carga": "kN", "momento": "kN.cm", "tensão": "kN/cm²",
                    "área": "cm²", "bitola": "mm", "casas decimais": 4}

        # ajustar unidades
        indice = 1 + self.indice_aba
        conversao = self.dados[f"sapata_{indice}"]

        for posicao in range(len(conversao)):
            chave = list(conversao.keys())
            valor = list(conversao.values())

            chave_nova = chave[posicao - 1]
            valor_novo = valor[posicao - 1]

            # region comprimento
            if valor[posicao] in comprimento and valor[posicao] != unidades["comprimento"]:
                if valor[posicao] == "m" and unidades["comprimento"] == "cm":
                    valor_novo = valor_novo * 100
                elif valor[posicao] == "m" and unidades["comprimento"] == "mm":
                    valor_novo = valor_novo * 1000

                if valor[posicao] == "cm" and unidades["comprimento"] == "m":
                    valor_novo = valor_novo / 100
                elif valor[posicao] == "cm" and unidades["comprimento"] == "mm":
                    valor_novo = valor_novo * 10

                if valor[posicao] == "mm" and unidades["comprimento"] == "m":
                    valor_novo = valor_novo / 1000
                elif valor[posicao] == "mm" and unidades["comprimento"] == "cm":
                    valor_novo = valor_novo / 10

                unidade_nova = unidades["comprimento"]
                unidade_posicao = chave[posicao]
                conversao[chave_nova] = valor_novo
                conversao[unidade_posicao] = unidade_nova
            # endregion

            # region carga
            if valor[posicao] in carga and valor[posicao] != unidades["carga"]:
                if valor[posicao] == "N" and unidades["carga"] == "kN":
                    valor_novo = valor_novo / 1000
                elif valor[posicao] == "kN" and unidades["carga"] == "N":
                    valor_novo = valor_novo * 1000

                unidade_nova = unidades["carga"]
                unidade_posicao = chave[posicao]
                conversao[chave_nova] = valor_novo
                conversao[unidade_posicao] = unidade_nova
            # endregion

            # region momento
            if valor[posicao] in momento and valor[posicao] != unidades["momento"]:
                if valor[posicao] == "N.m" and unidades["momento"] == "kN.m":
                    valor_novo = valor_novo / 1000
                elif valor[posicao] == "N.m" and unidades["momento"] == "kN.cm":
                    valor_novo = valor_novo / 10

                if valor[posicao] == "kN.m" and unidades["momento"] == "N.m":
                    valor_novo = valor_novo * 1000
                elif valor[posicao] == "kN.m" and unidades["momento"] == "kN.cm":
                    valor_novo = valor_novo * 100

                if valor[posicao] == "kN.cm" and unidades["momento"] == "N.m":
                    valor_novo = valor_novo * 10
                elif valor[posicao] == "kN.cm" and unidades["momento"] == "kN.m":
                    valor_novo = valor_novo / 100

                unidade_nova = unidades["momento"]
                unidade_posicao = chave[posicao]
                conversao[chave_nova] = valor_novo
                conversao[unidade_posicao] = unidade_nova
            # endregion

            # region tensão
            if valor[posicao] in tensao and valor[posicao] != unidades["tensão"]:
                if valor[posicao] == "MPa" and unidades["tensão"] == "kN/cm²":
                    valor_novo = valor_novo * 0.1
                if valor[posicao] == "MPa" and unidades["tensão"] == "kgf/cm²":
                    valor_novo = valor_novo * 10.1972

                if valor[posicao] == "kN/cm²" and unidades["tensão"] == "MPa":
                    valor_novo = valor_novo * 10
                if valor[posicao] == "kN/cm²" and unidades["tensão"] == "kgf/cm²":
                    valor_novo = valor_novo * 101.972

                if valor[posicao] == "kgf/cm²" and unidades["tensão"] == "kN/cm²":
                    valor_novo = valor_novo * 0.00980665
                if valor[posicao] == "kgf/cm²" and unidades["tensão"] == "MPa":
                    valor_novo = valor_novo * 0.0980665

                unidade_nova = unidades["tensão"]
                unidade_posicao = chave[posicao]
                conversao[chave_nova] = valor_novo
                conversao[unidade_posicao] = unidade_nova
            # endregion

        pass

    def resolver_sapata(self):
        """Sequencia para calculo da sapata"""
        self.equacao_base()

    def atualizar_texto(self) -> None:
        """Atualiza os textos usados nos widgets de acordo a linguagem selecionada."""
        traduzir = self.tradutor.traduzir                           # .configure(text=traduzir("tela_resultados."))

        self.tela_resultados.configure(text=traduzir("tela_resultados.titulo_tela_resultados"))
        self.botao_voltar.configure(text=traduzir("tela_resultados.botao_voltar"))

        # widgets da base
        self.tela_resultados_base.configure(text=traduzir("tela_resultados.base_sapata"))
        self.texto_titulo_base_carga_vertical.configure(text=traduzir("tela_resultados.carga_vertical"))
        self.texto_titulo_base_estimativa_area.configure(text=traduzir("tela_resultados.estimativa_area"))
        self.texto_titulo_base_lado_1_sapata.configure(text=traduzir("tela_resultados.lado_1_sapata"))
        """
        "base_sapata": "Base da sapata",
        "estimativa_area": "Estimativa da área da sapata",
        "lado_1_sapata": "Lado 1 da sapata",
        "lado_2_sapata": "Lado 2 da sapata",
        "area_sapata": "Área da sapata",
        "balanco_sapata": "Balanços da sapata"
        """


    def tela_de_resultados(self) -> None:
        # region define a tela principal e widgets de ação
        self.tela_resultados = ttk.LabelFrame(self.aba_notebook, padding=5)
        self.tela_resultados.pack(expand=True, fill="both", side="top", anchor="n")
        self.tela_lateral_scroll = Sistema_barra_rolagem.ScrollFrame(self.tela_resultados)
        self.tela_lateral_scroll.pack(fill="both", expand=True)

        self.quadro_acoes = tkinter.ttk.Frame(self.tela_resultados, relief="groove", borderwidth=1, padding=5)
        self.quadro_acoes.pack(expand=False, fill='both', side='bottom', anchor="center", ipady=40)
        self.botao_voltar = tkinter.ttk.Button(self.quadro_acoes,
                                                 command=lambda: self.classe_notebook.criar_dados(self.indice_aba))
        self.botao_voltar.place(anchor="center", relx=.5, rely=.5, relwidth=0.75)
        # endregion

        # region define a tela de resultados - Base
        self.tela_resultados_base = ttk.LabelFrame(self.tela_lateral_scroll.inner, padding=5)
        self.tela_resultados_base.pack(expand=True, fill="both", anchor="n")
        # configurações
        padx, pady = 5, 3


        # Base - carga solicitante de cálculo
        self.quadro_base_carga_vertical = ttk.Frame(self.tela_resultados_base, padding=5)
        self.quadro_base_carga_vertical.pack(expand=True, fill="both", anchor="n")
        self.texto_titulo_base_carga_vertical = ttk.Label(self.quadro_base_carga_vertical)
        self.texto_titulo_base_carga_vertical.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
        if self.opcao_carga_normal == 2:
            latex_base_carga_vertical: list = [
                r"N_{sk} = k_{maj} \cdot N_k",
                rf"N_{{sk}} = {self.k_maj} \cdot {self.N_k}",
                rf"N_{{sk}} = {self.N_sk} \ \mathrm{{{self.unidades["carga"]}}}"
            ]
        else:
            latex_base_carga_vertical: list = [
                r"N_{sk} = k_{maj} \cdot N_{gk} + N_{qk}",
                rf"N_{{sk}} = {self.k_maj} \cdot {self.N_gk} + {self.N_qk}",
                rf"N_{{sk}} = {self.N_sk} \ \mathrm{{{self.unidades["carga"]}}}"
            ]
        imagem_base_carga_vertical = Imagem_Latex.criar_imagem(latex_base_carga_vertical)
        self.texto_base_carga_vertical_equacao = ttk.Label(self.quadro_base_carga_vertical, image=imagem_base_carga_vertical)
        self.texto_base_carga_vertical_equacao.image = imagem_base_carga_vertical
        self.texto_base_carga_vertical_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

        self.separador_base_1 = ttk.Separator(self.tela_resultados_base, orient="horizontal")
        self.separador_base_1.pack(fill="x")

        # Base - estimativa da área
        self.quadro_base_estimativa_area = ttk.Frame(self.tela_resultados_base, padding=5)
        self.quadro_base_estimativa_area.pack(expand=True, fill="both", anchor="n")
        self.texto_titulo_base_estimativa_area = ttk.Label(self.quadro_base_estimativa_area)
        self.texto_titulo_base_estimativa_area.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
        latex_base_estimativa_area: list = [
            r"S_{est} = \gamma_{f} \cdot \dfrac{N_{sk}}{R_{d,solo}}",
            rf"S_{{est}} = {self.gama_f} \cdot \dfrac{{{self.N_sk}}}{{{self.R_dsolo}}}",
            rf"S_{{est}} = {self.S_est} \ \mathrm{{{self.unidades["área"]}}}"
        ]
        imagem_base_estimativa_area = Imagem_Latex.criar_imagem(latex_base_estimativa_area)
        self.texto_base_estimativa_area_equacao = ttk.Label(self.quadro_base_estimativa_area, image=imagem_base_estimativa_area)
        self.texto_base_estimativa_area_equacao.image = imagem_base_estimativa_area
        self.texto_base_estimativa_area_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

        self.separador_base_2 = ttk.Separator(self.tela_resultados_base, orient="horizontal")
        self.separador_base_2.pack(fill="x")

        # Base - lado 2
        self.quadro_base_lado_2_sapata = ttk.Frame(self.tela_resultados_base, padding=5)
        self.quadro_base_lado_2_sapata.pack(expand=True, fill="both", anchor="n")
        self.texto_titulo_base_lado_2_sapata = ttk.Label(self.quadro_base_lado_2_sapata)
        self.texto_titulo_base_lado_2_sapata.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
        if self.balanco_igual:
            latex_base_lado_2: list = [
                r"B = \dfrac{(b - a)}{2} + \sqrt{\dfrac{(b - a)^2}{4} + S_{est}}",
                rf"B = \dfrac{{({self.b} - {self.a})}}{{2}} + \sqrt{{\dfrac{{({self.b} - {self.a})^2}}{{4}}  + {self.S_est}}}",
                rf"B = {self.B} \ \mathrm{{{self.unidades["comprimento"]}}}"
            ]
        else:
            latex_base_lado_2: list = [
                r"B = \sqrt{\dfrac{S_{est}}{R}}",
                rf"B = \sqrt{{\dfrac{{{self.S_est}}}{{{self.R}}}}}",
                rf"B = {self.B} \ \mathrm{{{self.unidades["comprimento"]}}}"
            ]
        imagem_base_lado_2 = Imagem_Latex.criar_imagem(latex_base_lado_2)
        self.texto_base_lado_2_sapata_equacao = ttk.Label(self.quadro_base_lado_2_sapata, image=imagem_base_lado_2)
        self.texto_base_lado_2_sapata_equacao.image = imagem_base_lado_2
        self.texto_base_lado_2_sapata_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

        self.separador_base_2 = ttk.Separator(self.tela_resultados_base, orient="horizontal")
        self.separador_base_2.pack(fill="x")

        # Base - lado 1
        self.quadro_base_lado_1_sapata = ttk.Frame(self.tela_resultados_base, padding=5)
        self.quadro_base_lado_1_sapata.pack(expand=True, fill="both", anchor="n")
        self.texto_titulo_base_lado_1_sapata = ttk.Label(self.quadro_base_lado_1_sapata)
        self.texto_titulo_base_lado_1_sapata.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
        if self.balanco_igual:
            latex_base_lado_1: list = [
                r"A = B - b + a",
                rf"A = {self.B} - {self.b} + {self.a}",
                rf"A = {self.A} \ \mathrm{{{self.unidades["comprimento"]}}}"
            ]
        else:
            latex_base_lado_1: list = [
                r"A = B \cdot R",
                rf"A = {self.B} \cdot {self.R}",
                rf"A = {self.A} \ \mathrm{{{self.unidades["comprimento"]}}}"
            ]
        imagem_base_lado_1 = Imagem_Latex.criar_imagem(latex_base_lado_1)
        self.texto_base_lado_1_sapata_equacao = ttk.Label(self.quadro_base_lado_1_sapata, image=imagem_base_lado_1)
        self.texto_base_lado_1_sapata_equacao.image = imagem_base_lado_1
        self.texto_base_lado_1_sapata_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

        self.separador_base_3 = ttk.Separator(self.tela_resultados_base, orient="horizontal")
        self.separador_base_3.pack(fill="x")

        # Base - área
        self.quadro_base_area_sapata = ttk.Frame(self.tela_resultados_base, padding=5)
        self.quadro_base_area_sapata.pack(expand=True, fill="both", anchor="n")
        self.texto_titulo_base_area_sapata = ttk.Label(self.quadro_base_area_sapata)
        self.texto_titulo_base_area_sapata.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
        latex_base_area: list = [
            r"S_{sap} = A \cdot B",
            rf"S_{{sap}} = {self.A} \cdot {self.B}",
            rf"S_{{sap}} = {self.S_sap} \ \mathrm{{{self.unidades["área"]}}}"
        ]
        imagem_base_area = Imagem_Latex.criar_imagem(latex_base_area)
        self.texto_base_area_sapata_equacao = ttk.Label(self.quadro_base_area_sapata, image=imagem_base_area)
        self.texto_base_area_sapata_equacao.image = imagem_base_area
        self.texto_base_area_sapata_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

        self.separador_base_4 = ttk.Separator(self.tela_resultados_base, orient="horizontal")
        self.separador_base_4.pack(fill="x")

        # Base - abas
        self.quadro_base_abas_sapata = ttk.Frame(self.tela_resultados_base, padding=5)
        self.quadro_base_abas_sapata.pack(expand=True, fill="both", anchor="n")
        self.quadro_base_abas_sapata.columnconfigure(0, weight=1)
        self.quadro_base_abas_sapata.columnconfigure(1, weight=1)
        self.texto_titulo_base_abas_sapata = ttk.Label(self.quadro_base_abas_sapata)
        self.texto_titulo_base_abas_sapata.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
        latex_base_abas: list = [
            r"c_a = \dfrac{(A - a)}{2}",
            rf"c_a = \dfrac{{({self.A} - {self.a})}}{{2}}",
            rf"c_a = {self.c_a} \ \mathrm{{{self.unidades["comprimento"]}}}",
        ]
        latex_base_abas_2: list = [
            r"c_b = \dfrac{(B - b)}{2}",
            rf"c_b = \dfrac{{({self.B} - {self.b})}}{{2}}",
            rf"c_b = {self.c_b} \ \mathrm{{{self.unidades["comprimento"]}}}"
        ]
        imagem_base_abas = Imagem_Latex.criar_imagem(latex_base_abas)
        self.texto_base_abas_sapata_equacao = ttk.Label(self.quadro_base_abas_sapata, image=imagem_base_abas)
        self.texto_base_abas_sapata_equacao.image = imagem_base_abas
        self.texto_base_abas_sapata_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

        imagem_base_abas_2 = Imagem_Latex.criar_imagem(latex_base_abas_2)
        self.texto_base_abas_sapata_equacao_2 = ttk.Label(self.quadro_base_abas_sapata, image=imagem_base_abas_2)
        self.texto_base_abas_sapata_equacao_2.image = imagem_base_abas_2
        self.texto_base_abas_sapata_equacao_2.grid(column=1, row=1, sticky="w", padx=padx, pady=pady)

        self.separador_base_5 = ttk.Separator(self.tela_resultados_base, orient="horizontal")
        self.separador_base_5.pack(fill="x")



        # endregion


        """
        def base(self):
            # tela da base
            if self.tela_base:
                self.tela_base.destroy()
            self.tela_base = ttk.Labelframe(self.tela_calculo, text="Base da sapata", padding=5)
            self.tela_base.pack(expand=True, fill="both")

            # estimativa da área
            self.S_est = arredondar(self.k_maj * self.N_k / self.P_adm)

            tela_area_est = ttk.Frame(self.tela_base)
            tela_area_est.pack(expand=True, fill="both")
            texto_area_est_1 = ttk.Label(tela_area_est, text="Estimativa da área da sapata:", font=fonte_padrao_negrito)
            texto_area_est_1.grid(column=0, row=0, sticky="w")
            texto_area_est_2 = ttk.Label(tela_area_est, text="S_est = k_maj * N_k / P_adm")
            texto_area_est_2.grid(column=0, row=1, sticky="w")
            texto_area_est_3 = ttk.Label(tela_area_est, text=f"S_est = {self.k_maj} * {self.N_k} / {self.P_adm}")
            texto_area_est_3.grid(column=0, row=2, sticky="w")
            texto_area_est_4 = ttk.Label(tela_area_est, text=f"S_est = {self.S_est} {unidades["área"]}")
            texto_area_est_4.grid(column=0, row=3, sticky="w")

            separador_1 = ttk.Separator(self.tela_base, orient="horizontal")
            separador_1.pack(fill="x")

            while True:
                # lado menor
                if self.balancos_iguais is True:
                    self.B = arredondar(
                        0.5 * (self.b_p - self.a_p) + (0.25 * (self.b_p - self.a_p) ** 2 + self.S_est) ** 0.5)
                    self.B = (self.B // 5 + self.tentativa_area) * 5
                    if self.B < 60:
                        self.B = 60
                    self.A = self.B - self.b_p + self.a_p
                else:
                    self.B = arredondar((self.S_est / self.R) ** 0.5)
                    self.B = (self.B // 5 + self.tentativa_area) * 5
                    if self.B < 60:
                        self.B = 60
                    self.A = self.B * self.R

                # área
                self.S_sap = self.A * self.B

                if self.S_sap >= self.S_est:
                    self.B += self.aumentar_base
                    if self.B % 5 != 0:
                        self.B = (self.B // 5 + 1) * 5
                    # lado maior
                    if self.balancos_iguais is True:
                        self.A = self.B - self.b_p + self.a_p
                    else:
                        self.A = self.B * self.R
                    if self.A % 5 > 0:
                        self.A = arredondar((self.A // 5) * 5 + 5)
                    # área
                    self.S_sap = arredondar(self.A * self.B)
                    break
                else:
                    self.tentativa_area += 1

            tela_lado_menor = ttk.Frame(self.tela_base)
            tela_lado_menor.pack(expand=True, fill="both")
            texto_B_1 = ttk.Label(tela_lado_menor, text="Menor lado da sapata:", font=fonte_padrao_negrito)
            texto_B_1.grid(column=0, row=0, sticky="w")
            if self.balancos_iguais is True:
                texto_B_2 = ttk.Label(tela_lado_menor,
                                      text="B = (b_p - a_p) / 2 + (0.25 * (b_p - a_p)^ 2 + S_est)^ (1 / 2)")
                texto_B_2.grid(column=0, row=1, sticky="w")
                texto_B_3 = ttk.Label(tela_lado_menor,
                                      text=f"B = ({self.b_p} - {self.a_p}) / 2 + (0.25 * ({self.b_p} - {self.a_p})^ 2 + {self.S_est})^ (1 / 2)")
                texto_B_3.grid(column=0, row=2, sticky="w")
                texto_B_4 = ttk.Label(tela_lado_menor, text=f"B = {self.B} {unidades["comprimento"]}")
                texto_B_4.grid(column=0, row=3, sticky="w")
            else:
                texto_B_2 = ttk.Label(tela_lado_menor, text="B = (S_est / R)^ (1 / 2)")
                texto_B_2.grid(column=0, row=1, sticky="w")
                texto_B_3 = ttk.Label(tela_lado_menor, text=f"B = ({self.S_est} / {self.R})^ (1 / 2)")
                texto_B_3.grid(column=0, row=2, sticky="w")
                texto_B_4 = ttk.Label(tela_lado_menor, text=f"B = {self.B} {unidades["comprimento"]}")
                texto_B_4.grid(column=0, row=3, sticky="w")
            # texto_B_4 = ttk.Label(tela_lado_menor, text=f"B = {self.B} {unidades["comprimento"]}")
            # texto_B_4.grid(column=0, row=4, sticky="w")

            separador_2 = ttk.Separator(self.tela_base, orient="horizontal")
            separador_2.pack(fill="x")

            tela_lado_maior = ttk.Frame(self.tela_base)
            tela_lado_maior.pack(expand=True, fill="both")
            texto_A_1 = ttk.Label(tela_lado_maior, text="Maior lado da sapata:", font=fonte_padrao_negrito)
            texto_A_1.grid(column=0, row=0, sticky="w")
            if self.balancos_iguais is True:
                texto_A_2 = ttk.Label(tela_lado_maior, text="A = B - b_p + a_p")
                texto_A_2.grid(column=0, row=1, sticky="w")
                texto_A_3 = ttk.Label(tela_lado_maior, text=f"A = {self.B} - {self.b_p} + {self.a_p}")
                texto_A_3.grid(column=0, row=2, sticky="w")
                texto_A_4 = ttk.Label(tela_lado_maior, text=f"A = {self.A} {unidades["comprimento"]}")
                texto_A_4.grid(column=0, row=3, sticky="w")
            else:
                texto_A_2 = ttk.Label(tela_lado_maior, text="A = B * R")
                texto_A_2.grid(column=0, row=1, sticky="w")
                texto_A_3 = ttk.Label(tela_lado_maior, text=f"A = {self.B} * {self.R}")
                texto_A_3.grid(column=0, row=2, sticky="w")
                texto_A_4 = ttk.Label(tela_lado_maior, text=f"A = {self.A} {unidades["comprimento"]}")
                texto_A_4.grid(column=0, row=3, sticky="w")

            separador_3 = ttk.Separator(self.tela_base, orient="horizontal")
            separador_3.pack(fill="x")

            tela_area = ttk.Frame(self.tela_base)
            tela_area.pack(expand=True, fill="both")
            texto_area_1 = ttk.Label(tela_area, text="Área da sapata:", font=fonte_padrao_negrito)
            texto_area_1.grid(column=0, row=0, sticky="w")
            texto_area_2 = ttk.Label(tela_area, text="S_sap = A * B > S_est")
            texto_area_2.grid(column=0, row=1, sticky="w")
            texto_area_3 = ttk.Label(tela_area, text=f"S_sap = {self.A} * {self.B} > {self.S_est}")
            texto_area_3.grid(column=0, row=2, sticky="w")
            texto_area_4 = ttk.Label(tela_area,
                                     text=f"S_sap = {self.S_sap} {unidades["área"]} > {self.S_est} {unidades["área"]}")
            texto_area_4.grid(column=0, row=3, sticky="w")

            separador_4 = ttk.Separator(self.tela_base, orient="horizontal")
            separador_4.pack(fill="x")

            # balanços
            self.c_a = (self.A - self.a_p) / 2
            self.c_b = (self.B - self.b_p) / 2

            tela_balanco = ttk.Frame(self.tela_base)
            tela_balanco.pack(expand=True, fill="both")
            texto_balanco_1 = ttk.Label(tela_balanco, text="Balanços da sapata:", font=fonte_padrao_negrito)
            texto_balanco_1.grid(column=0, row=0, sticky="w")
            if self.balancos_iguais == True:
                texto_balanco_2 = ttk.Label(tela_balanco, text="c_a = c_b = (A - a_p) / 2")
                texto_balanco_2.grid(column=0, row=1, sticky="w")
                texto_balanco_3 = ttk.Label(tela_balanco, text=f"c_a = c_b = ({self.A} - {self.a_p}) / 2")
                texto_balanco_3.grid(column=0, row=2, sticky="w")
                texto_balanco_4 = ttk.Label(tela_balanco, text=f"c_a = c_b = {self.c_a} {unidades["comprimento"]}")
                texto_balanco_4.grid(column=0, row=3, sticky="w")

            if self.balancos_iguais == False:
                texto_balanco_2 = ttk.Label(tela_balanco, text="c_a = (A - a_p) / 2")
                texto_balanco_2.grid(column=0, row=1, sticky="w")
                texto_balanco_3 = ttk.Label(tela_balanco, text=f"c_a = ({self.A} - {self.a_p}) / 2")
                texto_balanco_3.grid(column=0, row=2, sticky="w")
                texto_balanco_4 = ttk.Label(tela_balanco, text=f"c_a = {self.c_a} {unidades["comprimento"]}")
                texto_balanco_4.grid(column=0, row=3, sticky="w")

                texto_balanco_5 = ttk.Label(tela_balanco, text="c_b = (B - b_p) / 2")
                texto_balanco_5.grid(column=1, row=1, sticky="w")
                texto_balanco_6 = ttk.Label(tela_balanco, text=f"c_b = ({self.B} - {self.b_p}) / 2")
                texto_balanco_6.grid(column=1, row=2, sticky="w")
                texto_balanco_7 = ttk.Label(tela_balanco, text=f"c_b = {self.c_b} {unidades["comprimento"]}")
                texto_balanco_7.grid(column=1, row=3, sticky="w")

"""


    def equacao_base(self):
        # carga solicitante característica
        if self.opcao_carga_normal == 2:
            self.N_sk = aprox_valor(self.k_maj * self.N_k)
        else:
            self.N_sk = aprox_valor(self.k_maj * self.N_gk + self.N_qk)

        # estimativa da área
        self.S_est = aprox_valor(self.gama_f * self.N_sk / self.R_dsolo)

        while True:
            if self.balanco_igual:
                # lado 2
                self.B = aprox_valor(0.5 * (self.b - self.a) + (0.25 * (self.b - self.a) ** 2 + self.S_est) ** 0.5)
                self.B = (self.B // 5 + self.tentativa_area) * 5
                if self.B < 60:
                    self.B = 60
                # lado 1
                self.A = self.B - self.b + self.a
            else:
                # lado 2
                self.B = aprox_valor((self.S_est / self.R) ** 0.5)
                self.B = (self.B // 5 + self.tentativa_area) * 5
                if self.B < 60:
                    self.B = 60
                # lado 1
                self.A = self.B * self.R
            # área
            self.S_sap = self.A * self.B

            # verificação
            if self.S_sap >= self.S_est:
                # lado 1
                self.A += self.aumentar_lado_1
                if self.A % 5 != 0:
                    self.A = (self.A // 5 + 1) * 5
                # lado 2
                self.B += self.aumentar_lado_2
                if self.B % 5 != 0:
                    self.B = (self.B // 5 + 1) * 5
                # área
                self.S_sap = aprox_valor(self.A * self.B)
                break
            else:
                self.tentativa_area += 1

        # abas
        self.c_a = (self.A - self.a) / 2
        self.c_b = (self.B - self.b) / 2


# classe de montar equação latex
"""
class Equacao_latex:
    from sympy import symbols, latex, Rational
    from sympy.core.expr import UnevaluatedExpr

    def __init__(self, nome, formula, valores):
        self.nome = nome
        self.formula = formula
        self.valores = valores

    def resultado(self):
        return self.formula.subs(self.valores).evalf()

    def gerar_latex(self):

        original = latex(self.formula)

        substituido = self.formula.xreplace({
            k: UnevaluatedExpr(v)
            for k, v in self.valores.items()
        })
        print(substituido)
        substituido_latex = latex(substituido)

        resultado_latex = latex(self.resultado())

        return (
            rf"{self.nome} = "
            rf"{original} = "
            rf"{substituido_latex} = "
            rf"{resultado_latex}"
        )
"""

# classe que cria imagens de equações
class Imagem_Latex:
    @staticmethod
    def criar_imagem(latex, tamanho=3):
        # Exemplo de uma linha
        #     latex = r"\sigma = \frac{150}{3} = 50"

        # Exemplo de múltiplas linhas
        #     latex_imagem = [
        #         r"\sigma = \frac{P}{A}",
        #         r"\ \ = \frac{150}{3}",
        #         r"\ \ = 50\ \mathrm{kPa}"
        #     ]

        largura = max(4.0, len(latex) * 0.12)
        altura = len(latex) * 0.15
        fig, ax = plt.subplots(figsize=(largura, altura))

        y = 1.0
        espacamento = 1 / (len(latex))
        for linha in latex:
            ax.text(
                0.0,
                y,
                f"${linha}$",
                fontsize=tamanho,
                ha='left',
                va='top'
            )
            y -= espacamento
        ax.axis('off')

        caminho = "temp.png"
        fig.savefig(
            caminho,
            transparent=True,
            bbox_inches='tight',
            pad_inches=0.0,
            dpi=300
        )
        plt.close(fig)

        return ImageTk.PhotoImage(Image.open(caminho))

# exemplo de implementação das imagens de equação
'''
            # latex_imagem = []
            # 
            # img = Imagem_Latex.criar_imagem(latex_imagem)
            # label = ttk.Label(self.tela_resultados_base, image=img)
            # label.image = img
            # label.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)
'''
#