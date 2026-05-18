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

        self.equacoes = Equacoes_Bastos.Sapata_Isolada()

        # inicialização
        self.root = root
        self.aba_notebook = aba_notebook
        self.tradutor = traducao
        self.tradutor.registrar(self.atualizar_texto)
        self.dados_originais = dados
        self.dados = copy.deepcopy(self.dados_originais)     # dados com unidades convertidas
        self.unidades = {"comprimento": "cm", "carga": "kN", "momento": "kN.cm", "tensão": "kN/cm²",
                    "área": "cm²", "bitola": "mm", "casas decimais": 4}
        self.indice_aba = indice_aba
        self.indice_sapata = self.indice_aba + 1
        self.classe_notebook = classe_notebook
        self.converter_dados()


        # geral
        self.tela_resultados = None
        self.tela_lateral_scroll = None
        self.quadro_acoes = None
        self.botao_voltar = None

        # region variáveis da coleta de dados e barra lateral
        # coeficientes
        self.k_maj = self.dados["info_arquivo"]["coeficientes"]["k_maj"]
        self.gama_f = self.dados["info_arquivo"]["coeficientes"]["gama_f"]
        self.gama_c = self.dados["info_arquivo"]["coeficientes"]["gama_c"]
        self.gama_s = self.dados["info_arquivo"]["coeficientes"]["gama_s"]
        self.rigidez = self.dados[f"sapata_{self.indice_sapata}"]["rigidez"]                        # True ou False
        self.bitola_sapata = float(self.dados[f"sapata_{self.indice_sapata}"]["bitola_sapata"])     # mm
        self.aumentar_altura = self.dados[f"sapata_{self.indice_sapata}"]["aumentar_altura"]        # cm
        self.aumentar_lado_1 = self.dados[f"sapata_{self.indice_sapata}"]["aumentar_lado_1"]        # cm (lado A)
        self.aumentar_lado_2 = self.dados[f"sapata_{self.indice_sapata}"]["aumentar_lado_2"]        # cm (lado B)
        # pilar
        if self.dados[f"sapata_{self.indice_sapata}"]["b"] < self.dados[f"sapata_{self.indice_sapata}"]["a"]:
            self.a_p = self.dados[f"sapata_{self.indice_sapata}"]["a"]                                # cm (lado maior)
            self.b_p = self.dados[f"sapata_{self.indice_sapata}"]["b"]                                # cm (lado menor)
            # momentos
            self.M_a = self.dados[f"sapata_{self.indice_sapata}"]["M_a"]                            # kN.cm
            self.M_b = self.dados[f"sapata_{self.indice_sapata}"]["M_b"]                            # kN.cm
        else:
            self.a_p = self.dados[f"sapata_{self.indice_sapata}"]["b"]                                # cm (lado maior)
            self.b_p = self.dados[f"sapata_{self.indice_sapata}"]["a"]                                # cm (lado menor)
            # momentos
            self.M_a = self.dados[f"sapata_{self.indice_sapata}"]["M_b"]                            # kN.cm
            self.M_b = self.dados[f"sapata_{self.indice_sapata}"]["M_a"]                            # kN.cm

        self.pilar_bitola = float(self.dados[f"sapata_{self.indice_sapata}"]["pilar_bitola"])       # mm
        # cargas
        self.opcao_carga_normal = self.dados[f"sapata_{self.indice_sapata}"]["opcao_radiobutton"]   # 1 (dividida) ou 2 (única)
        self.N_gk = self.dados[f"sapata_{self.indice_sapata}"]["N_gk"]                              # kN
        self.N_qk = self.dados[f"sapata_{self.indice_sapata}"]["N_qk"]                              # kN
        self.N_k = self.dados[f"sapata_{self.indice_sapata}"]["N_k"]                                # kN
        # materiais
        self.concreto = int(self.dados[f"sapata_{self.indice_sapata}"]["concreto"][1:])             # número inteiro
        self.f_ctd = aprox_valor((0.21 / self.gama_c) * (self.concreto ** (2 / 3))/10)
        self.f_cd = aprox_valor(self.concreto / self.gama_c)
        self.aco = int(self.dados[f"sapata_{self.indice_sapata}"]["aco"][3:])                       # número inteiro
        self.f_yd = aprox_valor(self.aco / self.gama_s)
        self.R_dsolo = self.dados[f"sapata_{self.indice_sapata}"]["R_dsolo"]                        # kN/cm²
        self.P_adm = self.R_dsolo / self.gama_f
        # outros
        self.cobrimento = self.dados[f"sapata_{self.indice_sapata}"]["cobrimento"]                  # cm
        self.bf = self.dados[f"sapata_{self.indice_sapata}"]["bf"]                                  # cm
        self.balanco_igual = self.dados[f"sapata_{self.indice_sapata}"]["balanco"]                  # True ou False
        self.R = self.dados[f"sapata_{self.indice_sapata}"]["R"]
        # endregion

        # region base da sapata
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

        self.tela_base = None
        self.N_sk = 0
        self.S_est = 0
        self.S_sap = 0
        self.B = 0
        self.tentativa_area = 0
        self.A = 0
        self.c_a = 0
        self.c_b = 0
        # endregion

        #altura
        self.tela_altura = None
        self.H = None
        self.H1 = None
        self.H2 = None
        self.h = None
        self.d = None
        self.tentativa_altura = 0
        self.h_0 = None
        self.alfa_inca = None
        self.alfa_incb = None

        #momentos_internos
        self.tela_momento_interno = None
        self.p_d = None
        self.x_A = None
        self.x_B = None
        self.M_1Ad = None
        self.M_1Bd = None

        #momentos internos 1 excentricidade
        self.tela_momento_uma_excentricidade = None
        self.M_d = None
        self.e_d = None
        self.N_d = None
        self.V_Ad = None
        self.V_Bd = None

        #momentos internos 2 excentricidade
        self.tela_momentos_internos_2_excentricidade = None
        self.p_dA = None
        self.p_dB = None

        #tensoes na base
        self.tela_tensoes_base = None
        self.e_a = None
        self.e_b = None
        self.n_a = None
        self.n_b = None
        self.sigma1 = None
        self.sigma2 = None
        self.sigma3 = None
        self.sigma4 = None
        self.sigma1_lim = None
        self.lambda1 = None
        self.lambda4 = None
        self.lambda5 = None
        self.angulo = None
        self.zona = None
        self.alpha_tensao = None

        #armadura
        self.A_sA = None
        self.A_sB = None
        self.barras_A = None
        self.barras_B = None
        self.Tx_A = None
        self.Tx_B = None
        self.rho_A = None
        self.rho_B = None
        self.s_A = None
        self.s_B = None
        self.l_b_sap = None
        self.gancho_vert = None
        self.gancho_incl = None

        #diagonal comprimida
        self.u_0 = None
        self.F_Sd = None
        self.tau_Sd = None
        self.tau_Rd2 = None
        #sup. crit. C'
        self.u = None
        self.tau_Sd1 = None
        self.tau_Rd1 = None
        self.tau_Sd1A = None
        self.tau_Sd1B = None

        # tombamento
        self.M_tomb1 = None
        self.M_tomb2 = None
        self.M_estab1 = None
        self.M_estab2 = None

        #ancoragem
        self.l_b = None
        self.l_bnec = None

        # sequencia de acionamento
        self.converter_dados()
        self.tela_de_resultados()
        self.atualizar_texto()


    def converter_dados(self) -> None:
        """Converte dados da sapata de unidades dos dados para unidades usada para cálculo."""

        # lista de unidades                                                     # unidades adotadas
        comprimento = ('m', 'cm', 'mm')                                 # cm
        carga = ('N', 'kN')                                             # kN
        momento = ('N.m', 'kN.m', 'kN.cm')                              # kN.cm
        tensao = ('MPa', 'kN/cm²', 'kgf/cm²')                           # kN/cm2
        # bitola = 'mm'                                                 # mm (permanente)


        # ajustar unidades
        indice = 1 + self.indice_aba
        conversao = self.dados[f"sapata_{indice}"]

        for posicao in range(len(conversao)):
            chave = list(conversao.keys())
            valor = list(conversao.values())

            chave_nova = chave[posicao - 1]
            valor_novo = valor[posicao - 1]

            # region comprimento
            if valor[posicao] in comprimento and valor[posicao] != self.unidades["comprimento"]:
                if valor[posicao] == "m" and self.unidades["comprimento"] == "cm":
                    valor_novo = valor_novo * 100
                elif valor[posicao] == "m" and self.unidades["comprimento"] == "mm":
                    valor_novo = valor_novo * 1000

                if valor[posicao] == "cm" and self.unidades["comprimento"] == "m":
                    valor_novo = valor_novo / 100
                elif valor[posicao] == "cm" and self.unidades["comprimento"] == "mm":
                    valor_novo = valor_novo * 10

                if valor[posicao] == "mm" and self.unidades["comprimento"] == "m":
                    valor_novo = valor_novo / 1000
                elif valor[posicao] == "mm" and self.unidades["comprimento"] == "cm":
                    valor_novo = valor_novo / 10

                unidade_nova = self.unidades["comprimento"]
                unidade_posicao = chave[posicao]
                conversao[chave_nova] = valor_novo
                conversao[unidade_posicao] = unidade_nova
            # endregion

            # region carga
            if valor[posicao] in carga and valor[posicao] != self.unidades["carga"]:
                if valor[posicao] == "N" and self.unidades["carga"] == "kN":
                    valor_novo = valor_novo / 1000
                elif valor[posicao] == "kN" and self.unidades["carga"] == "N":
                    valor_novo = valor_novo * 1000

                unidade_nova = self.unidades["carga"]
                unidade_posicao = chave[posicao]
                conversao[chave_nova] = valor_novo
                conversao[unidade_posicao] = unidade_nova
            # endregion

            # region momento
            if valor[posicao] in momento and valor[posicao] != self.unidades["momento"]:
                if valor[posicao] == "N.m" and self.unidades["momento"] == "kN.m":
                    valor_novo = valor_novo / 1000
                elif valor[posicao] == "N.m" and self.unidades["momento"] == "kN.cm":
                    valor_novo = valor_novo / 10

                if valor[posicao] == "kN.m" and self.unidades["momento"] == "N.m":
                    valor_novo = valor_novo * 1000
                elif valor[posicao] == "kN.m" and self.unidades["momento"] == "kN.cm":
                    valor_novo = valor_novo * 100

                if valor[posicao] == "kN.cm" and self.unidades["momento"] == "N.m":
                    valor_novo = valor_novo * 10
                elif valor[posicao] == "kN.cm" and self.unidades["momento"] == "kN.m":
                    valor_novo = valor_novo / 100

                unidade_nova = self.unidades["momento"]
                unidade_posicao = chave[posicao]
                conversao[chave_nova] = valor_novo
                conversao[unidade_posicao] = unidade_nova
            # endregion

            # region tensão
            if valor[posicao] in tensao and valor[posicao] != self.unidades["tensão"]:
                if valor[posicao] == "MPa" and self.unidades["tensão"] == "kN/cm²":
                    valor_novo = valor_novo * 0.1
                if valor[posicao] == "MPa" and self.unidades["tensão"] == "kgf/cm²":
                    valor_novo = valor_novo * 10.1972

                if valor[posicao] == "kN/cm²" and self.unidades["tensão"] == "MPa":
                    valor_novo = valor_novo * 10
                if valor[posicao] == "kN/cm²" and self.unidades["tensão"] == "kgf/cm²":
                    valor_novo = valor_novo * 101.972

                if valor[posicao] == "kgf/cm²" and self.unidades["tensão"] == "kN/cm²":
                    valor_novo = valor_novo * 0.00980665
                if valor[posicao] == "kgf/cm²" and self.unidades["tensão"] == "MPa":
                    valor_novo = valor_novo * 0.0980665

                unidade_nova = self.unidades["tensão"]
                unidade_posicao = chave[posicao]
                conversao[chave_nova] = valor_novo
                conversao[unidade_posicao] = unidade_nova
            # endregion

    def resolver_sapata(self) -> None:
        """Sequencia para calculo da sapata"""

        if self.rigidez:                # sapata rígida
            # para sapata centrada
            if self.M_a == 0 and self.M_b == 0:
                self.base()
                self.altura()
                self.momentos_internos()
                self.armadura()
                self.diagonal_comprimida()
                self.tombamento()
                self.escorregamento()
            # para sapata com dois momentos
            elif self.M_a != 0 and self.M_b != 0:
                self.base()
                self.tensoes_na_base()
                self.altura()
                self.momentos_internos_2_excentricidade()
                self.armadura()
                self.diagonal_comprimida()
                self.tombamento()
                self.escorregamento()
            # para sapata com um momento
            elif self.M_a != 0 or self.M_b != 0:
                self.base()
                self.altura()
                self.momentos_internos_1_excentricidade()
                self.armadura()
                self.diagonal_comprimida()
                self.tombamento()
                self.escorregamento()
            # fendilhamento em plano horizontal
            if self.bitola_sapata >= 25:
                self.fendilhamento()
            self.detalhamento()

        elif not self.rigidez:          # sapata flexível
            # para sapata centrada
            if self.M_a == 0 and self.M_b == 0:
                self.base()
                self.altura()
                self.momentos_internos()
                self.armadura()
                self.forca_cortante()
                self.diagonal_comprimida()
                self.tombamento()
                self.escorregamento()
            # para sapata com dois momentos
            elif self.M_a != 0 and self.M_b != 0:
                self.base()
                self.tensoes_na_base()
                self.altura()
                self.momentos_internos_2_excentricidade()
                self.armadura()
                self.forca_cortante()
                self.diagonal_comprimida()
                self.tombamento()
                self.escorregamento()
            # para sapata com um momento
            elif self.M_a != 0 or self.M_b != 0:
                self.base()
                self.altura()
                self.momentos_internos_1_excentricidade()
                self.armadura()
                self.forca_cortante()
                self.diagonal_comprimida()
                self.tombamento()
                self.escorregamento()
            # fendilhamento em plano horizontal
            if self.bitola_sapata >= 25:
                self.fendilhamento()
            self.detalhamento()

    def atualizar_texto(self) -> None:
        """Atualiza os textos usados nos widgets de acordo a linguagem selecionada."""
        traduzir = self.tradutor.traduzir                           # .configure(text=traduzir("tela_resultados."))

        # widgets gerais
        self.tela_resultados.configure(text=traduzir("tela_resultados.titulo_tela_resultados"))
        self.botao_voltar.configure(text=traduzir("tela_resultados.botao_voltar"))
        return
        # region widgets da base da sapata
        self.tela_resultados_base.configure(text=traduzir("tela_resultados.base_sapata"))

        self.texto_titulo_base_carga_vertical.configure(text=traduzir("tela_resultados.carga_vertical"))
        self.texto_titulo_base_estimativa_area.configure(text=traduzir("tela_resultados.estimativa_area"))
        self.texto_titulo_base_lado_2_sapata.configure(text=traduzir("tela_resultados.lado_2_sapata"))
        self.texto_titulo_base_lado_1_sapata.configure(text=traduzir("tela_resultados.lado_1_sapata"))
        self.texto_titulo_base_area_sapata.configure(text=traduzir("tela_resultados.area_sapata"))
        self.texto_titulo_base_abas_sapata.configure(text=traduzir("tela_resultados.balanco_sapata"))
        # endregion

        # region widgets da altura da sapata

        # endregion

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

        self.resolver_sapata()



    def base(self):
        #tela da base
        # define a tela de resultados - Base
        if self.tela_base:
            self.tela_base.destroy()
        self.tela_base = ttk.Labelframe(self.tela_lateral_scroll.inner, text="Base da sapata", padding=5)
        self.tela_base.pack(expand=True, fill="both")

        # Base - carga solicitante de cálculo
        self.quadro_base_carga_vertical = ttk.Frame(self.tela_resultados_base, padding=5)
        self.quadro_base_carga_vertical.pack(expand=True, fill="both", anchor="n")
        padx = 5
        pady = 3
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

        #estimativa da área
        self.S_est = aprox_valor(self.k_maj * self.N_k / self.P_adm)

        tela_area_est = ttk.Frame(self.tela_base)
        tela_area_est.pack(expand=True, fill="both")
        texto_area_est_1 = ttk.Label(tela_area_est, text="Estimativa da área da sapata:")
        texto_area_est_1.grid(column=0, row=0, sticky="w")
        texto_area_est_2 = ttk.Label(tela_area_est, text="S_est = k_maj * N_k / P_adm")
        texto_area_est_2.grid(column=0, row=1, sticky="w")
        texto_area_est_3 = ttk.Label(tela_area_est, text=f"S_est = {self.k_maj} * {self.N_k} / {self.P_adm}")
        texto_area_est_3.grid(column=0, row=2, sticky="w")
        texto_area_est_4 = ttk.Label(tela_area_est, text=f"S_est = {self.S_est} {self.unidades["área"]}")
        texto_area_est_4.grid(column=0, row=3, sticky="w")

        separador_1 = ttk.Separator(self.tela_base, orient="horizontal")
        separador_1.pack(fill="x")

        while True:
            #lado menor
            if self.balanco_igual:
                self.B = aprox_valor(0.5 * (self.b_p - self.a_p) + (0.25 * (self.b_p - self.a_p) ** 2 + self.S_est) ** 0.5)
                self.B = (self.B // 5 + self.tentativa_area) * 5
                if self.B < 60:
                    self.B = 60
                self.A = self.B - self.b_p + self.a_p
            else:
                self.B = aprox_valor((self.S_est / self.R) ** 0.5)
                self.B = (self.B // 5 + self.tentativa_area) * 5
                if self.B < 60:
                    self.B = 60
                self.A = self.B * self.R

            #área
            self.S_sap = self.A * self.B

            if self.S_sap >= self.S_est:
                self.B += self.aumentar_lado_2
                if self.B % 5 != 0:
                    self.B = (self.B // 5 + 1) * 5
                # lado maior
                if self.balanco_igual:
                    self.A = self.B - self.b_p + self.a_p
                else:
                    self.A = self.B * self.R
                if self.A % 5 > 0:
                    self.A = aprox_valor((self.A // 5) * 5 + 5)
                # área
                self.S_sap = aprox_valor(self.A * self.B)
                break
            else:
                self.tentativa_area += 1



        tela_lado_menor = ttk.Frame(self.tela_base)
        tela_lado_menor.pack(expand=True, fill="both")
        texto_B_1 = ttk.Label(tela_lado_menor, text="Menor lado da sapata:")
        texto_B_1.grid(column=0, row=0, sticky="w")
        if self.balanco_igual:
            texto_B_2 = ttk.Label(tela_lado_menor, text="B = (b_p - a_p) / 2 + (0.25 * (b_p - a_p)^ 2 + S_est)^ (1 / 2)")
            texto_B_2.grid(column=0, row=1, sticky="w")
            texto_B_3 = ttk.Label(tela_lado_menor, text=f"B = ({self.b_p} - {self.a_p}) / 2 + (0.25 * ({self.b_p} - {self.a_p})^ 2 + {self.S_est})^ (1 / 2)")
            texto_B_3.grid(column=0, row=2, sticky="w")
            texto_B_4 = ttk.Label(tela_lado_menor, text=f"B = {self.B} {self.unidades["comprimento"]}")
            texto_B_4.grid(column=0, row=3, sticky="w")
        else:
            texto_B_2 = ttk.Label(tela_lado_menor, text="B = (S_est / R)^ (1 / 2)")
            texto_B_2.grid(column=0, row=1, sticky="w")
            texto_B_3 = ttk.Label(tela_lado_menor, text=f"B = ({self.S_est} / {self.R})^ (1 / 2)")
            texto_B_3.grid(column=0, row=2, sticky="w")
            texto_B_4 = ttk.Label(tela_lado_menor, text=f"B = {self.B} {self.unidades["comprimento"]}")
            texto_B_4.grid(column=0, row=3, sticky="w")
        #texto_B_4 = ttk.Label(tela_lado_menor, text=f"B = {self.B} {self.unidades["comprimento"]}")
        #texto_B_4.grid(column=0, row=4, sticky="w")

        separador_2 = ttk.Separator(self.tela_base, orient="horizontal")
        separador_2.pack(fill="x")

        tela_lado_maior = ttk.Frame(self.tela_base)
        tela_lado_maior.pack(expand=True, fill="both")
        texto_A_1 = ttk.Label(tela_lado_maior, text="Maior lado da sapata:")
        texto_A_1.grid(column=0, row=0, sticky="w")
        if self.balanco_igual:
            texto_A_2 = ttk.Label(tela_lado_maior, text="A = B - b_p + a_p")
            texto_A_2.grid(column=0, row=1, sticky="w")
            texto_A_3 = ttk.Label(tela_lado_maior, text=f"A = {self.B} - {self.b_p} + {self.a_p}")
            texto_A_3.grid(column=0, row=2, sticky="w")
            texto_A_4 = ttk.Label(tela_lado_maior, text=f"A = {self.A} {self.unidades["comprimento"]}")
            texto_A_4.grid(column=0, row=3, sticky="w")
        else:
            texto_A_2 = ttk.Label(tela_lado_maior, text="A = B * R")
            texto_A_2.grid(column=0, row=1, sticky="w")
            texto_A_3 = ttk.Label(tela_lado_maior, text=f"A = {self.B} * {self.R}")
            texto_A_3.grid(column=0, row=2, sticky="w")
            texto_A_4 = ttk.Label(tela_lado_maior, text=f"A = {self.A} {self.unidades["comprimento"]}")
            texto_A_4.grid(column=0, row=3, sticky="w")

        separador_3 = ttk.Separator(self.tela_base, orient="horizontal")
        separador_3.pack(fill="x")

        tela_area = ttk.Frame(self.tela_base)
        tela_area.pack(expand=True, fill="both")
        texto_area_1 = ttk.Label(tela_area, text="Área da sapata:")
        texto_area_1.grid(column=0, row=0, sticky="w")
        texto_area_2 = ttk.Label(tela_area, text="S_sap = A * B > S_est")
        texto_area_2.grid(column=0, row=1, sticky="w")
        texto_area_3 = ttk.Label(tela_area, text=f"S_sap = {self.A} * {self.B} > {self.S_est}")
        texto_area_3.grid(column=0, row=2, sticky="w")
        texto_area_4 = ttk.Label(tela_area,text=f"S_sap = {self.S_sap} {self.unidades["área"]} > {self.S_est} {self.unidades["área"]}")
        texto_area_4.grid(column=0, row=3, sticky="w")

        separador_4 = ttk.Separator(self.tela_base, orient="horizontal")
        separador_4.pack(fill="x")

        #balanços
        self.c_a = (self.A - self.a_p) / 2
        self.c_b = (self.B - self.b_p) / 2

        tela_balanco = ttk.Frame(self.tela_base)
        tela_balanco.pack(expand=True, fill="both")
        texto_balanco_1 = ttk.Label(tela_balanco, text="Balanços da sapata:")
        texto_balanco_1.grid(column=0, row=0, sticky="w")
        if self.balanco_igual:
            texto_balanco_2 = ttk.Label(tela_balanco, text="c_a = c_b = (A - a_p) / 2")
            texto_balanco_2.grid(column=0, row=1, sticky="w")
            texto_balanco_3 = ttk.Label(tela_balanco, text=f"c_a = c_b = ({self.A} - {self.a_p}) / 2")
            texto_balanco_3.grid(column=0, row=2, sticky="w")
            texto_balanco_4 = ttk.Label(tela_balanco, text=f"c_a = c_b = {self.c_a} {self.unidades["comprimento"]}")
            texto_balanco_4.grid(column=0, row=3, sticky="w")

        if not self.balanco_igual:
            texto_balanco_2 = ttk.Label(tela_balanco, text="c_a = (A - a_p) / 2")
            texto_balanco_2.grid(column=0, row=1, sticky="w")
            texto_balanco_3 = ttk.Label(tela_balanco, text=f"c_a = ({self.A} - {self.a_p}) / 2")
            texto_balanco_3.grid(column=0, row=2, sticky="w")
            texto_balanco_4 = ttk.Label(tela_balanco, text=f"c_a = {self.c_a} {self.unidades["comprimento"]}")
            texto_balanco_4.grid(column=0, row=3, sticky="w")

            texto_balanco_5 = ttk.Label(tela_balanco, text="c_b = (B - b_p) / 2")
            texto_balanco_5.grid(column=1, row=1, sticky="w")
            texto_balanco_6 = ttk.Label(tela_balanco, text=f"c_b = ({self.B} - {self.b_p}) / 2")
            texto_balanco_6.grid(column=1, row=2, sticky="w")
            texto_balanco_7 = ttk.Label(tela_balanco, text=f"c_b = {self.c_b} {self.unidades["comprimento"]}")
            texto_balanco_7.grid(column=1, row=3, sticky="w")

    def altura(self):
        # tela altura
        if self.tela_altura:
            self.tela_altura.destroy()
        self.tela_altura = ttk.Labelframe(self.tela_lateral_scroll.inner, text="Altura da sapata", padding=5)
        self.tela_altura.pack(expand=True, fill="both")

        #limite de rigidez
        H1 = aprox_valor((self.A - self.a_p) / 3)
        H2 = aprox_valor((self.B - self.b_p) / 3)
        self.H = max(H1, H2)

        tela_limite_rigidez = ttk.Frame(self.tela_altura)
        tela_limite_rigidez.pack(expand=True, fill="both")
        texto_limite_rigidez_1 = ttk.Label(tela_limite_rigidez, text="Limite de rigidez")
        texto_limite_rigidez_1.grid(column=0, row=0, sticky="w")
        texto_limite_rigidez_2 = ttk.Label(tela_limite_rigidez, text="H_1 = (A - a_p) / 3")
        texto_limite_rigidez_2.grid(column=0, row=1, sticky="w")
        texto_limite_rigidez_3 = ttk.Label(tela_limite_rigidez, text=f"H_1 = ({self.A} - {self.a_p}) / 3")
        texto_limite_rigidez_3.grid(column=0, row=2, sticky="w")
        texto_limite_rigidez_4 = ttk.Label(tela_limite_rigidez, text=f"H_1 = {H1} {self.unidades["comprimento"]}")
        texto_limite_rigidez_4.grid(column=0, row=3, sticky="w")

        texto_limite_rigidez_5 = ttk.Label(tela_limite_rigidez, text="H_2 = (B - b_p) / 3")
        texto_limite_rigidez_5.grid(column=1, row=1, sticky="w")
        texto_limite_rigidez_6 = ttk.Label(tela_limite_rigidez, text=f"H_2 = ({self.B} - {self.b_p}) / 3")
        texto_limite_rigidez_6.grid(column=1, row=2, sticky="w")
        texto_limite_rigidez_7 = ttk.Label(tela_limite_rigidez, text=f"H_2 = {H2} {self.unidades["comprimento"]}")
        texto_limite_rigidez_7.grid(column=1, row=3, sticky="w")
        texto_limite_rigidez_8 = ttk.Label(tela_limite_rigidez, text=f"H = {self.H} {self.unidades["comprimento"]}")
        texto_limite_rigidez_8.grid(column=0, row=4, sticky="w")

        separador_1 = ttk.Separator(self.tela_altura, orient="horizontal")
        separador_1.pack(fill="x")

        #ancoragem
        self.l_b =aprox_valor(0.7 * self.ancoragem(self.pilar_bitola)/10)

        tela_tipo_sapata = ttk.Frame(self.tela_altura)
        tela_tipo_sapata.pack(expand=True, fill="both")

        separador_2 = ttk.Separator(self.tela_altura, orient="horizontal")
        separador_2.pack(fill="x")

        tela_ancoragem = ttk.Frame(self.tela_altura)
        tela_ancoragem.pack(expand=True, fill="both")
        texto_comprimento_ancoragem_1 = ttk.Label(tela_ancoragem, text="Comprimento de ancoragem")
        texto_comprimento_ancoragem_1.grid(column=0, row=0, sticky="w")
        texto_comprimento_ancoragem_2 = ttk.Label(tela_ancoragem, text=f"l_b,nec = {self.l_b} {self.unidades["comprimento"]}")
        texto_comprimento_ancoragem_2.grid(column=0, row=1, sticky="w")

        separador_3 = ttk.Separator(self.tela_altura, orient="horizontal")
        separador_3.pack(fill="x")

        tela_altura_def = ttk.Frame(self.tela_altura)
        tela_altura_def.pack(expand=True, fill="both")

        separador_4 = ttk.Separator(self.tela_altura, orient="horizontal")
        separador_4.pack(fill="x")

        tela_altura_util = ttk.Frame(self.tela_altura)
        tela_altura_util.pack(expand=True, fill="both")

        #altura e altura útil
        mudanca_tipo = 0
        if not self.rigidez:
            while True:
                sair_break = False
                self.h = aprox_valor((self.l_b // 5 + self.tentativa_altura) * 5)
                self.d = aprox_valor(self.h - (self.cobrimento + self.pilar_bitola/2/10))
                if self.d >= self.l_b and self.h < self.H:
                    self.h += self.aumentar_altura
                    self.d += self.aumentar_altura
                    sair_break = True
                if self.h > self.H:
                    self.rigidez = True
                    mudanca_tipo = 1
                    self.tentativa_altura = 0
                    texto_para_tipo_sapata_1 = ttk.Label(tela_tipo_sapata, text="Tipo de sapata")
                    texto_para_tipo_sapata_1.grid(column=0, row=0, sticky="w")
                    texto_para_tipo_sapata_2 = ttk.Label(tela_tipo_sapata, text="Não é possível ser flexível. Seguintes cálculos adotam a sapata como Rígida.")
                    texto_para_tipo_sapata_2.grid(column=0, row=1, columnspan=2, sticky="w")
                    sair_break = True
                else:
                    self.tentativa_altura += 1
                if sair_break:
                    break

        if not self.rigidez:
            texto_para_tipo_sapata_1 = ttk.Label(tela_tipo_sapata, text="Tipo de sapata")
            texto_para_tipo_sapata_1.grid(column=0, row=0, sticky="w")
            texto_para_tipo_sapata_2 = ttk.Label(tela_tipo_sapata, text="Flexível")
            texto_para_tipo_sapata_2.grid(column=0, row=1, sticky="w")

            texto_altura_1 = ttk.Label(tela_altura_def, text="Altura da sapata")
            texto_altura_1.grid(column=0, row=0, sticky="w")
            texto_altura_2 = ttk.Label(tela_altura_def, text=f"h < H")
            texto_altura_2.grid(column=0, row=1, sticky="w")
            texto_altura_3 = ttk.Label(tela_altura_def, text=f"h = {self.h} {self.unidades["comprimento"]} < H = {self.H} {self.unidades["comprimento"]}")
            texto_altura_3.grid(column=0, row=2, sticky="w")

            texto_altura_util_1 = ttk.Label(tela_altura_util, text="Altura útil da sapata")
            texto_altura_util_1.grid(column=0, row=0, sticky="w")
            texto_altura_util_2 = ttk.Label(tela_altura_util, text="d = h - (c + ⌀_pil / 2) ≥ l_b")
            texto_altura_util_2.grid(column=0, row=1, sticky="w")
            texto_altura_util_3 = ttk.Label(tela_altura_util, text=f"d = {self.h} - ({self.cobrimento} + {self.pilar_bitola/ 10} / 2) ≥ {self.l_b} {self.unidades["bitola"]}")
            texto_altura_util_3.grid(column=0, row=2, sticky="w")
            texto_altura_util_4 = ttk.Label(tela_altura_util, text=f"d = {self.h - (self.cobrimento + self.pilar_bitola/ 10 / 2)} {self.unidades["comprimento"]} ≥ {self.l_b} {self.unidades["bitola"]}")
            texto_altura_util_4.grid(column=0, row=3, sticky="w")
            if self.aumentar_altura != 0 and self.aumentar_altura is not None:
                texto_altura_util_5 = ttk.Label(tela_altura_util, text=f"d = {self.d} {self.unidades["comprimento"]} ≥ {self.l_b} {self.unidades["bitola"]}")
                texto_altura_util_5.grid(column=0, row=4, sticky="w")

        if self.rigidez:
            while True:
                self.h = aprox_valor((self.H // 5 + self.tentativa_altura) * 5)
                self.d = aprox_valor(self.h - (self.cobrimento + self.pilar_bitola/2/10))
                if self.d >= self.l_b and self.h >= self.H:
                    self.h += self.aumentar_altura
                    self.d += self.aumentar_altura
                    break
                else:
                    self.tentativa_altura += 1
            try:
                if mudanca_tipo == 0:
                    texto_para_tipo_sapata_1 = ttk.Label(tela_tipo_sapata, text="Tipo de sapata")
                    texto_para_tipo_sapata_1.grid(column=0, row=0, sticky="w")
                    texto_para_tipo_sapata_2 = ttk.Label(tela_tipo_sapata, text="Rígida")
                    texto_para_tipo_sapata_2.grid(column=0, row=1, sticky="w")
            except:
                pass

            texto_altura_1 = ttk.Label(tela_altura_def, text="Altura da sapata")
            texto_altura_1.grid(column=0, row=0, sticky="w")
            texto_altura_2 = ttk.Label(tela_altura_def, text=f"h ≥ H")
            texto_altura_2.grid(column=0, row=1, sticky="w")
            texto_altura_3 = ttk.Label(tela_altura_def, text=f"h = {self.h} {self.unidades["comprimento"]} ≥ H = {self.H} {self.unidades["comprimento"]}")
            texto_altura_3.grid(column=0, row=2, sticky="w")

            texto_altura_util_1 = ttk.Label(tela_altura_util, text="Altura útil da sapata")
            texto_altura_util_1.grid(column=0, row=0, sticky="w")
            texto_altura_util_2 = ttk.Label(tela_altura_util, text="d = h - (cobrimento + ⌀_pil / 2) ≥ l_b")
            texto_altura_util_2.grid(column=0, row=1, sticky="w")
            texto_altura_util_3 = ttk.Label(tela_altura_util, text=f"d = {self.h} - ({self.cobrimento} + {self.pilar_bitola/10} / 2) ≥ {self.l_b} {self.unidades["bitola"]}")
            texto_altura_util_3.grid(column=0, row=2, sticky="w")
            texto_altura_util_4 = ttk.Label(tela_altura_util, text=f"d = {self.h - (self.cobrimento + self.pilar_bitola/10 / 2)} {self.unidades["comprimento"]} ≥ {self.l_b} {self.unidades["bitola"]}")
            texto_altura_util_4.grid(column=0, row=3, sticky="w")
            if self.aumentar_altura != 0 and self.aumentar_altura is not None:
                texto_altura_util_5 = ttk.Label(tela_altura_util, text=f"d = {self.d} {self.unidades["comprimento"]} ≥ {self.l_b} {self.unidades["bitola"]}")
                texto_altura_util_5.grid(column=0, row=4, sticky="w")


        # altura da face vertical
        self.h_0 = aprox_valor(max(self.h / 3, 15))

        separador_5 = ttk.Separator(self.tela_altura, orient="horizontal")
        separador_5.pack(fill="x")

        tela_face_vertical = ttk.Frame(self.tela_altura)
        tela_face_vertical.pack(expand=True, fill="both")

        texto_altura_face_1 = ttk.Label(tela_face_vertical, text="Altura das faces verticais nas extremidades da sapata")
        texto_altura_face_1.grid(column=0, row=0, sticky="w")
        if self.unidades["comprimento"] == "m":
            texto_altura_face_2 = ttk.Label(tela_face_vertical, text="h_0 = h / 3 ≥ 0.15 m")
            texto_altura_face_2.grid(column=0, row=1, sticky="w")
            texto_altura_face_3 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h} / 3 ≥ 0.15 m")
            texto_altura_face_3.grid(column=0, row=2, sticky="w")
            texto_altura_face_4 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h_0} m ≥ 0.15 m")
            texto_altura_face_4.grid(column=0, row=3, sticky="w")
        elif self.unidades["comprimento"] == "cm":
            texto_altura_face_2 = ttk.Label(tela_face_vertical, text="h_0 = h / 3 ≥ 15 cm")
            texto_altura_face_2.grid(column=0, row=1, sticky="w")
            texto_altura_face_3 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h} / 3 ≥ 15 cm")
            texto_altura_face_3.grid(column=0, row=2, sticky="w")
            texto_altura_face_4 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h_0} cm ≥ 15 cm")
            texto_altura_face_4.grid(column=0, row=3, sticky="w")
        elif self.unidades["comprimento"] == "mm":
            texto_altura_face_2 = ttk.Label(tela_face_vertical, text="h_0 = h / 3 ≥ 150 mm")
            texto_altura_face_2.grid(column=0, row=1, sticky="w")
            texto_altura_face_3 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h} / 3 ≥ 150 mm")
            texto_altura_face_3.grid(column=0, row=2, sticky="w")
            texto_altura_face_4 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h_0} mm ≥ 150 mm")
            texto_altura_face_4.grid(column=0, row=3, sticky="w")

        if self.h_0 % 5 > 0:
            self.h_0 = (self.h_0 // 5) * 5 + 5

        if self.unidades["comprimento"] == "m":
            texto_altura_face_5 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h_0} m")
            texto_altura_face_5.grid(column=0, row=4, sticky="w")
        if self.unidades["comprimento"] == "cm":
            texto_altura_face_5 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h_0} cm")
            texto_altura_face_5.grid(column=0, row=4, sticky="w")
        if self.unidades["comprimento"] == "mm":
            texto_altura_face_5 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h_0} mm")
            texto_altura_face_5.grid(column=0, row=4, sticky="w")

        # ângulo da superfície inclinada
        tg_alfa_a = (self.h - self.h_0) / self.c_a
        tg_alfa_b = (self.h - self.h_0) / self.c_b
        self.alfa_inca = aprox_valor(degrees(atan(tg_alfa_a)))  # maior que 30 tem que botar forma
        self.alfa_incb = aprox_valor(degrees(atan(tg_alfa_b)))  # maior que 30 tem que botar forma

        separador_6 = ttk.Separator(self.tela_altura, orient="horizontal")
        separador_6.pack(fill="x")

        tela_angulo_alfa = ttk.Frame(self.tela_altura)
        tela_angulo_alfa.pack(expand=True, fill="both")

        texto_angulo_alfa_1 = ttk.Label(tela_angulo_alfa, text="Ângulo da superfície inclinada da sapata")
        texto_angulo_alfa_1.grid(column=0, row=0, columnspan=2, sticky="w")
        texto_angulo_alfa_2 = ttk.Label(tela_angulo_alfa, text="tan(α_a) = (h - h_0) / c_a")
        texto_angulo_alfa_2.grid(column=0, row=1, sticky="w")
        texto_angulo_alfa_3 = ttk.Label(tela_angulo_alfa, text=f"tan(α_a) = ({self.h} - {self.h_0}) / {self.c_a}")
        texto_angulo_alfa_3.grid(column=0, row=2, sticky="w")
        texto_angulo_alfa_4 = ttk.Label(tela_angulo_alfa, text=f"α_a = {self.alfa_inca}°")
        texto_angulo_alfa_4.grid(column=0, row=3, sticky="w")
        texto_angulo_alfa_5 = ttk.Label(tela_angulo_alfa, text="tan(α_b) = (h - h_0) / c_b")
        texto_angulo_alfa_5.grid(column=1, row=1, sticky="w")
        texto_angulo_alfa_6 = ttk.Label(tela_angulo_alfa, text=f"tan(α_b) = ({self.h} - {self.h_0}) / {self.c_b}")
        texto_angulo_alfa_6.grid(column=1, row=2, sticky="w")
        texto_angulo_alfa_7 = ttk.Label(tela_angulo_alfa, text=f"α_b = {self.alfa_incb}°")
        texto_angulo_alfa_7.grid(column=1, row=3, sticky="w")
        if self.alfa_inca > 30:
            texto_angulo_alfa_8 = ttk.Label(tela_angulo_alfa, text=f"Necessário colocar forma na direção A")
            texto_angulo_alfa_8.grid(row=4, column=0, sticky="w")
        else:
            texto_angulo_alfa_8 = ttk.Label(tela_angulo_alfa, text=f"Desnecessário colocar forma na direção A")
            texto_angulo_alfa_8.grid(row=4, column=0, sticky="w")
        if self.alfa_incb > 30:
            texto_angulo_alfa_9 = ttk.Label(tela_angulo_alfa, text=f"Necessário colocar forma na direção B")
            texto_angulo_alfa_9.grid(row=4, column=1, sticky="w")
        else:
            texto_angulo_alfa_9 = ttk.Label(tela_angulo_alfa, text=f"Desnecessário colocar forma na direção B")
            texto_angulo_alfa_9.grid(row=4, column=1, sticky="w")

    def momentos_internos(self):
        # tela momentos internos
        if self.tela_momento_interno:
            self.tela_momento_interno.destroy()
        self.tela_momento_interno = ttk.Labelframe(self.tela_lateral_scroll.inner, text="Momentos fletores internos solicitantes", padding=5)
        self.tela_momento_interno.pack(expand=True, fill="both")

        # pelo CEB-70
        tela_cab = ttk.Frame(self.tela_momento_interno)
        tela_cab.pack(expand=True, fill="both")
        texto_ceb_1 = ttk.Label(tela_cab, text="Limites para aplicação do processo CEB-70")
        texto_ceb_1.grid(row=0, column=0, columnspan=3, sticky="w")
        texto_ceb_2 = ttk.Label(tela_cab, text="h / 2 ≤ c_a ≤ 2 * h")
        texto_ceb_2.grid(row=1, column=0, sticky="w")
        texto_ceb_3 = ttk.Label(tela_cab, text=f"{self.h} / 2 ≤ {self.c_a} ≤ 2 * {self.h}")
        texto_ceb_3.grid(row=2, column=0, sticky="w")
        texto_ceb_4 = ttk.Label(tela_cab, text=f"{self.h / 2} ≤ {self.c_a} ≤ {2 * self.h}")
        texto_ceb_4.grid(row=3, column=0, sticky="w")

        if 0.5 <= self.c_a / self.h <= 2:
            texto_ceb_5 = ttk.Label(tela_cab, text=f"OK!")
            texto_ceb_5.grid(row=4, column=0, sticky="w")

            separador_1 = ttk.Separator(self.tela_momento_interno, orient="horizontal")
            separador_1.pack(fill="x")

            if self.rigidez:
                #pressão no solo
                self.p_d = aprox_valor(self.gama_f * self.N_k / self.S_sap)

                tela_pressao = ttk.Frame(self.tela_momento_interno)
                tela_pressao.pack(expand=True, fill="both")
                texto_pressao_solo_1 = ttk.Label(tela_pressao, text="Pressão no solo")
                texto_pressao_solo_1.grid(row=0, column=0, sticky="w")
                texto_pressao_solo_2 = ttk.Label(tela_pressao, text=f"p_d = γf * N_k / S_sap")
                texto_pressao_solo_2.grid(row=1, column=0, sticky="w")
                texto_pressao_solo_3 = ttk.Label(tela_pressao, text=f"p_d = {self.gama_f} * {self.N_k} / {self.S_sap}")
                texto_pressao_solo_3.grid(row=2, column=0, sticky="w")
                texto_pressao_solo_4 = ttk.Label(tela_pressao, text=f"p_d = {self.p_d} {self.unidades["tensão"]}")
                texto_pressao_solo_4.grid(row=3, column=0, sticky="w")

                separador_2 = ttk.Separator(self.tela_momento_interno, orient="horizontal")
                separador_2.pack(fill="x")

                #distâncias das seções de referência S1
                self.x_A = aprox_valor(self.c_a + 0.15 * self.a_p)
                self.x_B = aprox_valor(self.c_b + 0.15 * self.b_p)

                tela_distancia = ttk.Frame(self.tela_momento_interno)
                tela_distancia.pack(expand=True, fill="both")
                texto_distancia_1 = ttk.Label(tela_distancia, text="Distâncias das seções de referência S1 às extremidades da sapata")
                texto_distancia_1.grid(row=0, column=0, columnspan=3, sticky="w")
                texto_distancia_2 = ttk.Label(tela_distancia, text=f"x_A = c_a + 0.15 * a_p")
                texto_distancia_2.grid(row=1, column=0, sticky="w")
                texto_distancia_3 = ttk.Label(tela_distancia, text=f"x_A = {self.c_a} + 0.15 * {self.a_p}")
                texto_distancia_3.grid(row=2, column=0, sticky="w")
                texto_distancia_4 = ttk.Label(tela_distancia, text=f"x_A = {self.x_A} {self.unidades["comprimento"]}")
                texto_distancia_4.grid(row=3, column=0, sticky="w")
                texto_distancia_5 = ttk.Label(tela_distancia, text=f"x_B = c_b + 0.15 * b_p")
                texto_distancia_5.grid(row=1, column=1, sticky="w")
                texto_distancia_6 = ttk.Label(tela_distancia, text=f"x_B = {self.c_b} + 0.15 * {self.b_p}")
                texto_distancia_6.grid(row=2, column=1, sticky="w")
                texto_distancia_7 = ttk.Label(tela_distancia, text=f"x_B = {self.x_B} {self.unidades["comprimento"]}")
                texto_distancia_7.grid(row=3, column=1, sticky="w")

                separador_3 = ttk.Separator(self.tela_momento_interno, orient="horizontal")
                separador_3.pack(fill="x")


                #momento fletores nas seções de referência S1
                self.M_1Ad = aprox_valor(self.p_d * (self.x_A ** 2) * self.B / 2)
                self.M_1Bd = aprox_valor(self.p_d * (self.x_B ** 2) * self.A / 2)

                tela_momento_fletor = ttk.Frame(self.tela_momento_interno)
                tela_momento_fletor.pack(expand=True, fill="both")
                texto_momento_fletor_1 = ttk.Label(tela_momento_fletor, text="Cálculo dos momentos fletores nas seções de referência S1A e S1B")
                texto_momento_fletor_1.grid(row=0, column=0, columnspan=3, sticky="w")
                texto_momento_fletor_2 = ttk.Label(tela_momento_fletor, text=f"M_1Ad = p_dA * (x_A)^ 2 * B / 2")
                texto_momento_fletor_2.grid(row=1, column=0, sticky="w")
                texto_momento_fletor_3 = ttk.Label(tela_momento_fletor, text=f"M_1Ad = {self.p_dA} * ({self.x_A})^ 2 * {self.B} / 2")
                texto_momento_fletor_3.grid(row=2, column=0, sticky="w")
                texto_momento_fletor_4 = ttk.Label(tela_momento_fletor, text=f"M_1Ad = {self.M_1Ad} {self.unidades["momento"]}")
                texto_momento_fletor_4.grid(row=3, column=0, sticky="w")
                texto_momento_fletor_5 = ttk.Label(tela_momento_fletor, text=f"M_1Bd = p_dB * (x_B)^ 2 * B / 2")
                texto_momento_fletor_5.grid(row=1, column=1, sticky="w")
                texto_momento_fletor_6 = ttk.Label(tela_momento_fletor, text=f"M_1Bd = {self.p_dB} * ({self.x_B})^ 2 * {self.A} / 2")
                texto_momento_fletor_6.grid(row=2, column=1, sticky="w")
                texto_momento_fletor_7 = ttk.Label(tela_momento_fletor, text=f"M_1Bd = {self.M_1Bd} {self.unidades["momento"]}")
                texto_momento_fletor_7.grid(row=3, column=1, sticky="w")

            elif not self.rigidez:

                self.p_d = aprox_valor(self.gama_f * self.N_k / self.S_sap)
                self.N_d = aprox_valor(self.gama_f * self.N_k)
                lado = self.A
                lado_pilar = self.a_p
                outro_lado = self.B
                outro_pilar = self.b_p
                #área por trapézios
                self.M_1Ad = self.N_d / 4 * (((lado - lado_pilar)/6) * ((2 * outro_lado + outro_pilar)/(outro_lado + outro_pilar)) + lado_pilar/6)
                self.M_1Bd = self.N_d / 4 * (((outro_lado - outro_pilar)/6) * ((2 * lado + lado_pilar)/(lado + lado_pilar)) + outro_pilar/6)

                self.M_1Bd = aprox_valor(self.M_1Bd)
                self.M_1Ad = aprox_valor(self.M_1Ad)
                self.V_Ad = aprox_valor(self.N_d / 4 * (1 - self.b_p / self.B) * (1 - self.a_p / self.A))
                self.V_Bd = aprox_valor(self.N_d / 4 * (1 - self.b_p / self.B) * (1 - self.a_p / self.A))

                tela_pressao = ttk.Frame(self.tela_momento_uma_excentricidade)
                tela_pressao.pack(expand=True, fill="both")

                separador_8 = ttk.Separator(self.tela_momento_uma_excentricidade, orient="horizontal")
                separador_8.pack(expand=True, fill="x")

                tela_forca = ttk.Frame(self.tela_momento_uma_excentricidade)
                tela_forca.pack(expand=True, fill="both")

                separador_9 = ttk.Separator(self.tela_momento_uma_excentricidade, orient="horizontal")
                separador_9.pack(expand=True, fill="x")

                tela_momento = ttk.Frame(self.tela_momento_uma_excentricidade)
                tela_momento.pack(expand=True, fill="both")

                separador_10 = ttk.Separator(self.tela_momento_uma_excentricidade, orient="horizontal")
                separador_10.pack(expand=True, fill="x")

                tela_cortante = ttk.Frame(self.tela_momento_uma_excentricidade)
                tela_cortante.pack(expand=True, fill="both")


                texto_forca_1 = ttk.Label(tela_forca, text="Força normal de cálculo")
                texto_forca_1.grid(row=0, column=0, sticky="w")
                texto_forca_2 = ttk.Label(tela_forca, text="N_d = γf * N_k")
                texto_forca_2.grid(row=1, column=0, sticky="w")
                texto_forca_3 = ttk.Label(tela_forca, text=f"N_d = {self.gama_f} * {self.N_k}")
                texto_forca_3.grid(row=2, column=0, sticky="w")
                texto_forca_4 = ttk.Label(tela_forca, text=f"N_d = {self.N_d} {self.unidades["carga"]}")
                texto_forca_4.grid(row=3, column=0, sticky="w")


                texto_momento_1 = ttk.Label(tela_momento, text="Cálculo dos momentos fletores máximos")
                texto_momento_1.grid(row=0, column=0, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = N_d / 4 * (((A - a_p) / 6) * ((2 * B + b_p) / (B + b_p)) + a_p / 6)")
                texto_momento_1.grid(row=1, column=0, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = {self.N_d} / 4 * ((({lado} - {lado_pilar}) / 6) * ((2 * {outro_lado} + {outro_pilar}) / ({outro_lado} + {outro_pilar})) + {lado_pilar} / 6)")
                texto_momento_1.grid(row=2, column=0, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = {self.M_1Ad} {self.unidades["momento"]}")
                texto_momento_1.grid(row=3, column=0, sticky="w")

                texto_momento_1 = ttk.Label(tela_momento, text="M_1Bd = N_d / 4 * (((B - b_p) / 6) * ((2 * A + a_p) / (A + a_p)) + b_p / 6)")
                texto_momento_1.grid(row=1, column=1, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Bd = {self.N_d} / 4 * ((({outro_lado} - {outro_pilar}) / 6) * ((2 * {lado} + {lado_pilar}) / ({lado} + {lado_pilar})) + {outro_pilar} / 6)")
                texto_momento_1.grid(row=2, column=1, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Bd = {self.M_1Bd} {self.unidades["momento"]}")
                texto_momento_1.grid(row=3, column=1, sticky="w")


                texto_cortante_1 = ttk.Label(tela_cortante, text="Cálculo dos momentos fletores máximos")
                texto_cortante_1.grid(row=0, column=0, sticky="w")
                texto_cortante_2 = ttk.Label(tela_cortante, text=f"V_Ad = V_Bd = N_d / 4 * (1 - b_p / B) * (1 - a_p / A)")
                texto_cortante_2.grid(row=1, column=0, sticky="w")
                texto_cortante_2 = ttk.Label(tela_cortante, text=f"V_Ad = V_Bd = {self.N_d} / 4 * (1 - {self.b_p} / {self.B}) * (1 - {self.a_p} / {self.A})")
                texto_cortante_2.grid(row=2, column=0, sticky="w")
                texto_cortante_2 = ttk.Label(tela_cortante, text=f"V_Ad = V_Bd = {self.V_Ad} {self.unidades["carga"]}")
                texto_cortante_2.grid(row=3, column=0, sticky="w")


        elif 0.5 > self.c_a / self.h:
            texto_ceb_5 = ttk.Label(tela_cab, text=f"Não OK!")
            texto_ceb_5.grid(row=4, column=0, sticky="w")

            self.tentativa_area += 1
            self.base()
            self.altura()
            self.momentos_internos()

        elif self.c_a / self.h > 2:
            texto_ceb_5 = ttk.Label(tela_cab, text=f"Não OK!")
            texto_ceb_5.grid(row=4, column=0, sticky="w")

            self.tentativa_altura += 1
            self.base()
            self.altura()
            self.momentos_internos()

    def momentos_internos_1_excentricidade(self):
        # tela momentos internos 1 excentricidade
        if self.tela_momento_uma_excentricidade:
            self.tela_momento_uma_excentricidade.destroy()
        self.tela_momento_uma_excentricidade = ttk.Labelframe(self.tela_lateral_scroll.inner, text="Momentos fletores internos solicitantes", padding=5)
        self.tela_momento_uma_excentricidade.pack(expand=True, fill="both")

        # pelo CEB-70
        tela_ceb = ttk.Frame(self.tela_momento_uma_excentricidade)
        tela_ceb.pack(expand=True, fill="both")
        texto_ceb_1 = ttk.Label(tela_ceb, text="Limites para aplicação do processo CEB-70")
        texto_ceb_1.grid(row=0, column=0, sticky="w")
        texto_ceb_2 = ttk.Label(tela_ceb, text="h / 2 ≤ c_a ≤ 2 * h")
        texto_ceb_2.grid(row=1, column=0, sticky="w")
        texto_ceb_3 = ttk.Label(tela_ceb, text=f"{self.h} / 2 ≤ {self.c_a} ≤ 2 * {self.h}")
        texto_ceb_3.grid(row=2, column=0, sticky="w")
        texto_ceb_4 = ttk.Label(tela_ceb, text=f"{self.h / 2} {self.unidades["comprimento"]} ≤ {self.c_a} {self.unidades["comprimento"]} ≤ {2 * self.h} {self.unidades["comprimento"]}")
        texto_ceb_4.grid(row=3, column=0, sticky="w")

        if 0.5 <= self.c_a / self.h <= 2:
            texto_ceb_5 = ttk.Label(tela_ceb, text=f"OK!")
            texto_ceb_5.grid(row=4, column=0, sticky="w")

            separador_1 = ttk.Separator(self.tela_momento_uma_excentricidade, orient="horizontal")
            separador_1.pack(expand=True, fill="x")

            #tensões (valores de cálculo) máxima e mínima aplicadas no solo
            tela_lim_exc = ttk.Frame(self.tela_momento_uma_excentricidade)
            tela_lim_exc.pack(expand=True, fill="both")
            if self.M_a != 0:
                self.M_d = self.M_a
                lim_nucleo_inercia = aprox_valor(self.A / 6)
                lado = self.A
                outro_lado = self.B
                lado_balanco = self.c_a
                outro_lado_balanco = self.c_b
                lado_pilar = self.a_p
                outro_pilar = self.b_p

                texto_lim_exc_1 = ttk.Label(tela_lim_exc, text="Limite para núcleo de inércia")
                texto_lim_exc_1.grid(row=0, column=0, sticky="w")
                texto_lim_exc_2 = ttk.Label(tela_lim_exc, text=f"A / 6 = {self.A} / 6")
                texto_lim_exc_2.grid(row=1, column=0, sticky="w")
                texto_lim_exc_3 = ttk.Label(tela_lim_exc, text=f"{lim_nucleo_inercia} {self.unidades["comprimento"]}")
                texto_lim_exc_3.grid(row=2, column=0, sticky="w")

            elif self.M_b != 0:
                self.M_d = self.M_b
                lim_nucleo_inercia = self.B / 6
                lado = self.B
                outro_lado = self.A
                lado_balanco = self.c_b
                outro_lado_balanco = self.c_a
                lado_pilar = self.b_p
                outro_pilar = self.a_p

                texto_lim_exc_1 = ttk.Label(tela_lim_exc, text="Limite para núcleo de inércia")
                texto_lim_exc_1.grid(row=0, column=0, rowspan=2, sticky="w")
                texto_lim_exc_2 = ttk.Label(tela_lim_exc, text=f"B / 6 = {self.B} / 6")
                texto_lim_exc_2.grid(row=1, column=0, sticky="w")
                texto_lim_exc_4 = ttk.Label(tela_lim_exc, text=f"{lim_nucleo_inercia} {self.unidades["comprimento"]}")
                texto_lim_exc_4.grid(row=2, column=0, sticky="w")

            separador_2 = ttk.Separator(self.tela_momento_uma_excentricidade, orient="horizontal")
            separador_2.pack(expand=True, fill="x")

            self.e_d = aprox_valor(self.gama_f * self.M_d / (self.gama_f * self.N_k))

            tela_excentricidade = ttk.Frame(self.tela_momento_uma_excentricidade)
            tela_excentricidade.pack(expand=True, fill="both")
            texto_excentricidade_1 = ttk.Label(tela_excentricidade, text="Excentricidade")
            texto_excentricidade_1.grid(row=0, column=0, sticky="w")
            texto_excentricidade_2 = ttk.Label(tela_excentricidade, text="e_d = γf * M_d / (γf * N_k)")
            texto_excentricidade_2.grid(row=1, column=0, sticky="w")
            texto_excentricidade_3 = ttk.Label(tela_excentricidade, text=f"e_d = {self.gama_f} * {self.M_d} / ({self.gama_f} * {self.N_k})")
            texto_excentricidade_3.grid(row=2, column=0, sticky="w")
            texto_excentricidade_4 = ttk.Label(tela_excentricidade, text=f"e_d = {self.e_d} {self.unidades["comprimento"]}")
            texto_excentricidade_4.grid(row=3, column=0, sticky="w")

            separador_3 = ttk.Separator(self.tela_momento_uma_excentricidade, orient="horizontal")
            separador_3.pack(expand=True, fill="x")

            tela_ver_exc = ttk.Frame(self.tela_momento_uma_excentricidade)
            tela_ver_exc.pack(expand=True, fill="both")

            separador_4 = ttk.Separator(self.tela_momento_uma_excentricidade, orient="horizontal")
            separador_4.pack(expand=True, fill="x")

            tela_tensoes = ttk.Frame(self.tela_momento_uma_excentricidade)
            tela_tensoes.pack(expand=True, fill="both")

            texto_ver_exc_1 = ttk.Label(tela_ver_exc, text=f"Verificação")
            texto_ver_exc_1.grid(row=0, column=0, sticky="w")

            if self.e_d < lim_nucleo_inercia:
                if self.M_a != 0:
                    texto_ver_exc_2 = ttk.Label(tela_ver_exc, text="e_d < A / 6")
                    texto_ver_exc_2.grid(row=1, column=0, sticky="w")
                elif self.M_b != 0:
                    texto_ver_exc_2 = ttk.Label(tela_ver_exc, text="e_d < B / 6")
                    texto_ver_exc_2.grid(row=1, column=0, sticky="w")
                texto_ver_exc_3 = ttk.Label(tela_ver_exc, text=f"{self.e_d} {self.unidades["comprimento"]} < {lim_nucleo_inercia} {self.unidades["comprimento"]}")
                texto_ver_exc_3.grid(row=2, column=0, sticky="w")


                sigma_max = aprox_valor(self.gama_f * self.N_k / self.S_sap * (1 + 6 * self.e_d / lado))
                sigma_min = aprox_valor(self.gama_f * self.N_k / self.S_sap * (1 - 6 * self.e_d / lado))

                texto_tensoes_1 = ttk.Label(tela_tensoes, text="Tensões aplicadas no solo")
                texto_tensoes_1.grid(row=0, column=0, sticky="w")
                if self.M_a != 0:
                    texto_tensoes_2 = ttk.Label(tela_tensoes, text="σ = γf * N_k / S_sap * (1 ± 6 * e_d / A)")
                    texto_tensoes_2.grid(row=1, column=0, sticky="w")
                elif self.M_b != 0:
                    texto_tensoes_2 = ttk.Label(tela_tensoes, text="σ = γf * N_k / S_sap * (1 ± 6 * e_d / B)")
                    texto_tensoes_2.grid(row=1, column=0, sticky="w")

                texto_tensoes_3 = ttk.Label(tela_tensoes,text=f"σ_max = {self.gama_f} * {self.N_k} / {self.S_sap} * (1 + 6 * {self.e_d} / {lado})")
                texto_tensoes_3.grid(row=2, column=0, sticky="w")
                texto_tensoes_4 = ttk.Label(tela_tensoes,text=f"σ_max = {sigma_max} {self.unidades["tensão"]}")
                texto_tensoes_4.grid(row=3, column=0, sticky="w")
                texto_tensoes_5 = ttk.Label(tela_tensoes,text=f"σ_min = {self.gama_f} * {self.N_k} / {self.S_sap} * (1 - 6 * {self.e_d} / {lado})")
                texto_tensoes_5.grid(row=2, column=1, sticky="w")
                texto_tensoes_6 = ttk.Label(tela_tensoes,text=f"σ_min = {sigma_min} {self.unidades["tensão"]}")
                texto_tensoes_6.grid(row=3, column=1, sticky="w")

            elif self.e_d == lim_nucleo_inercia:
                if self.M_a != 0:
                    texto_ver_exc_2 = ttk.Label(tela_ver_exc, text="e_d = A / 6")
                    texto_ver_exc_2.grid(row=1, column=0, sticky="w")
                elif self.M_b != 0:
                    texto_ver_exc_2 = ttk.Label(tela_ver_exc, text="e_d = B / 6")
                    texto_ver_exc_2.grid(row=1, column=0, sticky="w")
                texto_ver_exc_3 = ttk.Label(tela_ver_exc, text=f"{self.e_d} {self.unidades["comprimento"]} = {lim_nucleo_inercia} {self.unidades["comprimento"]}")
                texto_ver_exc_3.grid(row=2, column=0, sticky="w")

                sigma_max = aprox_valor(2 * self.gama_f * self.N_k / self.S_sap)
                sigma_min = 0

                texto_tensoes_1 = ttk.Label(tela_tensoes, text="Tensões aplicadas no solo")
                texto_tensoes_1.grid(row=0, column=0, sticky="w")
                texto_tensoes_2 = ttk.Label(tela_tensoes, text="σ_max = 2 * γf * N_k / S_sap")
                texto_tensoes_2.grid(row=1, column=0, sticky="w")
                texto_tensoes_3 = ttk.Label(tela_tensoes,text=f"σ_max = 2 * {self.gama_f} * {self.N_k} / {self.S_sap}")
                texto_tensoes_3.grid(row=2, column=0, sticky="w")
                texto_tensoes_4 = ttk.Label(tela_tensoes,text=f"σ_max = {sigma_max} {self.unidades["tensão"]}")
                texto_tensoes_4.grid(row=3, column=0, sticky="w")
                texto_tensoes_6 = ttk.Label(tela_tensoes,text=f"σ_min = {sigma_min} {self.unidades["tensão"]}")
                texto_tensoes_6.grid(row=3, column=1, sticky="w")

            elif self.e_d > lim_nucleo_inercia:
                if self.M_a != 0:
                    texto_ver_exc_2 = ttk.Label(tela_ver_exc, text="e_d > A / 6")
                    texto_ver_exc_2.grid(row=1, column=0, sticky="w")
                elif self.M_b != 0:
                    texto_ver_exc_2 = ttk.Label(tela_ver_exc, text="e_d > B / 6")
                    texto_ver_exc_2.grid(row=1, column=0, sticky="w")
                texto_ver_exc_3 = ttk.Label(tela_ver_exc, text=f"{self.e_d} {self.unidades["comprimento"]} > {lim_nucleo_inercia} {self.unidades["comprimento"]}")
                texto_ver_exc_3.grid(row=2, column=0, sticky="w")

                sigma_max = aprox_valor(2 * self.gama_f * self.N_k / (3 * outro_lado * (lado / 2 - self.e_d)))
                sigma_min = 0

                texto_tensoes_1 = ttk.Label(tela_tensoes, text="Tensões aplicadas no solo")
                texto_tensoes_1.grid(row=0, column=0, sticky="w")
                if self.M_a != 0:
                    texto_tensoes_2 = ttk.Label(tela_tensoes, text="σ_max = 2 * γf * N_k / (3 * B * (A / 2 - e_d))")
                    texto_tensoes_2.grid(row=1, column=0, sticky="w")
                elif self.M_b != 0:
                    texto_tensoes_2 = ttk.Label(tela_tensoes, text="σ_max = 2 * γf * N_k / (3 * A * (B / 2 - e_d))")
                    texto_tensoes_2.grid(row=1, column=0, sticky="w")

                texto_tensoes_3 = ttk.Label(tela_tensoes,text=f"σ_max = 2 * {self.gama_f} * {self.N_k} / (3 * {outro_lado} * ({lado} / 2 - {self.e_d})")
                texto_tensoes_3.grid(row=2, column=0, sticky="w")
                texto_tensoes_4 = ttk.Label(tela_tensoes,text=f"σ_max = {sigma_max} {self.unidades["tensão"]}")
                texto_tensoes_4.grid(row=3, column=0, sticky="w")
                texto_tensoes_6 = ttk.Label(tela_tensoes,text=f"σ_min = {sigma_min} {self.unidades["tensão"]}")
                texto_tensoes_6.grid(row=3, column=1, sticky="w")


            separador_5 = ttk.Separator(self.tela_momento_uma_excentricidade, orient="horizontal")
            separador_5.pack(expand=True, fill="x")


            if self.rigidez:
                tela_distancia = ttk.Frame(self.tela_momento_uma_excentricidade)
                tela_distancia.pack(expand=True, fill="both")

                separador_6 = ttk.Separator(self.tela_momento_uma_excentricidade, orient="horizontal")
                separador_6.pack(expand=True, fill="x")

                tela_pressao = ttk.Frame(self.tela_momento_uma_excentricidade)
                tela_pressao.pack(expand=True, fill="both")

                separador_7 = ttk.Separator(self.tela_momento_uma_excentricidade, orient="horizontal")
                separador_7.pack(expand=True, fill="x")

                tela_momento = ttk.Frame(self.tela_momento_uma_excentricidade)
                tela_momento.pack(expand=True, fill="both")

                self.sigma1 = sigma_max
                x_lado = aprox_valor(lado_balanco + 0.15 * lado_pilar)
                x_outro = aprox_valor(outro_lado_balanco + 0.15 * outro_pilar)
                if self.e_d <= lim_nucleo_inercia:
                    dist = lado
                else:
                    dist = 3 * (lado / 2 - self.e_d)
                p_1lado = aprox_valor(sigma_max - (sigma_max - sigma_min) * x_lado / dist)
                p_1 = aprox_valor(p_1lado * x_lado)
                p_2 = aprox_valor((sigma_max - p_1lado) * x_lado / 2)
                p_med = aprox_valor((sigma_max + sigma_min) / 2)
                self.p_d = max(p_1lado, p_med)
                if self.M_d == self.M_a:
                    self.M_1Ad = aprox_valor((p_1 * x_lado / 2 + p_2 * x_lado * 2 / 3) * outro_lado)
                    self.M_1Bd = aprox_valor(p_med * (x_outro ** 2) / 2 * lado)
                else:
                    self.M_1Bd = aprox_valor((p_1 * x_lado / 2 + p_2 * x_lado * 2 / 3) * outro_lado)
                    self.M_1Ad = aprox_valor(p_med * (x_outro ** 2) / 2 * lado)

                #pressão no solo
                texto_pressao_solo_1 = ttk.Label(tela_pressao, text="Pressão no solo")
                texto_pressao_solo_1.grid(row=0, column=0, sticky="w")
                if self.M_a != 0:
                    texto_distancia_1 = ttk.Label(tela_distancia, text="Distâncias das seções de referência S1 às extremidades da sapata")
                    texto_distancia_1.grid(row=0, column=0, columnspan=3, sticky="w")
                    texto_distancia_2 = ttk.Label(tela_distancia, text=f"x_A = c_a + 0.15 * a_p")
                    texto_distancia_2.grid(row=1, column=0, sticky="w")
                    texto_distancia_3 = ttk.Label(tela_distancia, text=f"x_A = {self.c_a} + 0.15 * {self.a_p}")
                    texto_distancia_3.grid(row=2, column=0, sticky="w")
                    texto_distancia_4 = ttk.Label(tela_distancia, text=f"x_A = {x_lado} {self.unidades["comprimento"]}")
                    texto_distancia_4.grid(row=3, column=0, sticky="w")
                    texto_distancia_5 = ttk.Label(tela_distancia, text=f"x_B = c_b + 0.15 * b_p")
                    texto_distancia_5.grid(row=1, column=1, sticky="w")
                    texto_distancia_6 = ttk.Label(tela_distancia, text=f"x_B = {self.c_b} + 0.15 * {self.b_p}")
                    texto_distancia_6.grid(row=2, column=1, sticky="w")
                    texto_distancia_7 = ttk.Label(tela_distancia, text=f"x_B = {x_outro} {self.unidades["comprimento"]}")
                    texto_distancia_7.grid(row=3, column=1, sticky="w")
                    if self.e_d <= lim_nucleo_inercia:
                        texto_pressao_solo_2 = ttk.Label(tela_pressao, text="p_1A = σ_max - (σ_max - σ_min) * x_A / A")
                        texto_pressao_solo_2.grid(row=1, column=0, sticky="w")
                        texto_pressao_solo_3 = ttk.Label(tela_pressao, text=f"p_1A = {sigma_max} - ({sigma_max} - {sigma_min}) * {x_lado} / {lado}")
                        texto_pressao_solo_3.grid(row=2, column=0, sticky="w")
                        texto_pressao_solo_4 = ttk.Label(tela_pressao, text=f"p_1A = {p_1lado} {self.unidades["tensão"]}")
                        texto_pressao_solo_4.grid(row=3, column=0, sticky="w")
                    else:
                        texto_pressao_solo_2 = ttk.Label(tela_pressao, text="p_1A = σ_max - (σ_max - σ_min) * x_A / (3 * (A / 2 - e_d))")
                        texto_pressao_solo_2.grid(row=1, column=0, sticky="w")
                        texto_pressao_solo_3 = ttk.Label(tela_pressao, text=f"p_1A = {sigma_max} - ({sigma_max} - {sigma_min}) * {x_lado} / (3 * ({lado} / 2 - {self.e_d}))")
                        texto_pressao_solo_3.grid(row=2, column=0, sticky="w")
                        texto_pressao_solo_4 = ttk.Label(tela_pressao, text=f"p_1A = {p_1lado} {self.unidades["tensão"]}")
                        texto_pressao_solo_4.grid(row=3, column=0, sticky="w")

                    texto_pressao_solo_5 = ttk.Label(tela_pressao, text="p_1 = p_1A * x_A")
                    texto_pressao_solo_5.grid(row=4, column=0, sticky="w")
                    texto_pressao_solo_6 = ttk.Label(tela_pressao, text=f"p_1 = {p_1lado} * {x_lado}")
                    texto_pressao_solo_6.grid(row=5, column=0, sticky="w")
                    texto_pressao_solo_7 = ttk.Label(tela_pressao, text=f"p_1 = {p_1} {self.unidades["carga"]}/{self.unidades["comprimento"]}")
                    texto_pressao_solo_7.grid(row=6, column=0, sticky="w")

                    texto_pressao_solo_8 = ttk.Label(tela_pressao, text="p_2 = (σ_max - p_1A) * x_A / 2")
                    texto_pressao_solo_8.grid(row=4, column=1, sticky="w")
                    texto_pressao_solo_9 = ttk.Label(tela_pressao, text=f"p_2 = ({sigma_max} - {p_1lado}) * {x_lado} / 2")
                    texto_pressao_solo_9.grid(row=5, column=1, sticky="w")
                    texto_pressao_solo_10 = ttk.Label(tela_pressao, text=f"p_2 = {p_2} {self.unidades["carga"]}/{self.unidades["comprimento"]}")
                    texto_pressao_solo_10.grid(row=6, column=1, sticky="w")
                    ###########################
                    texto_pressao_solo_11 = ttk.Label(tela_momento, text="Cálculo dos momentos fletores nas seções de referência S1A e S1B")
                    texto_pressao_solo_11.grid(row=0, column=0, sticky="w")
                    texto_pressao_solo_11 = ttk.Label(tela_momento, text="M_1Ad = (p_1 * x_A / 2 + p_2 * x_A * 2 / 3) * B")
                    texto_pressao_solo_11.grid(row=1, column=0, sticky="w")
                    texto_pressao_solo_12 = ttk.Label(tela_momento, text=f"M_1Ad = ({p_1} * {x_lado} / 2 + {p_2} * {x_lado} * 2 / 3) * {outro_lado}")
                    texto_pressao_solo_12.grid(row=2, column=0, sticky="w")
                    texto_pressao_solo_13 = ttk.Label(tela_momento, text=f"M_1Ad = {self.M_1Ad} {self.unidades["momento"]}")
                    texto_pressao_solo_13.grid(row=3, column=0, sticky="w")

                    texto_pressao_solo_14 = ttk.Label(tela_pressao, text="p_med = (σ_max + σ_min) / 2")
                    texto_pressao_solo_14.grid(row=7, column=0, sticky="w")
                    texto_pressao_solo_15 = ttk.Label(tela_pressao, text=f"p_med = ({sigma_max} + {sigma_min}) / 2")
                    texto_pressao_solo_15.grid(row=8, column=0, sticky="w")
                    texto_pressao_solo_16 = ttk.Label(tela_pressao, text=f"p_med = {p_med}")
                    texto_pressao_solo_16.grid(row=9, column=0, sticky="w")

                    texto_pressao_solo_17 = ttk.Label(tela_momento, text="M_1Bd = p_med * x_B^2 * A / 2")
                    texto_pressao_solo_17.grid(row=1, column=1, sticky="w")
                    texto_pressao_solo_18 = ttk.Label(tela_momento, text=f"M_1Bd = {p_med} * {x_outro}^2 * {lado} / 2")
                    texto_pressao_solo_18.grid(row=2, column=1, sticky="w")
                    texto_pressao_solo_19 = ttk.Label(tela_momento, text=f"M_1Bd = {self.M_1Bd} {self.unidades["momento"]}")
                    texto_pressao_solo_19.grid(row=3, column=1, sticky="w")

                elif self.M_b != 0:
                    texto_distancia_1 = ttk.Label(tela_distancia, text="Distâncias das seções de referência S1 às extremidades da sapata")
                    texto_distancia_1.grid(row=0, column=0, columnspan=3, sticky="w")
                    texto_distancia_2 = ttk.Label(tela_distancia, text=f"x_A = c_a + 0.15 * a_p")
                    texto_distancia_2.grid(row=1, column=0, sticky="w")
                    texto_distancia_3 = ttk.Label(tela_distancia, text=f"x_A = {self.c_a} + 0.15 * {self.a_p}")
                    texto_distancia_3.grid(row=2, column=0, sticky="w")
                    texto_distancia_4 = ttk.Label(tela_distancia, text=f"x_A = {x_outro} {self.unidades["comprimento"]}")
                    texto_distancia_4.grid(row=3, column=0, sticky="w")
                    texto_distancia_5 = ttk.Label(tela_distancia, text=f"x_B = c_b + 0.15 * b_p")
                    texto_distancia_5.grid(row=1, column=1, sticky="w")
                    texto_distancia_6 = ttk.Label(tela_distancia, text=f"x_B = {self.c_b} + 0.15 * {self.b_p}")
                    texto_distancia_6.grid(row=2, column=1, sticky="w")
                    texto_distancia_7 = ttk.Label(tela_distancia, text=f"x_B = {x_lado} {self.unidades["comprimento"]}")
                    texto_distancia_7.grid(row=3, column=1, sticky="w")
                    if self.e_d <= lim_nucleo_inercia:
                        texto_pressao_solo_2 = ttk.Label(tela_pressao, text="p_1B = σ_max - (σ_max - σ_min) * x_B / B")
                        texto_pressao_solo_2.grid(row=1, column=0, sticky="w")
                        texto_pressao_solo_3 = ttk.Label(tela_pressao, text=f"p_1B = {sigma_max} - ({sigma_max} - {sigma_min}) * {x_lado} / {lado}")
                        texto_pressao_solo_3.grid(row=2, column=0, sticky="w")
                        texto_pressao_solo_4 = ttk.Label(tela_pressao, text=f"p_1B = {p_1lado} {self.unidades["tensão"]}")
                        texto_pressao_solo_4.grid(row=3, column=0, sticky="w")
                    else:
                        texto_pressao_solo_2 = ttk.Label(tela_pressao, text="p_1B = σ_max - (σ_max - σ_min) * x_B / (3 * (B / 2 - e_d))")
                        texto_pressao_solo_2.grid(row=1, column=0, sticky="w")
                        texto_pressao_solo_3 = ttk.Label(tela_pressao, text=f"p_1B = {sigma_max} - ({sigma_max} - {sigma_min}) * {x_lado} / (3 * ({lado} / 2 - {self.e_d}))")
                        texto_pressao_solo_3.grid(row=2, column=0, sticky="w")
                        texto_pressao_solo_4 = ttk.Label(tela_pressao, text=f"p_1B = {p_1lado} {self.unidades["tensão"]}")
                        texto_pressao_solo_4.grid(row=3, column=0, sticky="w")

                    texto_pressao_solo_5 = ttk.Label(tela_pressao, text="p_1 = p_1B * x_B")
                    texto_pressao_solo_5.grid(row=4, column=0, sticky="w")
                    texto_pressao_solo_6 = ttk.Label(tela_pressao, text=f"p_1 = {p_1lado} * {x_lado}")
                    texto_pressao_solo_6.grid(row=5, column=0, sticky="w")
                    texto_pressao_solo_7 = ttk.Label(tela_pressao, text=f"p_1 = {p_1} {self.unidades["carga"]}/{self.unidades["comprimento"]}")
                    texto_pressao_solo_7.grid(row=6, column=0, sticky="w")

                    texto_pressao_solo_8 = ttk.Label(tela_pressao, text="p_2 = (σ_max - p_1B) * x_B / 2")
                    texto_pressao_solo_8.grid(row=4, column=1, sticky="w")
                    texto_pressao_solo_9 = ttk.Label(tela_pressao, text=f"p_2 = ({sigma_max} - {p_1lado}) * {x_lado} / 2")
                    texto_pressao_solo_9.grid(row=5, column=1, sticky="w")
                    texto_pressao_solo_10 = ttk.Label(tela_pressao, text=f"p_2 = {p_2} {self.unidades["carga"]}/{self.unidades["comprimento"]}")
                    texto_pressao_solo_10.grid(row=6, column=1, sticky="w")
                    #####################################
                    texto_pressao_solo_11 = ttk.Label(tela_momento, text="Cálculo dos momentos fletores nas seções de referência S1A e S1B")
                    texto_pressao_solo_11.grid(row=0, column=0, sticky="w")
                    texto_pressao_solo_11 = ttk.Label(tela_momento, text="M_1Bd = (p_1 * x_B / 2 + p_2 * x_B * 2 / 3) * A")
                    texto_pressao_solo_11.grid(row=1, column=0, sticky="w")
                    texto_pressao_solo_12 = ttk.Label(tela_momento, text=f"M_1Bd = ({p_1} * {x_lado} / 2 + {p_2} * {x_lado} * 2 / 3) * {outro_lado}")
                    texto_pressao_solo_12.grid(row=2, column=0, sticky="w")
                    texto_pressao_solo_13 = ttk.Label(tela_momento, text=f"M_1Bd = {self.M_1Bd} {self.unidades["momento"]}")
                    texto_pressao_solo_13.grid(row=3, column=0, sticky="w")

                    texto_pressao_solo_14 = ttk.Label(tela_pressao, text="p_med = (σ_max + σ_min) / 2")
                    texto_pressao_solo_14.grid(row=7, column=0, sticky="w")
                    texto_pressao_solo_15 = ttk.Label(tela_pressao, text=f"p_med = ({sigma_max} + {sigma_min}) / 2")
                    texto_pressao_solo_15.grid(row=8, column=0, sticky="w")
                    texto_pressao_solo_16 = ttk.Label(tela_pressao, text=f"p_med = {p_med}")
                    texto_pressao_solo_16.grid(row=9, column=0, sticky="w")

                    texto_pressao_solo_17 = ttk.Label(tela_momento, text="M_1Ad = p_med * x_A^2 * B / 2")
                    texto_pressao_solo_17.grid(row=1, column=1, sticky="w")
                    texto_pressao_solo_18 = ttk.Label(tela_momento, text=f"M_1Ad = {p_med} * {x_outro}^2 * {lado} / 2")
                    texto_pressao_solo_18.grid(row=2, column=1, sticky="w")
                    texto_pressao_solo_19 = ttk.Label(tela_momento, text=f"M_1Ad = {self.M_1Ad} {self.unidades["momento"]}")
                    texto_pressao_solo_19.grid(row=3, column=1, sticky="w")


            elif not self.rigidez:
                self.sigma1 = sigma_max
                self.sigma4 = sigma_min

                self.p_d = aprox_valor(max(0.8 * self.sigma1, (self.sigma1 + self.sigma4) / 2))
                self.N_d = aprox_valor(self.p_d * self.S_sap)
                #área por trapézios
                if self.M_d == self.M_a:
                    self.M_1Ad = self.N_d / 4 * (((lado - lado_pilar)/6) * ((2 * outro_lado + outro_pilar)/(outro_lado + outro_pilar)) + lado_pilar/6)
                    self.M_1Bd = self.N_d / 4 * (((outro_lado - outro_pilar)/6) * ((2 * lado + lado_pilar)/(lado + lado_pilar)) + outro_pilar/6)
                else:
                    self.M_1Bd = self.N_d / 4 * (((lado - lado_pilar)/6) * ((2 * outro_lado + outro_pilar)/(outro_lado + outro_pilar)) + lado_pilar/6)
                    self.M_1Ad = self.N_d / 4 * (((outro_lado - outro_pilar)/6) * ((2 * lado + lado_pilar)/(lado + lado_pilar)) + outro_pilar/6)
                self.M_1Bd = aprox_valor(self.M_1Bd)
                self.M_1Ad = aprox_valor(self.M_1Ad)
                self.V_Ad = aprox_valor(self.N_d / 4 * (1 - self.b_p / self.B) * (1 - self.a_p / self.A))
                self.V_Bd = aprox_valor(self.N_d / 4 * (1 - self.b_p / self.B) * (1 - self.a_p / self.A))

                tela_pressao = ttk.Frame(self.tela_momento_uma_excentricidade)
                tela_pressao.pack(expand=True, fill="both")

                separador_8 = ttk.Separator(self.tela_momento_uma_excentricidade, orient="horizontal")
                separador_8.pack(expand=True, fill="x")

                tela_forca = ttk.Frame(self.tela_momento_uma_excentricidade)
                tela_forca.pack(expand=True, fill="both")

                separador_9 = ttk.Separator(self.tela_momento_uma_excentricidade, orient="horizontal")
                separador_9.pack(expand=True, fill="x")

                tela_momento = ttk.Frame(self.tela_momento_uma_excentricidade)
                tela_momento.pack(expand=True, fill="both")

                separador_10 = ttk.Separator(self.tela_momento_uma_excentricidade, orient="horizontal")
                separador_10.pack(expand=True, fill="x")

                tela_cortante = ttk.Frame(self.tela_momento_uma_excentricidade)
                tela_cortante.pack(expand=True, fill="both")


                texto_pressao_solo_1 = ttk.Label(tela_pressao, text="Pressão no solo")
                texto_pressao_solo_1.grid(row=0, column=0, columnspan=2, sticky="w")
                texto_pressao_solo_2 = ttk.Label(tela_pressao, text="p_d ≥ ")
                texto_pressao_solo_2.grid(row=1, column=0, sticky="w")
                texto_pressao_solo_3 = ttk.Label(tela_pressao, text="| 0.8 * σ_max")
                texto_pressao_solo_3.grid(row=1, column=1, sticky="w")
                texto_pressao_solo_4 = ttk.Label(tela_pressao, text="| (σ_max + σ_min) / 2")
                texto_pressao_solo_4.grid(row=2, column=1, sticky="w")
                texto_pressao_solo_5 = ttk.Label(tela_pressao, text="p_d ≥ ")
                texto_pressao_solo_5.grid(row=3, column=0, sticky="w")
                texto_pressao_solo_6 = ttk.Label(tela_pressao, text=f"| 0.8 * {self.sigma1}")
                texto_pressao_solo_6.grid(row=3, column=1, sticky="w")
                texto_pressao_solo_7 = ttk.Label(tela_pressao, text=f"| ({self.sigma1} + {self.sigma4}) / 2")
                texto_pressao_solo_7.grid(row=4, column=1, sticky="w")
                texto_pressao_solo_5 = ttk.Label(tela_pressao, text="p_d ≥ ")
                texto_pressao_solo_5.grid(row=5, column=0, sticky="w")
                texto_pressao_solo_6 = ttk.Label(tela_pressao, text=f"| {0.8 * self.sigma1}")
                texto_pressao_solo_6.grid(row=5, column=1, sticky="w")
                texto_pressao_solo_7 = ttk.Label(tela_pressao, text=f"| {(self.sigma1 + self.sigma4) / 2}")
                texto_pressao_solo_7.grid(row=6, column=1, sticky="w")
                texto_pressao_solo_8 = ttk.Label(tela_pressao, text=f"p_d = {self.p_d} {self.unidades["tensão"]}")
                texto_pressao_solo_8.grid(row=7, column=0, columnspan=2, sticky="w")

                texto_forca_1 = ttk.Label(tela_forca, text="Força normal de cálculo")
                texto_forca_1.grid(row=0, column=0, sticky="w")
                texto_forca_2 = ttk.Label(tela_forca, text="N_d = p_d * S_sap")
                texto_forca_2.grid(row=1, column=0, sticky="w")
                texto_forca_3 = ttk.Label(tela_forca, text=f"N_d = {self.p_d} * {self.S_sap}")
                texto_forca_3.grid(row=2, column=0, sticky="w")
                texto_forca_4 = ttk.Label(tela_forca, text=f"N_d = {self.N_d} {self.unidades["carga"]}")
                texto_forca_4.grid(row=3, column=0, sticky="w")

                if self.M_d == self.M_a:
                    texto_momento_1 = ttk.Label(tela_momento, text="Cálculo dos momentos fletores máximos")
                    texto_momento_1.grid(row=0, column=0, sticky="w")
                    texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = N_d / 4 * (((A - a_p) / 6) * ((2 * B + b_p) / (B + b_p)) + a_p / 6)")
                    texto_momento_1.grid(row=1, column=0, sticky="w")
                    texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = {self.N_d} / 4 * ((({lado} - {lado_pilar}) / 6) * ((2 * {outro_lado} + {outro_pilar}) / ({outro_lado} + {outro_pilar})) + {lado_pilar} / 6)")
                    texto_momento_1.grid(row=2, column=0, sticky="w")
                    texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = {self.M_1Ad} {self.unidades["momento"]}")
                    texto_momento_1.grid(row=3, column=0, sticky="w")

                    texto_momento_1 = ttk.Label(tela_momento, text="M_1Bd = N_d / 4 * (((B - b_p) / 6) * ((2 * A + a_p) / (A + a_p)) + b_p / 6)")
                    texto_momento_1.grid(row=1, column=1, sticky="w")
                    texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Bd = {self.N_d} / 4 * ((({outro_lado} - {outro_pilar}) / 6) * ((2 * {lado} + {lado_pilar}) / ({lado} + {lado_pilar})) + {outro_pilar} / 6)")
                    texto_momento_1.grid(row=2, column=1, sticky="w")
                    texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Bd = {self.M_1Bd} {self.unidades["momento"]}")
                    texto_momento_1.grid(row=3, column=1, sticky="w")

                else:
                    texto_momento_1 = ttk.Label(tela_momento, text="Cálculo dos momentos fletores máximos")
                    texto_momento_1.grid(row=0, column=0, sticky="w")
                    texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = N_d / 4 * (((A - a_p) / 6) * ((2 * B + b_p) / (B + b_p)) + a_p / 6)")
                    texto_momento_1.grid(row=1, column=0, sticky="w")
                    texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = {self.N_d} / 4 * ((({outro_lado} - {outro_pilar}) / 6) * ((2 * {lado} + {lado_pilar}) / ({lado} + {lado_pilar})) + {outro_pilar} / 6)")
                    texto_momento_1.grid(row=2, column=0, sticky="w")
                    texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = {self.M_1Ad} {self.unidades["momento"]}")
                    texto_momento_1.grid(row=3, column=0, sticky="w")

                    texto_momento_1 = ttk.Label(tela_momento, text="M_1Bd = N_d / 4 * (((B - b_p) / 6) * ((2 * A + a_p) / (A + a_p)) + b_p / 6)")
                    texto_momento_1.grid(row=1, column=1, sticky="w")
                    texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Bd = {self.N_d} / 4 * ((({lado} - {lado_pilar}) / 6) * ((2 * {outro_lado} + {outro_pilar}) / ({outro_lado} + {outro_pilar})) + {lado_pilar} / 6)")
                    texto_momento_1.grid(row=2, column=1, sticky="w")
                    texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Bd = {self.M_1Bd} {self.unidades["momento"]}")
                    texto_momento_1.grid(row=3, column=1, sticky="w")

                texto_cortante_1 = ttk.Label(tela_cortante, text="Cálculo dos momentos fletores máximos")
                texto_cortante_1.grid(row=0, column=0, sticky="w")
                texto_cortante_2 = ttk.Label(tela_cortante, text=f"V_Ad = V_Bd = N_d / 4 * (1 - b_p / B) * (1 - a_p / A)")
                texto_cortante_2.grid(row=1, column=0, sticky="w")
                texto_cortante_2 = ttk.Label(tela_cortante, text=f"V_Ad = V_Bd = {self.N_d} / 4 * (1 - {self.b_p} / {self.B}) * (1 - {self.a_p} / {self.A})")
                texto_cortante_2.grid(row=2, column=0, sticky="w")
                texto_cortante_2 = ttk.Label(tela_cortante, text=f"V_Ad = V_Bd = {self.V_Ad} {self.unidades["carga"]}")
                texto_cortante_2.grid(row=3, column=0, sticky="w")

        elif 0.5 > self.c_a / self.h:
            texto_ceb_5 = ttk.Label(tela_ceb, text=f"Não OK!")
            texto_ceb_5.grid(row=4, column=0, sticky="w")
            self.tentativa_area += 1
            self.base()
            self.altura()
            self.momentos_internos_1_excentricidade()

        elif self.c_a / self.h > 2:
            texto_ceb_5 = ttk.Label(tela_ceb, text=f"Não OK!")
            texto_ceb_5.grid(row=4, column=0, sticky="w")
            self.tentativa_altura += 1
            self.base()
            self.altura()
            self.momentos_internos_1_excentricidade()

    def tensoes_na_base(self):
        self.e_a = aprox_valor(self.M_a / self.N_k)
        self.e_b = aprox_valor(self.M_b / self.N_k)
        self.n_a = aprox_valor(self.e_a / self.A)
        self.n_b = aprox_valor(self.e_b / self.B)
        """
        self.verificacao_tensao = self.e_a / self.A + self.e_b / self.B
        if self.verificacao_tensao <= 1/6:
            self.sigma1 = aprox_valor(self.k_maj * self.N_k / self.S_sap * (1 + 6 * self.e_a / self.A + 6 * self.e_b / self.B))
            self.sigma4 = aprox_valor(self.k_maj * self.N_k / self.S_sap * (1 - 6 * self.e_a / self.A - 6 * self.e_b / self.B))
        else:"""
        from Abacos import abaco1    # ABACO 1.81 (BASTOS)
        abaco_dados = abaco1[round(self.n_a,2)][round(self.n_b,2)]
        self.lambda1 = abaco_dados[0]
        self.lambda4 = abaco_dados[1]
        self.lambda5 = abaco_dados[2]
        self.angulo = abaco_dados[3]
        self.zona = abaco_dados[4]
        self.alpha_tensao = aprox_valor(radians(self.angulo))
        self.sigma1 = aprox_valor(self.k_maj * self.N_k / (self.lambda1 * self.S_sap))
        self.sigma1_lim = aprox_valor(4/3 * self.P_adm)
        #aumentar as dimensões da sapata
        while self.sigma1 > self.sigma1_lim:
            self.tentativa_area += 1
            self.base()

            self.e_a = aprox_valor(self.M_a / self.N_k)
            self.e_b = aprox_valor(self.M_b / self.N_k)
            self.n_a = aprox_valor(self.e_a / self.A)
            self.n_b = aprox_valor(self.e_b / self.B)
            abaco_dados = abaco1[round(self.n_a, 2)][round(self.n_b, 2)]
            self.lambda1 = abaco_dados[0]
            self.lambda4 = abaco_dados[1]
            self.lambda5 = abaco_dados[2]
            self.angulo = abaco_dados[3]
            self.zona = abaco_dados[4]
            self.alpha_tensao = aprox_valor(radians(self.angulo))
            self.sigma1 = aprox_valor(self.k_maj * self.N_k / (self.lambda1 * self.S_sap))
            self.sigma1_lim = aprox_valor(4/3 * self.P_adm)
        self.sigma4 = aprox_valor(- self.lambda4 * self.sigma1)
        self.sigma2 = aprox_valor(self.sigma1 - (self.sigma1 - self.sigma4) * sin(self.alpha_tensao) / (sin(self.alpha_tensao) + cos(self.alpha_tensao)))
        self.sigma3 = aprox_valor(self.sigma1 - (self.sigma1 - self.sigma4) * cos(self.alpha_tensao) / (sin(self.alpha_tensao) + cos(self.alpha_tensao)))

        # tela tensões na base
        if self.tela_tensoes_base:
            self.tela_tensoes_base.destroy()
        self.tela_tensoes_base = ttk.Labelframe(self.tela_lateral_scroll.inner, text="Tensões na base", padding=5)
        self.tela_tensoes_base.pack(fill="both", expand=True)

        tela_excentricidades = ttk.Frame(self.tela_tensoes_base)
        tela_excentricidades.pack(fill="both", expand=True)
        texto_excentricidade_1 = ttk.Label(tela_excentricidades, text="Excentricidades da força vertical")
        texto_excentricidade_1.grid(row=0, column=0, sticky="w")
        texto_excentricidade_2 = ttk.Label(tela_excentricidades, text=f"e_a = M_a / N_k")
        texto_excentricidade_2.grid(row=1, column=0, sticky="w")
        texto_excentricidade_3 = ttk.Label(tela_excentricidades, text=f"e_a = {self.M_a} / {self.N_k}")
        texto_excentricidade_3.grid(row=2, column=0, sticky="w")
        texto_excentricidade_4 = ttk.Label(tela_excentricidades, text=f"e_a = {self.e_a} {self.unidades["comprimento"]}")
        texto_excentricidade_4.grid(row=3, column=0, sticky="w")
        texto_excentricidade_5 = ttk.Label(tela_excentricidades, text=f"e_b = M_b / N_k")
        texto_excentricidade_5.grid(row=1, column=1, sticky="w")
        texto_excentricidade_6 = ttk.Label(tela_excentricidades, text=f"e_b = {self.M_b} / {self.N_k}")
        texto_excentricidade_6.grid(row=2, column=1, sticky="w")
        texto_excentricidade_7 = ttk.Label(tela_excentricidades, text=f"e_b = {self.e_b} {self.unidades["comprimento"]}")
        texto_excentricidade_7.grid(row=3, column=1, sticky="w")


        separador_1 = ttk.Separator(self.tela_tensoes_base, orient="horizontal")
        separador_1.pack(fill="x")

        tela_abaco = ttk.Frame(self.tela_tensoes_base)
        tela_abaco.pack(fill="both", expand=True)
        texto_abaco_1 = ttk.Label(tela_abaco, text="Dados do ábaco")
        texto_abaco_1.grid(row=0, column=0, sticky="w")
        texto_abaco_2 = ttk.Label(tela_abaco, text=f"η_a = e_a / A")
        texto_abaco_2.grid(row=1, column=0, sticky="w")
        texto_abaco_3 = ttk.Label(tela_abaco, text=f"η_a = {self.e_a} / {self.A}")
        texto_abaco_3.grid(row=2, column=0, sticky="w")
        texto_abaco_4 = ttk.Label(tela_abaco, text=f"η_a = {self.n_a}")
        texto_abaco_4.grid(row=3, column=0, sticky="w")
        texto_abaco_5 = ttk.Label(tela_abaco, text=f"η_b = e_b / B")
        texto_abaco_5.grid(row=1, column=1, sticky="w")
        texto_abaco_6 = ttk.Label(tela_abaco, text=f"η_b = {self.e_b} / {self.B}")
        texto_abaco_6.grid(row=2, column=1, sticky="w")
        texto_abaco_7 = ttk.Label(tela_abaco, text=f"η_b = {self.n_b}")
        texto_abaco_7.grid(row=3, column=1, sticky="w")
        texto_abaco_8 = ttk.Label(tela_abaco, text=f"Ábaco")
        texto_abaco_8.grid(row=4, column=0, sticky="w")
        texto_abaco_9 = ttk.Label(tela_abaco, text=f"Zona = {self.zona}")
        texto_abaco_9.grid(row=5, column=0, sticky="w")
        texto_abaco_10 = ttk.Label(tela_abaco, text=f"λ1 = {self.lambda1}")
        texto_abaco_10.grid(row=6, column=0, sticky="w")
        texto_abaco_11 = ttk.Label(tela_abaco, text=f"λ4 = {self.lambda4}")
        texto_abaco_11.grid(row=7, column=0, sticky="w")
        texto_abaco_12 = ttk.Label(tela_abaco, text=f"α = {self.angulo}°")
        texto_abaco_12.grid(row=8, column=0, sticky="w")


        separador_2 = ttk.Separator(self.tela_tensoes_base, orient="horizontal")
        separador_2.pack(fill="x")

        tela_tensoes_vertices = ttk.Frame(self.tela_tensoes_base)
        tela_tensoes_vertices.pack(fill="both", expand=True)
        texto_tensoes_vertices_1 = ttk.Label(tela_tensoes_vertices, text="Tensões nos vértices da sapata")
        texto_tensoes_vertices_1.grid(row=0, column=0, sticky="w")
        texto_tensoes_vertices_2 = ttk.Label(tela_tensoes_vertices, text=f"σ1 = k_maj * N_k / (λ1 * S_sap) ≤ 4 / 3 * P_adm")
        texto_tensoes_vertices_2.grid(row=1, column=0, sticky="w")
        texto_tensoes_vertices_3 = ttk.Label(tela_tensoes_vertices, text=f"σ1 = {self.k_maj} * {self.N_k} / ({self.lambda1} * {self.S_sap}) ≤ 4 / 3 * {self.P_adm}")
        texto_tensoes_vertices_3.grid(row=2, column=0, sticky="w")
        texto_tensoes_vertices_4 = ttk.Label(tela_tensoes_vertices, text=f"σ1 = {self.sigma1} {self.unidades["tensão"]} ≤ {self.sigma1_lim} {self.unidades["tensão"]}")
        texto_tensoes_vertices_4.grid(row=3, column=0, sticky="w")

        texto_tensoes_vertices_5 = ttk.Label(tela_tensoes_vertices, text=f"σ4 = λ4 * σ1")
        texto_tensoes_vertices_5.grid(row=1, column=1, sticky="w")
        texto_tensoes_vertices_6 = ttk.Label(tela_tensoes_vertices, text=f"σ4 = {self.lambda4} * {self.sigma1}")
        texto_tensoes_vertices_6.grid(row=2, column=1, sticky="w")
        texto_tensoes_vertices_7 = ttk.Label(tela_tensoes_vertices, text=f"σ4 = {self.sigma4} {self.unidades["tensão"]}")
        texto_tensoes_vertices_7.grid(row=3, column=1, sticky="w")

        if self.rigidez:
            texto_tensoes_vertices_8 = ttk.Label(tela_tensoes_vertices, text=f"σ2 = σ1 - (σ1 - σ4) * sen() / (sen() + cos())")
            texto_tensoes_vertices_8.grid(row=4, column=0, sticky="w")
            texto_tensoes_vertices_9 = ttk.Label(tela_tensoes_vertices, text=f"σ2 = {self.sigma1} - ({self.sigma1} - {self.sigma4}) * sen({self.alpha_tensao}) / (sen({self.alpha_tensao}) + cos({self.alpha_tensao}))")
            texto_tensoes_vertices_9.grid(row=5, column=0, sticky="w")
            texto_tensoes_vertices_10 = ttk.Label(tela_tensoes_vertices, text=f"σ2 = {self.sigma2} {self.unidades["tensão"]}")
            texto_tensoes_vertices_10.grid(row=6, column=0, sticky="w")

            texto_tensoes_vertices_11 = ttk.Label(tela_tensoes_vertices, text=f"σ3 = σ1 - (σ1 - σ4) * cos() / (sen() + cos())")
            texto_tensoes_vertices_11.grid(row=4, column=1, sticky="w")
            texto_tensoes_vertices_12 = ttk.Label(tela_tensoes_vertices, text=f"σ3 = {self.sigma1} - ({self.sigma1} - {self.sigma4}) * cos({self.alpha_tensao}) / (sen({self.alpha_tensao}) + cos({self.alpha_tensao}))")
            texto_tensoes_vertices_12.grid(row=5, column=1, sticky="w")
            texto_tensoes_vertices_13 = ttk.Label(tela_tensoes_vertices, text=f"σ3 = {self.sigma3} {self.unidades["tensão"]}")
            texto_tensoes_vertices_13.grid(row=6, column=1, sticky="w")
        elif not self.rigidez:
            if self.sigma4 < 0:
                self.sigma4 = 0
                texto_tensoes_vertices_8 = ttk.Label(tela_tensoes_vertices, text=f"σ4 = {self.sigma4} {self.unidades["tensão"]}")
                texto_tensoes_vertices_8.grid(row=4, column=1, sticky="w")

    def momentos_internos_2_excentricidade(self):
        #tela de momentos internos 2 excentricidades
        if self.tela_momentos_internos_2_excentricidade:
            self.tela_momentos_internos_2_excentricidade.destroy()
        self.tela_momentos_internos_2_excentricidade = ttk.Labelframe(self.tela_lateral_scroll.inner, text="Momentos fletores internos solicitantes", padding=5)
        self.tela_momentos_internos_2_excentricidade.pack(expand=True, fill="both")

        # pelo CEB-70
        tela_ceb = ttk.Frame(self.tela_momentos_internos_2_excentricidade)
        tela_ceb.pack(expand=True, fill="both")
        texto_ceb_1 = ttk.Label(tela_ceb, text="Limites para aplicação do processo CEB-70")
        texto_ceb_1.grid(row=0, column=0, columnspan=3, sticky="w")
        texto_ceb_2 = ttk.Label(tela_ceb, text="h / 2 ≤ c_a ≤ 2 * h")
        texto_ceb_2.grid(row=1, column=0, sticky="w")
        texto_ceb_3 = ttk.Label(tela_ceb, text=f"{self.h} / 2 ≤ {self.c_a} ≤ 2 * {self.h}")
        texto_ceb_3.grid(row=2, column=0, sticky="w")
        texto_ceb_4 = ttk.Label(tela_ceb, text=f"{self.h / 2} ≤ {self.c_a} ≤ {2 * self.h}")
        texto_ceb_4.grid(row=3, column=0, sticky="w")

        if 0.5 <= self.c_a / self.h <= 2:
            texto_ceb_5 = ttk.Label(tela_ceb, text=f"OK!")
            texto_ceb_5.grid(row=4, column=0, sticky="w")

            separador_1 = ttk.Separator(self.tela_momentos_internos_2_excentricidade, orient="horizontal")
            separador_1.pack(fill="x")

            if self.rigidez:
                #pressão no solo
                self.p_dA = aprox_valor(max(2/3 * self.sigma1, (self.sigma1 + self.sigma2) / 2))
                self.p_dB = aprox_valor(max(2/3 *self.sigma1, (self.sigma1 + self.sigma3) / 2))
                self.p_d = aprox_valor(max(self.p_dA, self.p_dB))

                tela_pressao = ttk.Frame(self.tela_momentos_internos_2_excentricidade)
                tela_pressao.pack(expand=True, fill="both")
                texto_pressao_1 = ttk.Label(tela_pressao, text=f"Pressão no solo")
                texto_pressao_1.grid(row=0, column=0, columnspan=2, sticky="w")

                texto_pressao_2 = ttk.Label(tela_pressao, text=f"p_dA ≥")
                texto_pressao_2.grid(row=1, column=0, sticky="w")
                texto_pressao_3 = ttk.Label(tela_pressao, text=f"| 2 / 3 * σ1")
                texto_pressao_3.grid(row=1, column=1, sticky="w")
                texto_pressao_4 = ttk.Label(tela_pressao, text=f"| (σ1 + σ2) / 2")
                texto_pressao_4.grid(row=2, column=1, sticky="w")

                texto_pressao_5 = ttk.Label(tela_pressao, text=f"p_dA ≥")
                texto_pressao_5.grid(row=3, column=0, sticky="w")
                texto_pressao_6 = ttk.Label(tela_pressao, text=f"| 2 / 3 * {self.sigma1}")
                texto_pressao_6.grid(row=3, column=1, sticky="w")
                texto_pressao_7 = ttk.Label(tela_pressao, text=f"| ({self.sigma1} + {self.sigma2}) / 2")
                texto_pressao_7.grid(row=4, column=1, sticky="w")

                texto_pressao_8 = ttk.Label(tela_pressao, text=f"p_dA ≥")
                texto_pressao_8.grid(row=5, column=0, sticky="w")
                texto_pressao_9 = ttk.Label(tela_pressao, text=f"| {aprox_valor(2 / 3 * self.sigma1)}")
                texto_pressao_9.grid(row=5, column=1, sticky="w")
                texto_pressao_10 = ttk.Label(tela_pressao, text=f"| {aprox_valor((self.sigma1 + self.sigma2) / 2)}")
                texto_pressao_10.grid(row=6, column=1, sticky="w")

                texto_pressao_11 = ttk.Label(tela_pressao, text=f"p_dA = {self.p_dA} {self.unidades["tensão"]}")
                texto_pressao_11.grid(row=7, column=0, columnspan=2, sticky="w")

                texto_pressao_12 = ttk.Label(tela_pressao, text=f"p_dB ≥")
                texto_pressao_12.grid(row=1, column=2, sticky="w")
                texto_pressao_13 = ttk.Label(tela_pressao, text=f"| 2 / 3 * σ1")
                texto_pressao_13.grid(row=1, column=3, sticky="w")
                texto_pressao_14 = ttk.Label(tela_pressao, text=f"| (σ1 + σ3) / 2")
                texto_pressao_14.grid(row=2, column=3, sticky="w")

                texto_pressao_15 = ttk.Label(tela_pressao, text=f"p_dB ≥")
                texto_pressao_15.grid(row=3, column=2, sticky="w")
                texto_pressao_16 = ttk.Label(tela_pressao, text=f"| 2 / 3 * {self.sigma1}")
                texto_pressao_16.grid(row=3, column=3, sticky="w")
                texto_pressao_17 = ttk.Label(tela_pressao, text=f"| ({self.sigma1} + {self.sigma3}) / 2")
                texto_pressao_17.grid(row=4, column=3, sticky="w")

                texto_pressao_18 = ttk.Label(tela_pressao, text=f"p_dB ≥")
                texto_pressao_18.grid(row=5, column=2, sticky="w")
                texto_pressao_19 = ttk.Label(tela_pressao, text=f"| {aprox_valor(2 / 3 * self.sigma1)}")
                texto_pressao_19.grid(row=5, column=3, sticky="w")
                texto_pressao_20 = ttk.Label(tela_pressao, text=f"| {aprox_valor((self.sigma1 + self.sigma3) / 2)}")
                texto_pressao_20.grid(row=6, column=3, sticky="w")

                texto_pressao_21 = ttk.Label(tela_pressao, text=f"p_dB = {self.p_dB} {self.unidades["tensão"]}")
                texto_pressao_21.grid(row=7, column=2, columnspan=2, sticky="w")

                separador_2 = ttk.Separator(self.tela_momentos_internos_2_excentricidade, orient="horizontal")
                separador_2.pack(fill="x")

                #distância da seção de referência S1
                self.x_A = aprox_valor(self.c_a + 0.15 * self.a_p)
                self.x_B = aprox_valor(self.c_b + 0.15 * self.b_p)

                tela_distancia = ttk.Frame(self.tela_momentos_internos_2_excentricidade)
                tela_distancia.pack(expand=True, fill="both")

                texto_distancia_1 = ttk.Label(tela_distancia, text="Distâncias das seções de referência S1 às extremidades da sapata")
                texto_distancia_1.grid(row=0, column=0, columnspan=3, sticky="w")
                texto_distancia_2 = ttk.Label(tela_distancia, text=f"x_A = c_a + 0.15 * a_p")
                texto_distancia_2.grid(row=1, column=0, sticky="w")
                texto_distancia_3 = ttk.Label(tela_distancia, text=f"x_A = {self.c_a} + 0.15 * {self.a_p}")
                texto_distancia_3.grid(row=2, column=0, sticky="w")
                texto_distancia_4 = ttk.Label(tela_distancia, text=f"x_A = {self.x_A} {self.unidades["comprimento"]}")
                texto_distancia_4.grid(row=3, column=0, sticky="w")
                texto_distancia_5 = ttk.Label(tela_distancia, text=f"x_B = c_b + 0.15 * b_p")
                texto_distancia_5.grid(row=1, column=1, sticky="w")
                texto_distancia_6 = ttk.Label(tela_distancia, text=f"x_B = {self.c_b} + 0.15 * {self.b_p}")
                texto_distancia_6.grid(row=2, column=1, sticky="w")
                texto_distancia_7 = ttk.Label(tela_distancia, text=f"x_B = {self.x_B} {self.unidades["comprimento"]}")
                texto_distancia_7.grid(row=3, column=1, sticky="w")

                separador_3 = ttk.Separator(self.tela_momentos_internos_2_excentricidade, orient="horizontal")
                separador_3.pack(fill="x")


                #momento fletor na seção de referência S1
                self.M_1Ad = aprox_valor(self.gama_f * self.p_dA * (self.x_A ** 2) * self.B / 2)
                self.M_1Bd = aprox_valor(self.gama_f * self.p_dB * (self.x_B ** 2) * self.A / 2)

                tela_momento_fletor = ttk.Frame(self.tela_momentos_internos_2_excentricidade)
                tela_momento_fletor.pack(expand=True, fill="both")

                texto_momento_fletor_1 = ttk.Label(tela_momento_fletor, text="Cálculo dos momentos fletores nas seções de referência S1A e S1B")
                texto_momento_fletor_1.grid(row=0, column=0, columnspan=3, sticky="w")
                texto_momento_fletor_2 = ttk.Label(tela_momento_fletor, text=f"M_1Ad = γf * p_dA * (x_A)^ 2 * B / 2")
                texto_momento_fletor_2.grid(row=1, column=0, sticky="w")
                texto_momento_fletor_3 = ttk.Label(tela_momento_fletor, text=f"M_1Ad = {self.gama_f} * {self.p_dA} * ({self.x_A})^ 2 * {self.B} / 2")
                texto_momento_fletor_3.grid(row=2, column=0, sticky="w")
                texto_momento_fletor_4 = ttk.Label(tela_momento_fletor, text=f"M_1Ad = {self.M_1Ad} {self.unidades["momento"]}")
                texto_momento_fletor_4.grid(row=3, column=0, sticky="w")
                texto_momento_fletor_5 = ttk.Label(tela_momento_fletor, text=f"M_1Bd = γf * p_dB * (x_B)^ 2 * B / 2")
                texto_momento_fletor_5.grid(row=1, column=1, sticky="w")
                texto_momento_fletor_6 = ttk.Label(tela_momento_fletor, text=f"M_1Bd = {self.gama_f} * {self.p_dB} * ({self.x_B})^ 2 * {self.A} / 2")
                texto_momento_fletor_6.grid(row=2, column=1, sticky="w")
                texto_momento_fletor_7 = ttk.Label(tela_momento_fletor, text=f"M_1Bd = {self.M_1Bd} {self.unidades["momento"]}")
                texto_momento_fletor_7.grid(row=3, column=1, sticky="w")

            elif not self.rigidez:
                self.p_d = aprox_valor(max(0.8 * self.sigma1, (self.sigma1 + self.sigma4) / 2))
                self.N_d = aprox_valor(self.p_d * self.S_sap)
                lado = self.A
                lado_pilar = self.a_p
                outro_lado = self.B
                outro_pilar = self.b_p

                #área por trapézios
                self.M_1Ad = self.N_d / 4 * (((lado - lado_pilar)/6) * ((2 * outro_lado + outro_pilar)/(outro_lado + outro_pilar)) + lado_pilar/6)
                self.M_1Bd = self.N_d / 4 * (((outro_lado - outro_pilar)/6) * ((2 * lado + lado_pilar)/(lado + lado_pilar)) + outro_pilar/6)
                self.M_1Bd = aprox_valor(self.M_1Bd)
                self.M_1Ad = aprox_valor(self.M_1Ad)

                self.V_Ad = aprox_valor(self.N_d / 4 * (1 - self.b_p / self.B) * (1 - self.a_p / self.A))
                self.V_Bd = aprox_valor(self.N_d / 4 * (1 - self.b_p / self.B) * (1 - self.a_p / self.A))

                tela_pressao = ttk.Frame(self.tela_momento_uma_excentricidade)
                tela_pressao.pack(expand=True, fill="both")

                separador_8 = ttk.Separator(self.tela_momento_uma_excentricidade, orient="horizontal")
                separador_8.pack(expand=True, fill="x")

                tela_forca = ttk.Frame(self.tela_momento_uma_excentricidade)
                tela_forca.pack(expand=True, fill="both")

                separador_9 = ttk.Separator(self.tela_momento_uma_excentricidade, orient="horizontal")
                separador_9.pack(expand=True, fill="x")

                tela_momento = ttk.Frame(self.tela_momento_uma_excentricidade)
                tela_momento.pack(expand=True, fill="both")

                separador_10 = ttk.Separator(self.tela_momento_uma_excentricidade, orient="horizontal")
                separador_10.pack(expand=True, fill="x")

                tela_cortante = ttk.Frame(self.tela_momento_uma_excentricidade)
                tela_cortante.pack(expand=True, fill="both")


                texto_pressao_solo_1 = ttk.Label(tela_pressao, text="Pressão no solo")
                texto_pressao_solo_1.grid(row=0, column=0, columnspan=2, sticky="w")
                texto_pressao_solo_2 = ttk.Label(tela_pressao, text="p_d ≥ ")
                texto_pressao_solo_2.grid(row=1, column=0, sticky="w")
                texto_pressao_solo_3 = ttk.Label(tela_pressao, text="| 0.8 * σ_max")
                texto_pressao_solo_3.grid(row=1, column=1, sticky="w")
                texto_pressao_solo_4 = ttk.Label(tela_pressao, text="| (σ_max + σ_min) / 2")
                texto_pressao_solo_4.grid(row=2, column=1, sticky="w")
                texto_pressao_solo_5 = ttk.Label(tela_pressao, text="p_d ≥ ")
                texto_pressao_solo_5.grid(row=3, column=0, sticky="w")
                texto_pressao_solo_6 = ttk.Label(tela_pressao, text=f"| 0.8 * {self.sigma1}")
                texto_pressao_solo_6.grid(row=3, column=1, sticky="w")
                texto_pressao_solo_7 = ttk.Label(tela_pressao, text=f"| ({self.sigma1} + {self.sigma4}) / 2")
                texto_pressao_solo_7.grid(row=4, column=1, sticky="w")
                texto_pressao_solo_5 = ttk.Label(tela_pressao, text="p_d ≥ ")
                texto_pressao_solo_5.grid(row=5, column=0, sticky="w")
                texto_pressao_solo_6 = ttk.Label(tela_pressao, text=f"| {0.8 * self.sigma1}")
                texto_pressao_solo_6.grid(row=5, column=1, sticky="w")
                texto_pressao_solo_7 = ttk.Label(tela_pressao, text=f"| {(self.sigma1 + self.sigma4) / 2}")
                texto_pressao_solo_7.grid(row=6, column=1, sticky="w")
                texto_pressao_solo_8 = ttk.Label(tela_pressao, text=f"p_d = {self.p_d} {self.unidades["tensão"]}")
                texto_pressao_solo_8.grid(row=7, column=0, columnspan=2, sticky="w")

                texto_forca_1 = ttk.Label(tela_forca, text="Força normal de cálculo")
                texto_forca_1.grid(row=0, column=0, sticky="w")
                texto_forca_2 = ttk.Label(tela_forca, text="N_d = p_d * S_sap")
                texto_forca_2.grid(row=1, column=0, sticky="w")
                texto_forca_3 = ttk.Label(tela_forca, text=f"N_d = {self.p_d} * {self.S_sap}")
                texto_forca_3.grid(row=2, column=0, sticky="w")
                texto_forca_4 = ttk.Label(tela_forca, text=f"N_d = {self.N_d} {self.unidades["carga"]}")
                texto_forca_4.grid(row=3, column=0, sticky="w")

                texto_momento_1 = ttk.Label(tela_momento, text="Cálculo dos momentos fletores máximos")
                texto_momento_1.grid(row=0, column=0, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = N_d / 4 * (((A - a_p) / 6) * ((2 * B + b_p) / (B + b_p)) + a_p / 6)")
                texto_momento_1.grid(row=1, column=0, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = {self.N_d} / 4 * ((({lado} - {lado_pilar}) / 6) * ((2 * {outro_lado} + {outro_pilar}) / ({outro_lado} + {outro_pilar})) + {lado_pilar} / 6)")
                texto_momento_1.grid(row=2, column=0, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = {self.M_1Ad} {self.unidades["momento"]}")
                texto_momento_1.grid(row=3, column=0, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text="M_1Bd = N_d / 4 * (((B - b_p) / 6) * ((2 * A + a_p) / (A + a_p)) + b_p / 6)")
                texto_momento_1.grid(row=1, column=1, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Bd = {self.N_d} / 4 * ((({outro_lado} - {outro_pilar}) / 6) * ((2 * {lado} + {lado_pilar}) / ({lado} + {lado_pilar})) + {outro_pilar} / 6)")
                texto_momento_1.grid(row=2, column=1, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Bd = {self.M_1Bd} {self.unidades["momento"]}")
                texto_momento_1.grid(row=3, column=1, sticky="w")


                texto_cortante_1 = ttk.Label(tela_cortante, text="Cálculo dos momentos fletores máximos")
                texto_cortante_1.grid(row=0, column=0, sticky="w")
                texto_cortante_2 = ttk.Label(tela_cortante, text=f"V_Ad = V_Bd = N_d / 4 * (1 - b_p / B) * (1 - a_p / A)")
                texto_cortante_2.grid(row=1, column=0, sticky="w")
                texto_cortante_2 = ttk.Label(tela_cortante, text=f"V_Ad = V_Bd = {self.N_d} / 4 * (1 - {self.b_p} / {self.B}) * (1 - {self.a_p} / {self.A})")
                texto_cortante_2.grid(row=2, column=0, sticky="w")
                texto_cortante_2 = ttk.Label(tela_cortante, text=f"V_Ad = V_Bd = {self.V_Ad} {self.unidades["carga"]}")
                texto_cortante_2.grid(row=3, column=0, sticky="w")

        elif 0.5 > self.c_a / self.h:
            texto_ceb_5 = ttk.Label(tela_ceb, text=f"Não OK!")
            texto_ceb_5.grid(row=4, column=0, sticky="w")

            self.tentativa_area += 1
            self.base()
            self.tensoes_na_base()
            self.altura()
            self.momentos_internos_2_excentricidade()

        elif self.c_a / self.h > 2:
            texto_ceb_5 = ttk.Label(tela_ceb, text=f"Não OK!")
            texto_ceb_5.grid(row=4, column=0, sticky="w")

            self.tentativa_altura += 1
            self.base()
            self.tensoes_na_base()
            self.altura()
            self.momentos_internos_2_excentricidade()

    def armadura(self):
        # tela momentos internos
        tela_armadura = ttk.Labelframe(self.tela_lateral_scroll.inner, text="Armaduras de flexão", padding=5)
        tela_armadura.pack(expand=True, fill="both")

        # área da armadura
        self.A_sA = aprox_valor(self.M_1Ad / (0.85 * self.d * self.f_yd)) #distribuída ao longo de B
        self.A_sB = aprox_valor(self.M_1Bd / (0.85 * self.d * self.f_yd)) #distribuída ao longo de A

        tela_armadura_area = ttk.Frame(tela_armadura)
        tela_armadura_area.pack(expand=True, fill="both")
        texto_armadura_area_0 = ttk.Label(tela_armadura_area, text="Área de armadura")
        texto_armadura_area_0.grid(row=0, column=0, sticky="w")
        texto_armadura_area_1 = ttk.Label(tela_armadura_area, text="A_sA = M_1Ad / (0.85 * d * f_yd)")
        texto_armadura_area_1.grid(row=1, column=0, sticky="w")
        texto_armadura_area_2 = ttk.Label(tela_armadura_area, text=f"A_sA = {self.M_1Ad} / (0.85 * {self.d} * {self.f_yd})")
        texto_armadura_area_2.grid(row=2, column=0, sticky="w")
        texto_armadura_area_3 = ttk.Label(tela_armadura_area, text=f"A_sA = {self.A_sA} {self.unidades["área"]}")
        texto_armadura_area_3.grid(row=3, column=0, sticky="w")
        texto_armadura_area_4 = ttk.Label(tela_armadura_area, text="A_sB = M_1Bd / (0.85 * d * f_yd)")
        texto_armadura_area_4.grid(row=1, column=1, sticky="w")
        texto_armadura_area_5 = ttk.Label(tela_armadura_area, text=f"A_sB = {self.M_1Bd} / (0.85 * {self.d} * {self.f_yd})")
        texto_armadura_area_5.grid(row=2, column=1, sticky="w")
        texto_armadura_area_6 = ttk.Label(tela_armadura_area, text=f"A_sB = {self.A_sB} {self.unidades["área"]}")
        texto_armadura_area_6.grid(row=3, column=1, sticky="w")

        separador_1 = ttk.Separator(tela_armadura, orient="horizontal")
        separador_1.pack(fill="x")

        # área de armadura por metro de largura
        self.Tx_A = aprox_valor(self.A_sA / ((self.B - 2 * self.cobrimento) / 100))
        self.Tx_B = aprox_valor(self.A_sB / ((self.A - 2 * self.cobrimento) / 100))

        tela_armadura_largura = ttk.Frame(tela_armadura)
        tela_armadura_largura.pack(expand=True, fill="both")
        texto_armadura_barra_0 = ttk.Label(tela_armadura_largura, text="Área de armadura por metro de largura")
        texto_armadura_barra_0.grid(row=0, column=0, sticky="w")
        texto_armadura_barra_1 = ttk.Label(tela_armadura_largura, text="Tx_A = A_sA / (B - 2 * cobrimento)")
        texto_armadura_barra_1.grid(row=1, column=0, sticky="w")
        texto_armadura_barra_2 = ttk.Label(tela_armadura_largura, text=f"Tx_A = {self.A_sA} / ({self.B} - 2 * {self.cobrimento})")
        texto_armadura_barra_2.grid(row=2, column=0, sticky="w")
        texto_armadura_barra_3 = ttk.Label(tela_armadura_largura, text=f"Tx_A = {self.Tx_A} {self.unidades["área"]}/m")
        texto_armadura_barra_3.grid(row=3, column=0, sticky="w")
        texto_armadura_barra_4 = ttk.Label(tela_armadura_largura, text="Tx_B = A_sB / (A - 2 * cobrimento)")
        texto_armadura_barra_4.grid(row=1, column=1, sticky="w")
        texto_armadura_barra_5 = ttk.Label(tela_armadura_largura, text=f"Tx_B = {self.A_sB} / ({self.A} - 2 * {self.cobrimento})")
        texto_armadura_barra_5.grid(row=2, column=1, sticky="w")
        texto_armadura_barra_6 = ttk.Label(tela_armadura_largura, text=f"Tx_B = {self.Tx_B} {self.unidades["área"]}/m")
        texto_armadura_barra_6.grid(row=3, column=1, sticky="w")

        separador_2 = ttk.Separator(tela_armadura, orient="horizontal")
        separador_2.pack(fill="x")

        # número de barras
        area_bitola = ((self.bitola_sapata /10 / 2) ** 2) * pi
        self.barras_A = aprox_valor(self.A_sA / area_bitola)
        self.barras_B = aprox_valor(self.A_sB / area_bitola)

        tela_armadura_barra = ttk.Frame(tela_armadura)
        tela_armadura_barra.pack(expand=True, fill="both")
        texto_armadura_barra_0 = ttk.Label(tela_armadura_barra, text="Número de barras")
        texto_armadura_barra_0.grid(row=0, column=0, sticky="w")
        texto_armadura_barra_1 = ttk.Label(tela_armadura_barra, text="nº barras A = A_sA / (π * (⌀ / 2)^ 2)")
        texto_armadura_barra_1.grid(row=1, column=0, sticky="w")
        texto_armadura_barra_2 = ttk.Label(tela_armadura_barra, text=f"nº barras A = {self.A_sA} / (π * ({self.bitola_sapata / 10} / 2)^ 2)")
        texto_armadura_barra_2.grid(row=2, column=0, sticky="w")
        texto_armadura_barra_3 = ttk.Label(tela_armadura_barra, text=f"nº barras A = {self.barras_A}")
        texto_armadura_barra_3.grid(row=3, column=0, sticky="w")
        texto_armadura_barra_4 = ttk.Label(tela_armadura_barra, text="nº barras B = A_sB / (π * (⌀ / 2)^ 2)")
        texto_armadura_barra_4.grid(row=1, column=1, sticky="w")
        texto_armadura_barra_5 = ttk.Label(tela_armadura_barra, text=f"nº barras B = {self.A_sB} / (π * ({self.bitola_sapata / 10} / 2)^ 2)")
        texto_armadura_barra_5.grid(row=2, column=1, sticky="w")
        texto_armadura_barra_6 = ttk.Label(tela_armadura_barra, text=f"nº barras B = {self.barras_B}")
        texto_armadura_barra_6.grid(row=3, column=1, sticky="w")

        if self.barras_A % 1 > 0:
            self.barras_A = int((self.barras_A // 1) + 1)
        if self.barras_B % 1 > 0:
            self.barras_B = int((self.barras_B // 1) + 1)

        texto_armadura_barra_7 = ttk.Label(tela_armadura_barra, text=f"nº barras A = {self.barras_A}")
        texto_armadura_barra_7.grid(row=4, column=0, sticky="w")
        texto_armadura_barra_8 = ttk.Label(tela_armadura_barra, text=f"nº barras B = {self.barras_B}")
        texto_armadura_barra_8.grid(row=4, column=1, sticky="w")

        separador_3 = ttk.Separator(tela_armadura, orient="horizontal")
        separador_3.pack(fill="x")

        # taxa de armadura
        self.rho_A = aprox_valor(self.barras_A * area_bitola / (100 * self.d))
        self.rho_B = aprox_valor(self.barras_B * area_bitola / (100 * self.d))

        tela_armadura_taxa = ttk.Frame(tela_armadura)
        tela_armadura_taxa.pack(expand=True, fill="both")
        texto_armadura_taxa_0 = ttk.Label(tela_armadura_taxa, text="Taxa de armadura")
        texto_armadura_taxa_0.grid(row=0, column=0, sticky="w")
        texto_armadura_taxa_1 = ttk.Label(tela_armadura_taxa, text="ρ_A = nº barras A * π * (⌀ / 2)^ 2 / (100 * d)")
        texto_armadura_taxa_1.grid(row=1, column=0, sticky="w")
        texto_armadura_taxa_2 = ttk.Label(tela_armadura_taxa, text=f"ρ_A = {self.barras_A} * π * ({self.bitola_sapata / 10} / 2)^ 2 / (100 * {self.d})")
        texto_armadura_taxa_2.grid(row=2, column=0, sticky="w")
        texto_armadura_taxa_3 = ttk.Label(tela_armadura_taxa, text=f"ρ_A = {self.rho_A}")
        texto_armadura_taxa_3.grid(row=3, column=0, sticky="w")
        texto_armadura_taxa_4 = ttk.Label(tela_armadura_taxa, text="ρ_B = nº barras B * π * (⌀ / 2)^ 2 / (100 * d)")
        texto_armadura_taxa_4.grid(row=1, column=1, sticky="w")
        texto_armadura_taxa_5 = ttk.Label(tela_armadura_taxa, text=f"ρ_B = {self.barras_B} * π * ({self.bitola_sapata / 10} / 2)^ 2 / (100 * {self.d})")
        texto_armadura_taxa_5.grid(row=2, column=1, sticky="w")
        texto_armadura_taxa_6 = ttk.Label(tela_armadura_taxa, text=f"ρ_B = {self.rho_B}")
        texto_armadura_taxa_6.grid(row=3, column=1, sticky="w")

        separador_4 = ttk.Separator(tela_armadura, orient="horizontal")
        separador_4.pack(fill="x")

        # espaçamento
        self.s_A = aprox_valor((self.B - 2 * self.cobrimento) / self.barras_A)
        self.s_B = aprox_valor((self.A - 2 * self.cobrimento) / self.barras_B)

        tela_armadura_espacamento = ttk.Frame(tela_armadura)
        tela_armadura_espacamento.pack(expand=True, fill="both")
        texto_armadura_espacamento_0 = ttk.Label(tela_armadura_espacamento, text="Espaçamento")
        texto_armadura_espacamento_0.grid(row=0, column=0, sticky="w")
        texto_armadura_espacamento_1 = ttk.Label(tela_armadura_espacamento, text="s_A = (B - 2 * cobrimento) / nº barras A")
        texto_armadura_espacamento_1.grid(row=1, column=0, sticky="w")
        texto_armadura_espacamento_2 = ttk.Label(tela_armadura_espacamento, text=f"s_A = ({self.B} - 2 * {self.cobrimento}) / {self.barras_A}")
        texto_armadura_espacamento_2.grid(row=2, column=0, sticky="w")
        texto_armadura_espacamento_3 = ttk.Label(tela_armadura_espacamento, text=f"s_A = {self.s_A} {self.unidades["comprimento"]}")
        texto_armadura_espacamento_3.grid(row=3, column=0, sticky="w")
        texto_armadura_espacamento_4 = ttk.Label(tela_armadura_espacamento, text="s_B = (A - 2 * cobrimento) / nº barras B - 1")
        texto_armadura_espacamento_4.grid(row=1, column=1, sticky="w")
        texto_armadura_espacamento_5 = ttk.Label(tela_armadura_espacamento, text=f"s_B = ({self.A} - 2 * {self.cobrimento}) / ({self.barras_B})")
        texto_armadura_espacamento_5.grid(row=2, column=1, sticky="w")
        texto_armadura_espacamento_6 = ttk.Label(tela_armadura_espacamento, text=f"s_B = {self.s_B} {self.unidades["comprimento"]}")
        texto_armadura_espacamento_6.grid(row=3, column=1, sticky="w")

        self.s_A = ((self.s_A // 0.5) + 1) / 2
        self.s_B = ((self.s_B // 0.5) + 1) / 2

        texto_armadura_espacamento_7 = ttk.Label(tela_armadura_espacamento, text=f"s_A = {self.s_A} {self.unidades["comprimento"]}")
        texto_armadura_espacamento_7.grid(row=4, column=0, sticky="w")
        texto_armadura_espacamento_8 = ttk.Label(tela_armadura_espacamento, text=f"s_B = {self.s_B} {self.unidades["comprimento"]}")
        texto_armadura_espacamento_8.grid(row=4, column=1, sticky="w")


        separador_5 = ttk.Separator(tela_armadura, orient="horizontal")
        separador_5.pack(fill="x")

        self.l_b_sap = aprox_valor(self.ancoragem(self.bitola_sapata)/10)
        self.gancho_vert = int((self.h_0 - 2 * (self.cobrimento + self.bitola_sapata/20))//1)
        self.gancho_incl = int((self.l_b_sap - self.gancho_vert)//1 + 1)
        tela_ancoragem = ttk.Frame(tela_armadura)
        tela_ancoragem.pack(expand=True, fill="both")
        texto_comprimento_ancoragem_1 = ttk.Label(tela_ancoragem, text="Comprimento de ancoragem")
        texto_comprimento_ancoragem_1.grid(column=0, row=0, sticky="w")
        texto_comprimento_ancoragem_2 = ttk.Label(tela_ancoragem, text=f"l_b,nec = {self.l_b_sap} {self.unidades["comprimento"]}")
        texto_comprimento_ancoragem_2.grid(column=0, row=1, sticky="w")

    def detalhamento(self):
        if True:
            # =========================
            # TELA DE DETALHAMENTO
            # =========================

            MARGEM = 20
            OFFSET_CORTE = 70

            tela_detalhamento = ttk.Labelframe(
                self.tela_lateral_scroll.inner,
                text="Detalhamento da sapata",
                padding=5
            )
            tela_detalhamento.pack(expand=True, fill="both")

            # =========================
            # CANVAS
            # =========================

            desenho = tkinter.Canvas(
                tela_detalhamento,
                width=self.A + 100,
                height=self.B + 100
            )
            desenho.pack(expand=True, fill="both", anchor="center")

            # =========================
            # GEOMETRIA BASE
            # =========================

            x0 = MARGEM
            y0 = MARGEM

            x1 = x0 + self.A
            y1 = y0 + self.B

            xp0 = x0 + self.A / 2 - self.a_p / 2
            yp0 = y0 + self.B / 2 - self.b_p / 2

            xp1 = x0 + self.A / 2 + self.a_p / 2
            yp1 = y0 + self.B / 2 + self.b_p / 2

            # =========================
            # DESENHO DA SAPATA
            # =========================

            # contorno externo
            desenho.create_rectangle(x0, y0, x1, y1, width=2)

            # pilar
            desenho.create_rectangle(xp0, yp0, xp1, yp1, width=2)

            # diagonais
            desenho.create_line(x0, y0, xp0, yp0)
            desenho.create_line(x0, y1, xp0, yp1)
            desenho.create_line(x1, y0, xp1, yp0)
            desenho.create_line(x1, y1, xp1, yp1)

            # =========================
            # COTAS DA SAPATA
            # =========================

            desenho.create_text(
                x0 + self.A / 2,
                y0,
                anchor="s",
                text=f"{self.A}"
            )

            desenho.create_text(
                x0,
                y0 + self.B / 2,
                angle=90,
                anchor="s",
                text=f"{self.B}"
            )

            desenho.create_text(
                x0 + self.A / 2,
                yp0,
                anchor="s",
                text=f"{self.a_p}"
            )

            desenho.create_text(
                xp0,
                y0 + self.B / 2,
                angle=90,
                anchor="s",
                text=f"{self.b_p}"
            )

            # =========================
            # SETAS DAS ARMADURAS
            # =========================

            desenho.create_line(
                x0 + 5 / 6 * self.A,
                y0,
                x0 + 5 / 6 * self.A,
                y1,
                width=1,
                arrow="both"
            )

            desenho.create_line(
                x0,
                y0 + 1 / 5 * self.B,
                x1,
                y0 + 1 / 5 * self.B,
                width=1,
                arrow="both"
            )

            desenho.create_text(
                x0 + 5 / 6 * self.A - 1,
                y0 + self.B / 2,
                anchor="s",
                angle=90,
                text=f"N1 - {self.barras_A} c/{self.s_A}"
            )

            desenho.create_text(
                x0 + self.A / 2,
                y0 + 1 / 5 * self.B,
                anchor="s",
                text=f"N2 - {self.barras_B} c/{self.s_B}"
            )

            # =========================
            # BARRA A
            # =========================

            angulo_A = radians(self.alfa_inca)

            x1_A = x0 + self.cobrimento + self.gancho_incl * cos(angulo_A)
            y1_A = OFFSET_CORTE + self.B - self.cobrimento - self.gancho_vert - self.gancho_incl * sin(angulo_A)

            x2_A = x0 + self.cobrimento
            y2_A = OFFSET_CORTE + self.B - self.cobrimento - self.gancho_vert

            x3_A = x0 + self.cobrimento
            y3_A = OFFSET_CORTE + self.B - self.cobrimento

            x4_A = x0 + self.A - self.cobrimento
            y4_A = y3_A

            x5_A = x4_A
            y5_A = y2_A

            x6_A = x0 + self.A - self.cobrimento - self.gancho_incl * cos(angulo_A)
            y6_A = y1_A

            comprimento_A = (
                    self.A
                    - self.cobrimento * 2
                    + (self.gancho_vert + self.gancho_incl) * 2
            )

            desenho.create_line(
                (x1_A, y1_A),
                (x2_A, y2_A),
                (x3_A, y3_A),
                (x4_A, y4_A),
                (x5_A, y5_A),
                (x6_A, y6_A),
                width=2
            )

            desenho.create_text(
                x0 + self.A / 2,
                y3_A,
                anchor="n",
                text=(
                    f"{self.barras_A} N1 - "
                    f"Ø {self.bitola_sapata} {self.unidades['bitola']} "
                    f"c/{self.s_A} C = {comprimento_A}"
                )
            )

            desenho.create_text(
                x0 + self.A / 2,
                y3_A,
                anchor="s",
                text=f"{self.A - self.cobrimento * 2}"
            )

            # ganchos verticais
            desenho.create_text(
                x2_A,
                y3_A - self.gancho_vert / 2,
                anchor="s",
                angle=90,
                text=f"{self.gancho_vert}"
            )

            desenho.create_text(
                x4_A,
                y3_A - self.gancho_vert / 2,
                anchor="s",
                angle=270,
                text=f"{self.gancho_vert}"
            )

            # ganchos inclinados
            desenho.create_text(
                x2_A + self.gancho_incl * cos(angulo_A) / 2,
                y2_A - self.gancho_incl * sin(angulo_A) / 2,
                anchor="s",
                angle=self.alfa_inca,
                text=f"{self.gancho_incl}"
            )

            desenho.create_text(
                x4_A - self.gancho_incl * cos(angulo_A) / 2,
                y2_A - self.gancho_incl * sin(angulo_A) / 2,
                anchor="s",
                angle=-self.alfa_inca,
                text=f"{self.gancho_incl}"
            )

            # =========================
            # BARRA B
            # =========================

            angulo_B = radians(90 - self.alfa_incb)

            x1_B = (
                    OFFSET_CORTE
                    + self.A
                    - self.cobrimento
                    - self.gancho_vert
                    - self.gancho_incl * cos(angulo_B)
            )

            y1_B = (
                    y0
                    + self.cobrimento
                    + self.gancho_incl * sin(angulo_B)
            )

            x2_B = OFFSET_CORTE + self.A - self.cobrimento - self.gancho_vert
            y2_B = y0 + self.cobrimento

            x3_B = OFFSET_CORTE + self.A - self.cobrimento
            y3_B = y0 + self.cobrimento

            x4_B = x3_B
            y4_B = y0 + self.B - self.cobrimento

            x5_B = x2_B
            y5_B = y4_B

            x6_B = x1_B

            y6_B = (
                    y0
                    + self.B
                    - self.cobrimento
                    - self.gancho_incl * sin(angulo_B)
            )

            comprimento_B = (
                    self.B
                    - self.cobrimento * 2
                    + (self.gancho_vert + self.gancho_incl) * 2
            )

            desenho.create_line(
                (x1_B, y1_B),
                (x2_B, y2_B),
                (x3_B, y3_B),
                (x4_B, y4_B),
                (x5_B, y5_B),
                (x6_B, y6_B),
                width=2
            )

            desenho.create_text(
                x3_B,
                y0 + self.B / 2,
                anchor="n",
                angle=90,
                text=(
                    f"{self.barras_B} N2 - "
                    f"Ø {self.bitola_sapata} {self.unidades['bitola']} "
                    f"c/{self.s_B} C = {comprimento_B}"
                )
            )

            desenho.create_text(
                x3_B,
                y0 + self.B / 2,
                anchor="s",
                angle=90,
                text=f"{self.B - self.cobrimento * 2}"
            )

            # ganchos verticais
            desenho.create_text(
                x3_B - self.gancho_vert / 2,
                y2_B,
                anchor="s",
                text=f"{self.gancho_vert}"
            )

            desenho.create_text(
                x3_B - self.gancho_vert / 2,
                y4_B,
                anchor="s",
                angle=180,
                text=f"{self.gancho_vert}"
            )

            # ganchos inclinados
            desenho.create_text(
                x2_B - self.gancho_incl * cos(angulo_B) / 2,
                y2_B + self.gancho_incl * sin(angulo_B) / 2,
                anchor="s",
                angle=90 - self.alfa_incb,
                text=f"{self.gancho_incl}"
            )

            desenho.create_text(
                x2_B - self.gancho_incl * cos(angulo_B) / 2,
                y4_B - self.gancho_incl * sin(angulo_B) / 2,
                anchor="s",
                angle=90 + self.alfa_incb,
                text=f"{self.gancho_incl}"
            )

        if False:
            # tela detalhamento
            tela_detalhamento = ttk.Labelframe(self.tela_lateral_scroll.inner, text="Detalhamento da sapata", padding=5)
            tela_detalhamento.pack(expand=True, fill="both")

            #tela de desenho
            desenho = tkinter.Canvas(tela_detalhamento, height=(self.B+100), width=(self.A+100))
            desenho.pack(expand=True, fill="both", anchor="center")

            # área da sapata
            desenho.create_rectangle(20, 20, 20+self.A, 20+self.B, width=2)
            desenho.create_rectangle(20+self.A/2-self.a_p/2, 20+self.B/2-self.b_p/2, 20+self.A/2+self.a_p/2, 20+self.B/2+self.b_p/2, width=2)
            desenho.create_line(20, 20, 20+self.A/2-self.a_p/2, 20+self.B/2-self.b_p/2)
            desenho.create_line(20, 20+self.B, 20+self.A/2-self.a_p/2, 20+self.B/2+self.b_p/2)
            desenho.create_line(20+self.A, 20, 20+self.A/2+self.a_p/2, 20+self.B/2-self.b_p/2)
            desenho.create_line(20+self.A, 20+self.B, 20+self.A/2+self.a_p/2, 20+self.B/2+self.b_p/2)

            #textos das dimensões da sapata
            desenho.create_text(20+self.A/2, 20, anchor="s", text=f"{self.A}")
            desenho.create_text(20, 20+self.B/2, angle=90, anchor="s", text=f"{self.B}")
            desenho.create_text(20+self.A/2, 20+self.B/2-self.b_p/2, anchor="s", text=f"{self.a_p}")
            desenho.create_text(20+self.A/2-self.a_p/2, 20+self.B/2, angle=90, anchor="s", text=f"{self.b_p}")

            #setas e texto na sapata
            desenho.create_line(20+5/6*self.A, 20, 20+5/6*self.A, 20+self.B, width=1, arrow="both")
            desenho.create_line(20, 20+1/5*self.B, 20+self.A, 20+1/5*self.B, width=1, arrow="both")
            desenho.create_text(19+5/6*self.A, 20+self.B/2, anchor="s", text=f"N1 - {self.barras_A} c/{self.s_A}", angle=90)
            desenho.create_text(20+self.A/2, 20+1/5*self.B, anchor="s", text=f"N2 - {self.barras_B} c/{self.s_B}")

            #barras de aço e texto
            x1_barraA = 20+self.cobrimento+self.gancho_incl*cos(radians(self.alfa_inca))
            y1_barraA = 70+self.B-self.cobrimento-self.gancho_vert-self.gancho_incl*sin(radians(self.alfa_inca))
            x2_barraA = 20+self.cobrimento
            y2_barraA = 70+self.B-self.cobrimento-self.gancho_vert
            x3_barraA = 20+self.cobrimento
            y3_barraA = 70+self.B-self.cobrimento

            x4_barraA = 20+self.A-self.cobrimento
            y4_barraA = y3_barraA
            x5_barraA = 20+self.A-self.cobrimento
            y5_barraA = y2_barraA
            x6_barraA = 20+self.A-self.cobrimento-self.gancho_incl*cos(radians(self.alfa_inca))
            y6_barraA = y1_barraA
            C_A = self.A-self.cobrimento*2+(self.gancho_vert+self.gancho_incl)*2
            C_B = self.B-self.cobrimento*2+(self.gancho_vert+self.gancho_incl)*2

            desenho.create_line((x1_barraA,y1_barraA), (x2_barraA,y2_barraA), (x3_barraA,y3_barraA), (x4_barraA,y4_barraA), (x5_barraA,y5_barraA), (x6_barraA,y6_barraA), width=2)
            desenho.create_text(20+self.A/2, y3_barraA, anchor="n",
                                text=f"{self.barras_A} N1 - Ø {self.bitola_sapata} {self.unidades["bitola"]} c/{self.s_A} C = {C_A}")
            desenho.create_text(20+self.A/2, y3_barraA, anchor="s",
                                text=f"{self.A-self.cobrimento*2}")

            desenho.create_text(x2_barraA, y3_barraA-self.gancho_vert/2, anchor="s", angle=90,
                                text=f"{self.gancho_vert}")
            desenho.create_text(x4_barraA, y3_barraA-self.gancho_vert/2, anchor="s", angle=270,
                                text=f"{self.gancho_vert}")

            desenho.create_text(x2_barraA+self.gancho_incl*cos(radians(self.alfa_inca))/2,
                                y2_barraA-self.gancho_incl*sin(radians(self.alfa_inca))/2,
                                anchor="s", angle=self.alfa_inca, text=f"{self.gancho_incl}")

            desenho.create_text(x4_barraA-self.gancho_incl*cos(radians(self.alfa_inca))/2,
                                y2_barraA-self.gancho_incl*sin(radians(self.alfa_inca))/2,
                                anchor="s", angle=-self.alfa_inca, text=f"{self.gancho_incl}")

            x1_barraB = 70+self.A-self.cobrimento-self.gancho_vert-self.gancho_incl*cos(radians(90-self.alfa_incb))
            y1_barraB = 20+self.cobrimento+self.gancho_incl*sin(radians(90-self.alfa_incb))
            x2_barraB = 70+self.A-self.cobrimento-self.gancho_vert
            y2_barraB = 20+self.cobrimento
            x3_barraB = 70+self.A-self.cobrimento
            y3_barraB = 20+self.cobrimento

            x4_barraB = x3_barraB
            y4_barraB = 20+self.B-self.cobrimento
            x5_barraB = x2_barraB
            y5_barraB = 20+self.B-self.cobrimento
            x6_barraB = x1_barraB
            y6_barraB = 20+self.B-self.cobrimento-self.gancho_incl*sin(radians(90-self.alfa_incb))
            desenho.create_line((x1_barraB,y1_barraB), (x2_barraB,y2_barraB), (x3_barraB,y3_barraB), (x4_barraB,y4_barraB), (x5_barraB,y5_barraB), (x6_barraB,y6_barraB), width=2)
            desenho.create_text(x3_barraB, 20+self.B/2, anchor="n", angle=90,
                                text=f"{self.barras_B} N2 - Ø {self.bitola_sapata} {self.unidades["bitola"]} c/{self.s_B} C = {C_B}")
            desenho.create_text(x3_barraB, 20+self.B/2, anchor="s", angle=90,
                                text=f"{self.B - self.cobrimento * 2}")

            desenho.create_text(x3_barraB-self.gancho_vert/2, y2_barraB, anchor="s",
                                text=f"{self.gancho_vert}")
            desenho.create_text(x3_barraB-self.gancho_vert/2, y4_barraB, anchor="s", angle=180,
                                text=f"{self.gancho_vert}")

            desenho.create_text(x2_barraB - self.gancho_incl * cos(radians(90 - self.alfa_incb)) / 2,
                                y2_barraB + self.gancho_incl * sin(radians(90 - self.alfa_incb)) / 2,
                                anchor="s", angle=90 - self.alfa_incb, text=f"{self.gancho_incl}")

            desenho.create_text(x2_barraB - self.gancho_incl * cos(radians(90 - self.alfa_incb)) / 2,
                                y4_barraB - self.gancho_incl * sin(radians(90 - self.alfa_incb)) / 2,
                                anchor="s", angle=(90 + self.alfa_incb), text=f"{self.gancho_incl}")

    def diagonal_comprimida(self):
        # tela diagonal comprimida
        tela_diagonal_comprimida = ttk.Labelframe(self.tela_lateral_scroll.inner, text=f"Verificação da punção", padding=5)
        tela_diagonal_comprimida.pack(expand=True, fill="both")

        # superfície crítica C'
        tela_C_linha = ttk.Labelframe(tela_diagonal_comprimida, text=f"Verificação da superfície crítica C'", padding=5)
        tela_C_linha.pack(expand=True, fill="both")
        tela_C_linha.columnconfigure(2, weight=1)

        #distância a*
        texto_dist_a_1 = ttk.Label(tela_C_linha, text=f"Distância a'")
        texto_dist_a_1.grid(row=0, column=0, columnspan=3, sticky="w")

        a_ast = 2 * self.d
        if a_ast > self.c_a:
            a_ast = self.c_a
        if a_ast > self.c_b:
            a_ast = self.c_b

        texto_dist_a_2 = ttk.Label(tela_C_linha, text=f"a' = c_a ≤ 2 * d")
        texto_dist_a_2.grid(row=1, column=0, sticky="w")
        texto_dist_a_3 = ttk.Label(tela_C_linha, text=f"a' = {self.c_a} ≤ 2 * {self.d}")
        texto_dist_a_3.grid(row=2, column=0, sticky="w")

        texto_dist_a_4 = ttk.Label(tela_C_linha, text=f"a' = c_b ≤ 2 * d")
        texto_dist_a_4.grid(row=1, column=1, sticky="w")
        texto_dist_a_5 = ttk.Label(tela_C_linha, text=f"a' = {self.c_b} ≤ 2 * {self.d}")
        texto_dist_a_5.grid(row=2, column=1, sticky="w")

        texto_dist_a_7 = ttk.Label(tela_C_linha, text=f"a' = {a_ast} {self.unidades["comprimento"]}")
        texto_dist_a_7.grid(row=4, column=0, sticky="w")

        separador_1 = ttk.Separator(tela_C_linha, orient="horizontal")
        separador_1.grid(row=5, column=0, columnspan=3, sticky="ew")


        #Área limitada pelo contorno C’
        texto_area_lim_1 = ttk.Label(tela_C_linha, text=f"Área limitada pelo contorno C'")
        texto_area_lim_1.grid(row=6, column=0, columnspan=3, sticky="w")

        A_Clinha = aprox_valor(self.a_p * self.b_p + 2 * self.a_p * a_ast + 2 * self.b_p * a_ast + pi * a_ast ** 2)

        texto_area_lim_2 = ttk.Label(tela_C_linha, text=f"A_cont = a_p * b_p + 2 * a_p * a' + 2 * b_p * a' + pi * (a')^ 2")
        texto_area_lim_2.grid(row=7, column=0, columnspan=3, sticky="w")
        texto_area_lim_3 = ttk.Label(tela_C_linha, text=f"A_cont = {self.a_p} * {self.b_p} + 2 * {self.a_p} * {a_ast} + 2 * {self.b_p} * {a_ast} + pi * ({a_ast})^ 2")
        texto_area_lim_3.grid(row=8, column=0, columnspan=3, sticky="w")
        texto_area_lim_4 = ttk.Label(tela_C_linha, text=f"A_cont = {A_Clinha} {self.unidades["área"]}")
        texto_area_lim_4.grid(row=9, column=0, columnspan=3, sticky="w")

        separador_2 = ttk.Separator(tela_C_linha, orient="horizontal")
        separador_2.grid(row=10, column=0, columnspan=3, sticky="ew")


        #Força sobre a sapata reduzida da reação do solo
        texto_forca_red_1 = ttk.Label(tela_C_linha, text=f"Força de punção reduzida da reação do solo")
        texto_forca_red_1.grid(row=11, column=0, columnspan=3, sticky="w")

        delta_F_Sd = aprox_valor(self.p_d * A_Clinha)
        self.F_Sd = aprox_valor(self.gama_f * self.N_k)
        F_Sd_red = aprox_valor(self.F_Sd - delta_F_Sd)

        texto_forca_red_2 = ttk.Label(tela_C_linha, text=f"F_Sd,red = γf * N_k - p_d * A_cont")
        texto_forca_red_2.grid(row=12, column=0, columnspan=3, sticky="w")
        texto_forca_red_3 = ttk.Label(tela_C_linha, text=f"F_Sd,red = {self.gama_f} * {self.N_k} - {self.p_d} * {A_Clinha}")
        texto_forca_red_3.grid(row=13, column=0, columnspan=3, sticky="w")
        texto_forca_red_4 = ttk.Label(tela_C_linha, text=f"F_Sd,red = {F_Sd_red} {self.unidades["carga"]}")
        texto_forca_red_4.grid(row=14, column=0, columnspan=3, sticky="w")

        separador_3 = ttk.Separator(tela_C_linha, orient="horizontal")
        separador_3.grid(row=15, column=0, columnspan=3, sticky="ew")


        #perimetro e altura útil
        texto_perimetro_1 = ttk.Label(tela_C_linha, text=f"Perímetro do contorno C’")
        texto_perimetro_1.grid(row=16, column=0, columnspan=3, sticky="w")

        self.u = aprox_valor(2 * (self.a_p + self.b_p) + 2 * pi * a_ast)

        texto_perimetro_2 = ttk.Label(tela_C_linha, text=f"u' = 2 * a_p + 2 * b_p + 2 * π * a'")
        texto_perimetro_2.grid(row=17, column=0, columnspan=3, sticky="w")
        texto_perimetro_3 = ttk.Label(tela_C_linha, text=f"u' = 2 * {self.a_p} + 2 * {self.b_p} + 2 * π * {a_ast}")
        texto_perimetro_3.grid(row=18, column=0, columnspan=3, sticky="w")
        texto_perimetro_4 = ttk.Label(tela_C_linha, text=f"u' = {self.u} {self.unidades["comprimento"]}")
        texto_perimetro_4.grid(row=19, column=0, columnspan=3, sticky="w")

        separador_4 = ttk.Separator(tela_C_linha, orient="horizontal")
        separador_4.grid(row=20, column=0, columnspan=3, sticky="ew")

        texto_altura_util_1 = ttk.Label(tela_C_linha, text=f"Altura útil ao longo do contorno C’")
        texto_altura_util_1.grid(row=21, column=0, columnspan=3, sticky="w")

        d_C = aprox_valor(((self.d - (self.h - self.h_0) * a_ast / self.c_a) + (self.d - (self.h - self.h_0) * a_ast / self.c_b)) / 2)

        texto_altura_util_2 = ttk.Label(tela_C_linha, text=f"d' = (d_a + d_b) / 2")
        texto_altura_util_2.grid(row=22, column=0, columnspan=3, sticky="w")
        texto_altura_util_3 = ttk.Label(tela_C_linha, text=f"d' = ((d - (h - h_0) * a' / c_a) + (d - (h - h_0) * a' / c_b)) / 2")
        texto_altura_util_3.grid(row=23, column=0, columnspan=3, sticky="w")
        texto_altura_util_4 = ttk.Label(tela_C_linha, text=f"d' = (({self.d} - ({self.h} - {self.h_0}) * {a_ast} / {self.c_a}) + ({self.d} - ({self.h} - {self.h_0}) * {a_ast} / {self.c_b})) / 2")
        texto_altura_util_4.grid(row=24, column=0, columnspan=3, sticky="w")
        texto_altura_util_5 = ttk.Label(tela_C_linha, text=f"d' = {d_C} {self.unidades["comprimento"]}")
        texto_altura_util_5.grid(row=25, column=0, columnspan=3, sticky="w")

        separador_5 = ttk.Separator(tela_C_linha, orient="horizontal")
        separador_5.grid(row=26, column=0, columnspan=3, sticky="ew")


        #Tensão de cisalhamento atuante
        if self.M_a == 0 and self.M_b == 0:
            self.tau_Sd1 = aprox_valor(F_Sd_red / (self.u * d_C))
            texto_tensao_atuante_1 = ttk.Label(tela_C_linha, text=f"Tensão de cisalhamento atuante")
            texto_tensao_atuante_1.grid(row=27, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_2 = ttk.Label(tela_C_linha, text=f"τ_Sd = F_Sd,red / (u' * d')")
            texto_tensao_atuante_2.grid(row=28, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_3 = ttk.Label(tela_C_linha, text=f"τ_Sd = {F_Sd_red} / ({self.u} * {d_C})")
            texto_tensao_atuante_3.grid(row=29, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_4 = ttk.Label(tela_C_linha, text=f"τ_Sd = {self.tau_Sd1} {self.unidades["tensão"]}")
            texto_tensao_atuante_4.grid(row=30, column=0, columnspan=3, sticky="w")

        if self.M_a != 0:
            C_1 = self.a_p
            C_2 = self.b_p
            if C_1/C_2 <= 0.5:
                KA = 0.45
            elif C_1/C_2 <= 1.0:
                KA = 0.6
            elif C_1/C_2 <= 2.0:
                KA = 0.7
            else:
                KA = 0.8
            W_p = aprox_valor((C_1**2) / 2 + C_1*C_2 + 4*C_2*d_C + 16*(d_C**2) + 2*pi*d_C*C_1)
            self.tau_Sd1A = aprox_valor(F_Sd_red / (self.u * d_C) + KA * self.gama_f * self.M_a / (W_p * d_C))

            texto_tensao_atuante_1 = ttk.Label(tela_C_linha, text=f"Tensão de cisalhamento atuante c/ momento fletor M_a")
            texto_tensao_atuante_1.grid(row=27, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_2 = ttk.Label(tela_C_linha, text=f"C1 = a_p")
            texto_tensao_atuante_2.grid(row=28, column=0, sticky="w")
            texto_tensao_atuante_3 = ttk.Label(tela_C_linha, text=f"C1 = {self.a_p} {self.unidades["comprimento"]}")
            texto_tensao_atuante_3.grid(row=29, column=0,  sticky="w")

            texto_tensao_atuante_4 = ttk.Label(tela_C_linha, text=f"C2 = b_p")
            texto_tensao_atuante_4.grid(row=28, column=1, sticky="w")
            texto_tensao_atuante_5 = ttk.Label(tela_C_linha, text=f"C2 = {self.b_p} {self.unidades["comprimento"]}")
            texto_tensao_atuante_5.grid(row=29, column=1, sticky="w")

            texto_tensao_atuante_6 = ttk.Label(tela_C_linha, text=f"C1 / C2 = {C_1} / {C_2}")
            texto_tensao_atuante_6.grid(row=30, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_7 = ttk.Label(tela_C_linha, text=f"C1 / C2 = {aprox_valor(C_1/C_2)} → K = {KA}")
            texto_tensao_atuante_7.grid(row=31, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_8 = ttk.Label(tela_C_linha, text=f"")
            texto_tensao_atuante_8.grid(row=32, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_9 = ttk.Label(tela_C_linha, text=f"W_p = (C1)^ 2 / 2 + C1 * C2 + 4 * C2 * d' + 16 * (d')^ 2 + 2 * π * d' * C1")
            texto_tensao_atuante_9.grid(row=33, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_10 = ttk.Label(tela_C_linha, text=f"W_p = ({C_1})^ 2) / 2 + {C_1} * {C_2} + 4 * {C_2} * {d_C} + 16 * ({d_C}^ 2) + 2 * π * {d_C} * {C_1}")
            texto_tensao_atuante_10.grid(row=34, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_11 = ttk.Label(tela_C_linha, text=f"W_p = {W_p} {self.unidades["área"]}")
            texto_tensao_atuante_11.grid(row=35, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_12 = ttk.Label(tela_C_linha, text=f"")
            texto_tensao_atuante_12.grid(row=36, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_13 = ttk.Label(tela_C_linha, text=f"τ_SdA = F_Sd,red / (u' * d') + K * γf * M_a / (W_p * d')")
            texto_tensao_atuante_13.grid(row=37, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_14 = ttk.Label(tela_C_linha, text=f"τ_SdA = {F_Sd_red} / ({self.u} * {d_C}) + {KA} * {self.gama_f} * {self.M_a} / ({W_p} * {d_C})")
            texto_tensao_atuante_14.grid(row=38, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_15 = ttk.Label(tela_C_linha, text=f"τ_SdA = {self.tau_Sd1A} {self.unidades["tensão"]}")
            texto_tensao_atuante_15.grid(row=39, column=0, columnspan=3, sticky="w")

        if self.M_b != 0:
            C_1 = self.b_p
            C_2 = self.a_p
            if C_1/C_2 <= 0.5:
                KB = 0.45
            elif C_1/C_2 <= 1.0:
                KB = 0.6
            elif C_1/C_2 <= 2.0:
                KB = 0.7
            else:
                KB = 0.8
            W_p = aprox_valor((C_1**2) / 2 + C_1*C_2 + 4*C_2*d_C + 16*(d_C**2) + 2*pi*d_C*C_1)
            self.tau_Sd1B = aprox_valor(F_Sd_red / (self.u * d_C) + KB * self.gama_f * self.M_b / (W_p * d_C))

            texto_tensao_atuante_16 = ttk.Label(tela_C_linha, text=f"Tensão de cisalhamento atuante c/ momento fletor M_b")
            texto_tensao_atuante_16.grid(row=27, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_17 = ttk.Label(tela_C_linha, text=f"C1 = b_p")
            texto_tensao_atuante_17.grid(row=28, column=0, sticky="w")
            texto_tensao_atuante_18 = ttk.Label(tela_C_linha, text=f"C1 = {self.b_p} {self.unidades["comprimento"]}")
            texto_tensao_atuante_18.grid(row=29, column=0, sticky="w")

            texto_tensao_atuante_19 = ttk.Label(tela_C_linha, text=f"C2 = a_p")
            texto_tensao_atuante_19.grid(row=28, column=1, sticky="w")
            texto_tensao_atuante_20 = ttk.Label(tela_C_linha, text=f"C2 = {self.a_p} {self.unidades["comprimento"]}")
            texto_tensao_atuante_20.grid(row=29, column=1, sticky="w")

            texto_tensao_atuante_21 = ttk.Label(tela_C_linha, text=f"C1 / C2 = {C_1} / {C_2}")
            texto_tensao_atuante_21.grid(row=30, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_22 = ttk.Label(tela_C_linha, text=f"C1 / C2 = {aprox_valor(C_1/C_2)} → K = {KB}")
            texto_tensao_atuante_22.grid(row=31, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_23 = ttk.Label(tela_C_linha, text=f"")
            texto_tensao_atuante_23.grid(row=32, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_24 = ttk.Label(tela_C_linha, text=f"W_p = (C1)^ 2 / 2 + C1 * C2 + 4 * C2 * d' + 16 * (d')^ 2 + 2 * π * d' * C1")
            texto_tensao_atuante_24.grid(row=33, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_25 = ttk.Label(tela_C_linha, text=f"W_p = ({C_1})^ 2) / 2 + {C_1} * {C_2} + 4 * {C_2} * {d_C} + 16 * ({d_C}^ 2) + 2 * π * {d_C} * {C_1}")
            texto_tensao_atuante_25.grid(row=34, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_26 = ttk.Label(tela_C_linha, text=f"W_p = {W_p} {self.unidades["área"]}")
            texto_tensao_atuante_26.grid(row=35, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_27 = ttk.Label(tela_C_linha, text=f"")
            texto_tensao_atuante_27.grid(row=36, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_28 = ttk.Label(tela_C_linha, text=f"τ_SdA = F_Sd,red / (u' * d') + K * γf * M_b / (W_p * d')")
            texto_tensao_atuante_28.grid(row=37, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_29 = ttk.Label(tela_C_linha, text=f"τ_SdA = {F_Sd_red} / ({self.u} * {d_C}) + {KB} * {self.gama_f} * {self.M_b} / ({W_p} * {d_C})")
            texto_tensao_atuante_29.grid(row=38, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_30 = ttk.Label(tela_C_linha, text=f"τ_SdA = {self.tau_Sd1A} {self.unidades["tensão"]}")
            texto_tensao_atuante_30.grid(row=39, column=0, columnspan=3, sticky="w")

        separador_6 = ttk.Separator(tela_C_linha, orient="horizontal")
        separador_6.grid(row=40, column=0, columnspan=3, sticky="ew")


        #Tensão de cisalhamento resistente
        #taxa geométrica de armadura de flexão aderente
        rho = min(aprox_valor((self.rho_A * self.rho_B)**0.5), 0.02)

        texto_taxa_1 = ttk.Label(tela_C_linha, text=f"Taxa geométrica de armadura de flexão aderente")
        texto_taxa_1.grid(row=41, column=0, columnspan=3, sticky="w")

        texto_taxa_2 = ttk.Label(tela_C_linha, text=f"ρ = (ρ_A * ρ_B)^ 0.5 ≤ 0.02")
        texto_taxa_2.grid(row=42, column=0, columnspan=3, sticky="w")
        texto_taxa_3 = ttk.Label(tela_C_linha, text=f"ρ = ({self.rho_A} * {self.rho_B})^ 0.5 ≤ 0.02")
        texto_taxa_3.grid(row=43, column=0, columnspan=3, sticky="w")
        texto_taxa_4 = ttk.Label(tela_C_linha, text=f"ρ = {rho}")
        texto_taxa_4.grid(row=44, column=0, columnspan=3, sticky="w")

        separador_7 = ttk.Separator(tela_C_linha, orient="horizontal")
        separador_7.grid(row=45, column=0, columnspan=3, sticky="ew")


        #coeficiente de escala para punção
        k_e = min(aprox_valor(1 + (20/d_C)**0.5), 2)

        texto_escala_puncao_1 = ttk.Label(tela_C_linha, text=f"Coeficiente de escala para punção")
        texto_escala_puncao_1.grid(row=46, column=0, columnspan=3, sticky="w")

        texto_escala_puncao_2 = ttk.Label(tela_C_linha, text=f"k_e = 1 + (20 / d')^ 0.5 ≤ 2.0")
        texto_escala_puncao_2.grid(row=47, column=0, columnspan=3, sticky="w")
        texto_escala_puncao_3 = ttk.Label(tela_C_linha, text=f"k_e = 1 + (20 / {d_C})^ 0.5 ≤ 2.0")
        texto_escala_puncao_3.grid(row=48, column=0, columnspan=3, sticky="w")
        texto_escala_puncao_4 = ttk.Label(tela_C_linha, text=f"k_e = {k_e}")
        texto_escala_puncao_4.grid(row=49, column=0, columnspan=3, sticky="w")

        separador_8 = ttk.Separator(tela_C_linha, orient="horizontal")
        separador_8.grid(row=50, column=0, columnspan=3, sticky="ew")

        #resistencia de cálculo do concreto à compressão para regiões não fissuradas
        f_cd2 = aprox_valor(0.6 * (1 - self.concreto / 250) * self.concreto / (10 * self.gama_c))

        texto_tensao_compressao_1 = ttk.Label(tela_C_linha, text=f"Resistência de cálculo do concreto à compressão para regiões não fissuradas")
        texto_tensao_compressao_1.grid(row=51, column=0, columnspan=3, sticky="w")

        texto_tensao_compressao_2 = ttk.Label(tela_C_linha, text=f"f_cd2 = 0.6 * (1 - f_ck / 250) * f_ck / (10 * γc)")
        texto_tensao_compressao_2.grid(row=52, column=0, columnspan=3, sticky="w")
        texto_tensao_compressao_3 = ttk.Label(tela_C_linha, text=f"f_cd2 = 0.6 * (1 - {self.concreto} / 250) * {self.concreto} / (10 * {self.gama_c})")
        texto_tensao_compressao_3.grid(row=53, column=0, columnspan=3, sticky="w")
        texto_tensao_compressao_4 = ttk.Label(tela_C_linha, text=f"f_cd2 = {f_cd2} {self.unidades["tensão"]}")
        texto_tensao_compressao_4.grid(row=54, column=0, columnspan=3, sticky="w")

        separador_9 = ttk.Separator(tela_C_linha, orient="horizontal")
        separador_9.grid(row=55, column=0, columnspan=3, sticky="ew")

        #tensão de cisalhamento resistente (τRd1) na superfície C’
        self.tau_Rd1 = 0.13 * k_e * ((100 * rho * self.concreto)**(1/3)) * 2 * d_C / a_ast
        self.tau_Rd1 = aprox_valor(min(self.tau_Rd1, 0.5 * f_cd2))

        texto_tensao_resistente_1 = ttk.Label(tela_C_linha, text=f"Tensão de cisalhamento resistente")
        texto_tensao_resistente_1.grid(row=56, column=0, columnspan=3, sticky="w")

        texto_tensao_resistente_2 = ttk.Label(tela_C_linha, text=f"τ_Rd1 = 0.13 * k_e * (100 * ρ * f_ck)^ (1/3) * 2 * d' / a' ≤ 0.5 * f_cd2")
        texto_tensao_resistente_2.grid(row=57, column=0, columnspan=3, sticky="w")
        texto_tensao_resistente_3 = ttk.Label(tela_C_linha, text=f"τ_Rd1 = 0.13 * {k_e} * (100 * {rho} * {self.concreto})^ (1/3) * 2 * {d_C} / {a_ast} ≤ {aprox_valor(0.5 * f_cd2)}")
        texto_tensao_resistente_3.grid(row=58, column=0, columnspan=3, sticky="w")
        texto_tensao_resistente_4 = ttk.Label(tela_C_linha, text=f"τ_Rd1 = {self.tau_Rd1} {self.unidades["tensão"]}")
        texto_tensao_resistente_4.grid(row=59, column=0, columnspan=3, sticky="w")

        separador_10 = ttk.Separator(tela_C_linha, orient="horizontal")
        separador_10.grid(row=60, column=0, columnspan=3, sticky="ew")


        # verificação
        texto_verificacao_1 = ttk.Label(tela_C_linha, text=f"Verificação")
        texto_verificacao_1.grid(row=61, column=0, columnspan=3, sticky="w")

        if self.M_a == 0 and self.M_b == 0:
            texto_verificacao_2 = ttk.Label(tela_C_linha, text=f"τ_Sd1 ≤ τ_Rd1")
            texto_verificacao_2.grid(row=62, column=0, sticky="w")
            texto_verificacao_3 = ttk.Label(tela_C_linha, text=f"{self.tau_Sd1} {self.unidades["tensão"]} ≤ {self.tau_Rd1} {self.unidades["tensão"]}")
            texto_verificacao_3.grid(row=63, column=0, sticky="w")
            if self.tau_Sd1 <= self.tau_Rd1:
                texto_verificacao_4 = ttk.Label(tela_C_linha, text="OK! Não é necessário colocar armadura para punção.")
                texto_verificacao_4.grid(row=64, column=0, sticky="w")
            else:
                texto_verificacao_4 = ttk.Label(tela_C_linha, text="Não OK! Recomenda-se aumentar a altura da sapata.")
                texto_verificacao_4.grid(row=64, column=0, sticky="w")

        if self.M_a != 0:
            texto_verificacao_2 = ttk.Label(tela_C_linha, text=f"τ_SdA ≤ τ_Rd1")
            texto_verificacao_2.grid(row=65, column=0, sticky="w")
            texto_verificacao_3 = ttk.Label(tela_C_linha, text=f"{self.tau_Sd1A} {self.unidades["tensão"]} ≤ {self.tau_Rd1} {self.unidades["tensão"]}")
            texto_verificacao_3.grid(row=66, column=0, sticky="w")
            if self.tau_Sd1A <= self.tau_Rd1:
                texto_verificacao_5 = ttk.Label(tela_C_linha, text="OK! Não é necessário colocar armadura para punção.")
                texto_verificacao_5.grid(row=67, column=0, sticky="w")
            else:
                texto_verificacao_5 = ttk.Label(tela_C_linha, text="Não OK! Recomenda-se aumentar a altura da sapata.")
                texto_verificacao_5.grid(row=67, column=0, sticky="w")

        if self.M_b != 0:
            if self.M_a == 0:
                texto_verificacao_2 = ttk.Label(tela_C_linha, text=f"τ_SdB ≤ τ_Rd1")
                texto_verificacao_2.grid(row=65, column=0, sticky="w")
                texto_verificacao_3 = ttk.Label(tela_C_linha, text=f"{self.tau_Sd1B} {self.unidades["tensão"]} ≤ {self.tau_Rd1} {self.unidades["tensão"]}")
                texto_verificacao_3.grid(row=66, column=0, sticky="w")
                if self.tau_Sd1B <= self.tau_Rd1:
                    texto_verificacao_6 = ttk.Label(tela_C_linha, text="OK! Não é necessário colocar armadura para punção.")
                    texto_verificacao_6.grid(row=67, column=0, sticky="w")
                else:
                    texto_verificacao_6 = ttk.Label(tela_C_linha, text="Não OK! Recomenda-se aumentar a altura da sapata.")
                    texto_verificacao_6.grid(row=67, column=0, sticky="w")
            else:
                texto_verificacao_2 = ttk.Label(tela_C_linha, text=f"τ_SdB ≤ τ_Rd1")
                texto_verificacao_2.grid(row=65, column=1, sticky="w")
                texto_verificacao_3 = ttk.Label(tela_C_linha, text=f"{self.tau_Sd1B} {self.unidades["tensão"]} ≤ {self.tau_Rd1} {self.unidades["tensão"]}")
                texto_verificacao_3.grid(row=66, column=1, sticky="w")
                if self.tau_Sd1B <= self.tau_Rd1:
                    texto_verificacao_6 = ttk.Label(tela_C_linha, text="OK! Não é necessário colocar armadura para punção.")
                    texto_verificacao_6.grid(row=67, column=1, sticky="w")
                else:
                    texto_verificacao_6 = ttk.Label(tela_C_linha, text="Não OK! Recomenda-se aumentar a altura da sapata.")
                    texto_verificacao_6.grid(row=67, column=1, sticky="w")


        ###########################################################################################################################################################################
        # superfície crítica C
        tela_superficie_C = ttk.Labelframe(tela_diagonal_comprimida, text="Verificação da superfície crítica C", padding=5)
        tela_superficie_C.pack(expand=True, fill="both")
        tela_superficie_C.columnconfigure(2, weight=1)

        # perímetro da superfície crítica C e força
        self.u_0 = aprox_valor(2 * (self.a_p + self.b_p))
        self.F_Sd = self.gama_f * self.N_k

        texto_superficie_C_2 = ttk.Label(tela_superficie_C, text="Perímetro da superfície crítica C")
        texto_superficie_C_2.grid(row=0, column=0, sticky="w")
        texto_superficie_C_3 = ttk.Label(tela_superficie_C, text="u_0 = 2 * (a_p + b_p)")
        texto_superficie_C_3.grid(row=1, column=0, sticky="w")
        texto_superficie_C_4 = ttk.Label(tela_superficie_C, text=f"u_0 = 2 * ({self.a_p} + {self.b_p})")
        texto_superficie_C_4.grid(row=2, column=0, sticky="w")
        texto_superficie_C_5 = ttk.Label(tela_superficie_C, text=f"u_0 = {self.u_0} {self.unidades["comprimento"]}")
        texto_superficie_C_5.grid(row=3, column=0, sticky="w")

        separador_1 = ttk.Separator(tela_superficie_C, orient="horizontal")
        separador_1.grid(row=4, column=0, columnspan=3, sticky="ew")

        # tensão de cisalhamento atuante
        self.tau_Sd = aprox_valor(self.F_Sd / (self.u_0 * self.d))

        texto_superficie_C_6 = ttk.Label(tela_superficie_C, text="Tensão de cisalhamento atuante")
        texto_superficie_C_6.grid(row=5, column=0, sticky="w")
        texto_superficie_C_7 = ttk.Label(tela_superficie_C, text="τ_Sd = γ_f * N_k / (u_0 * d)")
        texto_superficie_C_7.grid(row=6, column=0, sticky="w")
        texto_superficie_C_8 = ttk.Label(tela_superficie_C, text=f"τ_Sd = {self.gama_f} * {self.N_k} / ({self.u_0} * {self.d})")
        texto_superficie_C_8.grid(row=7, column=0, sticky="w")
        texto_superficie_C_9 = ttk.Label(tela_superficie_C, text=f"τ_Sd = {self.tau_Sd} {self.unidades["tensão"]}")
        texto_superficie_C_9.grid(row=8, column=0, sticky="w")

        separador_2 = ttk.Separator(tela_superficie_C, orient="horizontal")
        separador_2.grid(row=9, column=0, columnspan=3, sticky="ew")

        # tensão de cisalhamento resistente
        self.tau_Rd2 = aprox_valor(0.27 * (1 - self.concreto / 250) * self.concreto / (10 * self.gama_c))

        texto_superficie_C_10 = ttk.Label(tela_superficie_C, text="Tensão de cisalhamento resistente")
        texto_superficie_C_10.grid(row=10, column=0, sticky="w")
        texto_superficie_C_11 = ttk.Label(tela_superficie_C, text="τ_Rd2 = 0.27 * (1 - f_ck / 250) * f_ck / (10 * γ_c)")
        texto_superficie_C_11.grid(row=11, column=0, sticky="w")
        texto_superficie_C_12 = ttk.Label(tela_superficie_C, text=f"τ_Rd2 = 0.27 * (1 - {self.concreto} / 250) * {self.concreto} / (10 * {self.gama_c})")
        texto_superficie_C_12.grid(row=12, column=0, sticky="w")
        texto_superficie_C_13 = ttk.Label(tela_superficie_C, text=f"τ_Rd2 = {self.tau_Rd2} {self.unidades["tensão"]}")
        texto_superficie_C_13.grid(row=13, column=0, sticky="w")

        separador_3 = ttk.Separator(tela_superficie_C, orient="horizontal")
        separador_3.grid(row=14, column=0, columnspan=3, sticky="ew")

        texto_superficie_C_14 = ttk.Label(tela_superficie_C, text="Verificação")
        texto_superficie_C_14.grid(row=15, column=0, sticky="w")
        texto_superficie_C_14 = ttk.Label(tela_superficie_C, text=f"τ_Sd <= τ_Rd2")
        texto_superficie_C_14.grid(row=16, column=0, sticky="w")
        texto_superficie_C_14 = ttk.Label(tela_superficie_C, text=f"{self.tau_Sd} {self.unidades["tensão"]} <= {self.tau_Rd2} {self.unidades["tensão"]}")
        texto_superficie_C_14.grid(row=16, column=0, sticky="w")
        # verificação
        if self.tau_Sd <= self.tau_Rd2:
            texto_superficie_C_14 = ttk.Label(tela_superficie_C, text="OK! Não irá ocorrer o esmagamento do concreto na diagonal comprimida.")
            texto_superficie_C_14.grid(row=17, column=0, columnspan=3, sticky="w")
        else:
            texto_superficie_C_14 = ttk.Label(tela_superficie_C, text="Não OK! Recomenda-se aumentar a seção transversal do pilar.")
            texto_superficie_C_14.grid(row=17, column=0, columnspan=3, sticky="w")

    def forca_cortante(self):
        if self.A < 5*self.d and self.B < 5*self.d or self.rigidez:
            return
        # tela força cortante
        tela_forca_cortante = ttk.Labelframe(self.tela_lateral_scroll.inner, text=f"Verificação da força cortante", padding=5)
        tela_forca_cortante.pack(expand=True, fill="both")

        #tensão atuante de cálculo do concreto ao cisalhamento
        tela_tensao_atuante = ttk.Frame(tela_forca_cortante)
        tela_tensao_atuante.pack(expand=True, fill="both")
        V_SdA = aprox_valor(self.gama_f * self.V_Ad)
        V_SdB = aprox_valor(self.gama_f * self.V_Bd)
        texto_tensao_atuante_1 = ttk.Label(tela_tensao_atuante, text=f"Força cortante")
        texto_tensao_atuante_1.grid(row=0, column=0, sticky="w")
        if self.A >= 5*self.d:
            texto_tensao_atuante_2 = ttk.Label(tela_tensao_atuante, text=f"V_SdA = γf * V_Ad")
            texto_tensao_atuante_2.grid(row=1, column=0, sticky="w")
            texto_tensao_atuante_3 = ttk.Label(tela_tensao_atuante, text=f"V_SdA = {self.gama_f} * {self.V_Ad}")
            texto_tensao_atuante_3.grid(row=2, column=0, sticky="w")
            texto_tensao_atuante_4 = ttk.Label(tela_tensao_atuante, text=f"V_SdA = {V_SdA} {self.unidades["carga"]}")
            texto_tensao_atuante_4.grid(row=3, column=0, sticky="w")
        if self.B >= 5*self.d and self.A >= 5*self.d:
            texto_tensao_atuante_5 = ttk.Label(tela_tensao_atuante, text=f"V_SdB = γf * V_Bd")
            texto_tensao_atuante_5.grid(row=1, column=1, sticky="w")
            texto_tensao_atuante_6 = ttk.Label(tela_tensao_atuante, text=f"V_SdB = {self.gama_f} * {self.V_Bd}")
            texto_tensao_atuante_6.grid(row=2, column=1, sticky="w")
            texto_tensao_atuante_7 = ttk.Label(tela_tensao_atuante, text=f"V_SdB = {V_SdB} {self.unidades["carga"]}")
            texto_tensao_atuante_7.grid(row=3, column=1, sticky="w")
        elif self.B >= 5*self.d > self.A:
            texto_tensao_atuante_5 = ttk.Label(tela_tensao_atuante, text=f"V_SdB = γf * V_Bd")
            texto_tensao_atuante_5.grid(row=1, column=0, sticky="w")
            texto_tensao_atuante_6 = ttk.Label(tela_tensao_atuante, text=f"V_SdB = {self.gama_f} * {self.V_Bd}")
            texto_tensao_atuante_6.grid(row=2, column=0, sticky="w")
            texto_tensao_atuante_7 = ttk.Label(tela_tensao_atuante, text=f"V_SdB = {V_SdB} {self.unidades["carga"]}")
            texto_tensao_atuante_7.grid(row=3, column=0, sticky="w")

        separador_0 = ttk.Separator(tela_forca_cortante, orient="horizontal")
        separador_0.pack(expand=True, fill="x")

        #tensão resistente de cálculo do concreto ao cisalhamento
        tela_tensao_resist = ttk.Frame(tela_forca_cortante)
        tela_tensao_resist.pack(expand=True, fill="both")
        tau_Rd = aprox_valor(0.25 * self.f_ctd)
        texto_tensao_resist_1 = ttk.Label(tela_tensao_resist, text=f"Tensão resistente de cálculo")
        texto_tensao_resist_1.grid(row=0, column=0, sticky="w")
        texto_tensao_resist_2 = ttk.Label(tela_tensao_resist, text=f"τ_Rd = 0.25 * f_ctd")
        texto_tensao_resist_2.grid(row=1, column=0, sticky="w")
        texto_tensao_resist_3 = ttk.Label(tela_tensao_resist, text=f"τ_Rd = 0.25 * {self.f_ctd}")
        texto_tensao_resist_3.grid(row=2, column=0, sticky="w")
        texto_tensao_resist_4 = ttk.Label(tela_tensao_resist, text=f"τ_Rd = {tau_Rd} {self.unidades["tensão"]}")
        texto_tensao_resist_4.grid(row=3, column=0, sticky="w")

        separador_1 = ttk.Separator(tela_forca_cortante, orient="horizontal")
        separador_1.pack(expand=True, fill="x")

        #coeficiente k
        tela_coef_k = ttk.Frame(tela_forca_cortante)
        tela_coef_k.pack(expand=True, fill="both")
        if self.unidades["comprimento"] == "m":
            k = 1.6 - self.d
            k = - k if k < 0 else k
            k = 1 if k < 1 else k
        if self.unidades["comprimento"] == "cm":
            k = 1.6 - self.d/100
            k = - k if k < 0 else k
            k = 1 if k < 1 else k
        if self.unidades["comprimento"] == "mm":
            k = 1.6 - self.d/1000
            k = - k if k < 0 else k
            k = 1 if k < 1 else k
        texto_coef_k_1 = ttk.Label(tela_coef_k, text=f"Coeficiente k")
        texto_coef_k_1.grid(row=0, column=0, sticky="w")
        texto_coef_k_2 = ttk.Label(tela_coef_k, text=f"k = |1.6 - d| , com d em metros")
        texto_coef_k_2.grid(row=1, column=0, sticky="w")
        texto_coef_k_3 = ttk.Label(tela_coef_k, text=f"k = |1.6 - {self.d}|")
        texto_coef_k_3.grid(row=2, column=0, sticky="w")
        texto_coef_k_4 = ttk.Label(tela_coef_k, text=f"k = {k}")
        texto_coef_k_4.grid(row=3, column=0, sticky="w")

        separador_2 = ttk.Separator(tela_forca_cortante, orient="horizontal")
        separador_2.pack(expand=True, fill="x")

        # taxa de armadura
        tela_armadura_taxa = ttk.Frame(tela_forca_cortante)
        tela_armadura_taxa.pack(expand=True, fill="both")
        area_bitola = ((self.bitola_sapata /10 / 2) ** 2) * pi
        rho_1A = max(aprox_valor(self.barras_A * area_bitola / (100 * self.d)),0.02)
        rho_1B = max(aprox_valor(self.barras_B * area_bitola / (100 * self.d)),0.02)
        texto_armadura_taxa_0 = ttk.Label(tela_armadura_taxa, text="Taxa de armadura")
        texto_armadura_taxa_0.grid(row=0, column=0, sticky="w")
        if self.A >= 5*self.d:
            texto_armadura_taxa_1 = ttk.Label(tela_armadura_taxa, text="ρ_1A = nº barras A * π * (⌀ / 2)^ 2 / (100 * d) ≤ 0.02")
            texto_armadura_taxa_1.grid(row=1, column=0, sticky="w")
            texto_armadura_taxa_2 = ttk.Label(tela_armadura_taxa, text=f"ρ_1A = {self.barras_A} * π * ({self.bitola_sapata / 10} / 2)^ 2 / (100 * {self.d}) ≤ 0.02")
            texto_armadura_taxa_2.grid(row=2, column=0, sticky="w")
            texto_armadura_taxa_3 = ttk.Label(tela_armadura_taxa, text=f"ρ_1A = {rho_1A}")
            texto_armadura_taxa_3.grid(row=3, column=0, sticky="w")
        if self.B >= 5*self.d and self.A >= 5*self.d:
            texto_armadura_taxa_4 = ttk.Label(tela_armadura_taxa, text="ρ_1B = nº barras B * π * (⌀ / 2)^ 2 / (100 * d) ≤ 0.02")
            texto_armadura_taxa_4.grid(row=1, column=1, sticky="w")
            texto_armadura_taxa_5 = ttk.Label(tela_armadura_taxa, text=f"ρ_1B = {self.barras_B} * π * ({self.bitola_sapata / 10} / 2)^ 2 / (100 * {self.d}) ≤ 0.02")
            texto_armadura_taxa_5.grid(row=2, column=1, sticky="w")
            texto_armadura_taxa_6 = ttk.Label(tela_armadura_taxa, text=f"ρ_1B = {rho_1B}")
            texto_armadura_taxa_6.grid(row=3, column=1, sticky="w")
        elif self.B >= 5*self.d > self.A:
            texto_armadura_taxa_4 = ttk.Label(tela_armadura_taxa, text="ρ_1B = nº barras B * π * (⌀ / 2)^ 2 / (100 * d) ≤ 0.02")
            texto_armadura_taxa_4.grid(row=1, column=0, sticky="w")
            texto_armadura_taxa_5 = ttk.Label(tela_armadura_taxa, text=f"ρ_1B = {self.barras_B} * π * ({self.bitola_sapata / 10} / 2)^ 2 / (100 * {self.d}) ≤ 0.02")
            texto_armadura_taxa_5.grid(row=2, column=0, sticky="w")
            texto_armadura_taxa_6 = ttk.Label(tela_armadura_taxa, text=f"ρ_1B = {rho_1B}")
            texto_armadura_taxa_6.grid(row=3, column=0, sticky="w")

        separador_3 = ttk.Separator(tela_forca_cortante, orient="horizontal")
        separador_3.pack(expand=True, fill="x")

        #tensão inicial no concreto
        tela_tensao_i = ttk.Frame(tela_forca_cortante)
        tela_tensao_i.pack(expand=True, fill="both")
        texto_tensao_i_1 = ttk.Label(tela_tensao_i, text=f"Tensão inicial no concreto")
        texto_tensao_i_1.grid(row=0, column=0, sticky="w")
        texto_tensao_i_2 = ttk.Label(tela_tensao_i, text=f"N_Sd = 0 ⇒ σ_cp = 0")
        texto_tensao_i_2.grid(row=1, column=0, sticky="w")

        separador_4 = ttk.Separator(tela_forca_cortante, orient="horizontal")
        separador_4.pack(expand=True, fill="x")

        #Resistência de projeto ao cisalhamento
        tela_resist = ttk.Frame(tela_forca_cortante)
        tela_resist.pack(expand=True, fill="both")
        V_rd1A = aprox_valor((tau_Rd * k *(1.2 + 40 * rho_1A) + 0.15 * 0) * 100 * self.d)
        V_rd1B = aprox_valor((tau_Rd * k *(1.2 + 40 * rho_1B) + 0.15 * 0) * 100 * self.d)
        texto_resist_1 = ttk.Label(tela_resist, text=f"Resistência de projeto ao cisalhamento")
        texto_resist_1.grid(row=0, column=0, sticky="w")
        if self.A >= 5*self.d:
            texto_resist_2 = ttk.Label(tela_resist, text=f"V_Rd1A = [τ_Rd * k *(1.2 + 40 * ρ_1A) + 0.15 * σ_cp] * b_w * d")
            texto_resist_2.grid(row=1, column=0, sticky="w")
            texto_resist_3 = ttk.Label(tela_resist, text=f"V_Rd1A = [{tau_Rd} * {k} *(1.2 + 40 * {rho_1A}) + 0.15 * 0] * 100 * {self.d}")
            texto_resist_3.grid(row=2, column=0, sticky="w")
            texto_resist_4 = ttk.Label(tela_resist, text=f"V_Rd1A = {V_rd1A} {self.unidades["carga"]}")
            texto_resist_4.grid(row=3, column=0, sticky="w")
        if self.B >= 5*self.d and self.A >= 5*self.d:
            texto_resist_5 = ttk.Label(tela_resist, text=f"V_Rd1B = [τ_Rd * k *(1.2 + 40 * ρ_1B) + 0.15 * σ_cp] * b_w * d")
            texto_resist_5.grid(row=1, column=1, sticky="w")
            texto_resist_6 = ttk.Label(tela_resist, text=f"V_Rd1B = [{tau_Rd} * {k} *(1.2 + 40 * {rho_1B}) + 0.15 * 0] * 100 * {self.d}")
            texto_resist_6.grid(row=2, column=1, sticky="w")
            texto_resist_7 = ttk.Label(tela_resist, text=f"V_Rd1B = {V_rd1B} {self.unidades["carga"]}")
            texto_resist_7.grid(row=3, column=1, sticky="w")
        elif self.B >= 5*self.d > self.A:
            texto_resist_5 = ttk.Label(tela_resist, text=f"V_Rd1B = [τ_Rd * k *(1.2 + 40 * ρ_1B) + 0.15 * σ_cp] * b_w * d")
            texto_resist_5.grid(row=1, column=0, sticky="w")
            texto_resist_6 = ttk.Label(tela_resist, text=f"V_Rd1B = [{tau_Rd} * {k} *(1.2 + 40 * {rho_1B}) + 0.15 * 0] * 100 * {self.d}")
            texto_resist_6.grid(row=2, column=0, sticky="w")
            texto_resist_7 = ttk.Label(tela_resist, text=f"V_Rd1B = {V_rd1B} {self.unidades["carga"]}")
            texto_resist_7.grid(row=3, column=0, sticky="w")

        separador_5 = ttk.Separator(tela_forca_cortante, orient="horizontal")
        separador_5.pack(expand=True, fill="x")

        #Verificação da dispensa da armadura de cisalhamento
        tela_verif = ttk.Frame(tela_forca_cortante)
        tela_verif.pack(expand=True, fill="both")
        texto_verif_1 = ttk.Label(tela_verif, text=f"Verificação")
        texto_verif_1.grid(row=0, column=0, sticky="w")
        if self.A >= 5*self.d:
            texto_verif_2 = ttk.Label(tela_verif, text=f"V_Ad ≤ V_Rd1A")
            texto_verif_2.grid(row=1, column=0, sticky="w")
            texto_verif_3 = ttk.Label(tela_verif, text=f"{self.V_Ad} {self.unidades["carga"]} ≤ {V_rd1B} {self.unidades["carga"]}")
            texto_verif_3.grid(row=2, column=0, sticky="w")
        if self.B >= 5*self.d and self.A >= 5*self.d:
            texto_verif_4 = ttk.Label(tela_verif, text=f"V_Bd ≤ V_Rd1B")
            texto_verif_4.grid(row=1, column=1, sticky="w")
            texto_verif_5 = ttk.Label(tela_verif, text=f"{self.V_Bd} {self.unidades["carga"]} ≤ {V_rd1B} {self.unidades["carga"]}")
            texto_verif_5.grid(row=2, column=1, sticky="w")
        elif self.B >= 5*self.d > self.A:
            texto_verif_4 = ttk.Label(tela_verif, text=f"V_Bd ≤ V_Rd1B")
            texto_verif_4.grid(row=1, column=0, sticky="w")
            texto_verif_5 = ttk.Label(tela_verif, text=f"{self.V_Bd} {self.unidades["carga"]} ≤ {V_rd1B} {self.unidades["carga"]}")
            texto_verif_5.grid(row=2, column=0, sticky="w")

        if self.A >= 5*self.d and self.V_Ad <= V_rd1A:
            texto_verif_6 = ttk.Label(tela_verif, text=f"OK! Não é necessário a armadura de cisalhamento.")
            texto_verif_6.grid(row=3, column=0, sticky="w")
        else:
            texto_verif_6 = ttk.Label(tela_verif, text=f"Não OK! Será necessário a armadura de cisalhamento.")
            texto_verif_6.grid(row=3, column=0, sticky="w")

        if self.B >= 5*self.d and self.A >= 5*self.d and self.V_Bd <= V_rd1B:
            texto_verif_7 = ttk.Label(tela_verif, text=f"OK! Não é necessário a armadura de cisalhamento.")
            texto_verif_7.grid(row=3, column=1, sticky="w")
        elif self.B >= 5*self.d and self.A >= 5*self.d and self.V_Bd > V_rd1B:
            texto_verif_7 = ttk.Label(tela_verif, text=f"Não OK! Será necessário a armadura de cisalhamento.")
            texto_verif_7.grid(row=3, column=1, sticky="w")
        elif self.B >= 5*self.d > self.A and self.V_Bd <= V_rd1B:
            texto_verif_7 = ttk.Label(tela_verif, text=f"OK! Não é necessário a armadura de cisalhamento.")
            texto_verif_7.grid(row=3, column=0, sticky="w")
        elif self.B >= 5*self.d > self.A and self.V_Bd > V_rd1B:
            texto_verif_7 = ttk.Label(tela_verif, text=f"Não OK! Será necessário a armadura de cisalhamento.")
            texto_verif_7.grid(row=3, column=0, sticky="w")

    def ancoragem(self, bitola):
        # tipo de aco
        if self.aco == 25:
            n_1 = 1
        elif self.aco == 60:
            n_1 = 1.4
        elif self.aco == 50:
            n_1 = 2.25
        # boa aderência
        n_2 = 1
        # tamanho da bitola
        if bitola < 32:
            n_3 = 1
        else:
            n_3 = (132 - bitola) / 100
        # tensão última de aderência
        f_bd = n_1 * n_2 * n_3 * self.f_ctd
        # comprimento de ancoragem básico
        return aprox_valor(max(bitola * self.f_yd * 10 / (4 * f_bd), 25 * bitola)/10)

    def fendilhamento(self):
        # tela fendilhamento
        tela_fendilhamento = ttk.Labelframe(self.tela_lateral_scroll.inner, text="Verificação do fendilhamento", padding=5)
        tela_fendilhamento.pack(expand=True, fill="both")
        tela_fendilhamento.columnconfigure(2, weight=1)

        if self.M_a == 0 and self.M_b == 0:
            tensao_max = self.p_d
        elif self.M_a != 0 or self.M_b != 0:
            tensao_max = self.sigma1
        #força de fendilhamento
        N_sd = aprox_valor(self.gama_f * self.S_sap * tensao_max)

        texto_normal_1 = ttk.Label(tela_fendilhamento, text="Força de fendilhamento")
        texto_normal_1.grid(row=0, column=0, columnspan=3, sticky="w")
        texto_normal_2 = ttk.Label(tela_fendilhamento, text="N_sd = γf * S_sap * σ_max")
        texto_normal_2.grid(row=1, column=0, sticky="w")
        texto_normal_3 = ttk.Label(tela_fendilhamento, text=f"N_sd = {self.gama_f} * {self.S_sap} * {tensao_max}")
        texto_normal_3.grid(row=2, column=0, sticky="w")
        texto_normal_4 = ttk.Label(tela_fendilhamento, text=f"N_sd = {N_sd} * {self.unidades["carga"]}")
        texto_normal_4.grid(row=3, column=0, sticky="w")

        texto_separacao_1 = ttk.Separator(tela_fendilhamento, orient="horizontal")
        texto_separacao_1.grid(row=4, columnspan=3, sticky="ew")

        #força resistente
        F_rd = self.a_p * self.b_p * self.f_cd * ((self.S_sap / (self.a_p * self.b_p))**0.5)
        F_rd = F_rd if F_rd <= 3.3 * self.f_cd * self.a_p * self.b_p else 3.3 * self.f_cd * self.a_p * self.b_p
        F_rd = aprox_valor(F_rd)

        texto_forca_1 = ttk.Label(tela_fendilhamento, text="Força resistente de fendilhamento")
        texto_forca_1.grid(row=5, column=0, columnspan=3, sticky="w")
        texto_forca_2 = ttk.Label(tela_fendilhamento, text="F_rd = a_p * b_p * f_cd * (S_sap / (a_p * b_p)) ^ 5 ≤ 3.3 * f_cd * a_p * b_p")
        texto_forca_2.grid(row=6, column=0, sticky="w")
        texto_forca_3 = ttk.Label(tela_fendilhamento, text=f"F_rd = {self.a_p} * {self.b_p} * {self.f_cd} * ({self.S_sap} / ({self.a_p} * {self.b_p})) ^ 5 ≤ 3.3 * {self.f_cd} * {self.a_p} * {self.b_p}")
        texto_forca_3.grid(row=7, column=0, sticky="w")
        texto_forca_4 = ttk.Label(tela_fendilhamento, text=f"F_rd = {aprox_valor(self.a_p * self.b_p * self.f_cd * ((self.S_sap / (self.a_p * self.b_p))**0.5))} ≤ {aprox_valor(3.3 * self.f_cd * self.a_p * self.b_p)}")
        texto_forca_4.grid(row=8, column=0, sticky="w")
        texto_forca_5 = ttk.Label(tela_fendilhamento, text=f"F_rd = {F_rd}")
        texto_forca_5.grid(row=9, column=0, sticky="w")

        texto_separacao_2 = ttk.Separator(tela_fendilhamento, orient="horizontal")
        texto_separacao_2.grid(row=10, columnspan=3, sticky="ew")

        texto_verificacao_1 = ttk.Label(tela_fendilhamento, text="Verificação")
        texto_verificacao_1.grid(row=11, column=0, columnspan=3, sticky="w")
        texto_verificacao_2 = ttk.Label(tela_fendilhamento, text="N_sd ≤ F_rd")
        texto_verificacao_2.grid(row=12, column=0, sticky="w")
        texto_verificacao_3 = ttk.Label(tela_fendilhamento, text=f"{N_sd} ≤ {F_rd}")
        texto_verificacao_3.grid(row=13, column=0, sticky="w")

        if N_sd <= F_rd:
            texto_verificacao_4 = ttk.Label(tela_fendilhamento, text="OK!")
            texto_verificacao_4.grid(row=14, column=0, sticky="w")
        else:
            texto_verificacao_4 = ttk.Label(tela_fendilhamento, text="Não OK! Aconselha-se aumentar a seção do pilar")
            texto_verificacao_4.grid(row=14, column=0, columnspan=3, sticky="w")

    def tombamento(self):
        # tela tombamento
        tela_tombamento = ttk.Labelframe(self.tela_lateral_scroll.inner, text="Verificação do tombamento", padding=5)
        tela_tombamento.pack(expand=True, fill="both")
        tela_tombamento.columnconfigure(2, weight=1)

        # momento de tombamento
        self.M_tomb1 = self.M_a
        self.M_tomb2 = self.M_b

        texto_tombamento_1 = ttk.Label(tela_tombamento, text="Momento de tombamento")
        texto_tombamento_1.grid(row=0, column=0, columnspan=3, sticky="w")
        texto_tombamento_2 = ttk.Label(tela_tombamento, text=f"M_tombA = {self.M_a}")
        texto_tombamento_2.grid(row=1, column=0, sticky="w")
        texto_tombamento_3 = ttk.Label(tela_tombamento, text=f"M_tombB = {self.M_b}")
        texto_tombamento_3.grid(row=1, column=1, sticky="w")

        texto_separador_1 = ttk.Separator(tela_tombamento, orient="horizontal")
        texto_separador_1.grid(row=2, columnspan=3, sticky="ew")

        # momento estabilizador
        self.M_estab1 = aprox_valor((self.N_k * self.k_maj) * self.A / 2)
        self.M_estab2 = aprox_valor((self.N_k * self.k_maj) * self.B / 2)

        texto_estabilizador_1 = ttk.Label(tela_tombamento, text="Momento estabilizador")
        texto_estabilizador_1.grid(row=3, column=0, columnspan=3, sticky="w")
        texto_estabilizador_2 = ttk.Label(tela_tombamento, text=f"M_estabA = ({self.N_k} * {self.k_maj}) * {self.A} / 2")
        texto_estabilizador_2.grid(row=4, column=0, sticky="w")
        texto_estabilizador_3 = ttk.Label(tela_tombamento, text=f"M_estabA = {self.M_estab1}")
        texto_estabilizador_3.grid(row=5, column=0, sticky="w")
        texto_estabilizador_4 = ttk.Label(tela_tombamento, text=f"M_estabB = ({self.N_k} * {self.k_maj}) * {self.B} / 2")
        texto_estabilizador_4.grid(row=4, column=1, sticky="w")
        texto_estabilizador_5 = ttk.Label(tela_tombamento, text=f"M_estabB = {self.M_estab2}")
        texto_estabilizador_5.grid(row=5, column=1, sticky="w")

        texto_separador_2 = ttk.Separator(tela_tombamento, orient="horizontal")
        texto_separador_2.grid(row=6, columnspan=3, sticky="ew")

        texto_verificacao_1 = ttk.Label(tela_tombamento, text="Verificação")
        texto_verificacao_1.grid(row=7, column=0, columnspan=3, sticky="w")
        texto_verificacao_2 = ttk.Label(tela_tombamento, text=f"1.5 * M_tombA ≤ M_estabA")
        texto_verificacao_2.grid(row=8, column=0, sticky="w")
        texto_verificacao_3 = ttk.Label(tela_tombamento, text=f"{self.M_tomb1} ≤ {self.M_estab1}")
        texto_verificacao_3.grid(row=9, column=0, sticky="w")
        texto_verificacao_4 = ttk.Label(tela_tombamento, text=f"1.5 * M_tombB ≤ M_estabB")
        texto_verificacao_4.grid(row=8, column=1, sticky="w")
        texto_verificacao_5 = ttk.Label(tela_tombamento, text=f"{self.M_tomb2} ≤ {self.M_estab2}")
        texto_verificacao_5.grid(row=9, column=1, sticky="w")

        if self.M_tomb1 * 1.5 > self.M_estab1 and self.M_tomb2 * 1.5 <= self.M_estab2:
            texto_verificacao_6 = ttk.Label(tela_tombamento, text=f"Não OK!")
            texto_verificacao_6.grid(row=10, column=0, sticky="w")
            texto_verificacao_7 = ttk.Label(tela_tombamento, text=f"OK!")
            texto_verificacao_7.grid(row=10, column=1, sticky="w")
            texto_verificacao_8 = ttk.Label(tela_tombamento, text=f"Recomenta-se aumentar a área ou o k_maj(aumentar a profundidade).")
            texto_verificacao_8.grid(row=11, column=0, columnspan=3, sticky="w")
        elif self.M_tomb1 * 1.5 <= self.M_estab1 and self.M_tomb2 * 1.5 > self.M_estab2:
            texto_verificacao_6 = ttk.Label(tela_tombamento, text=f"OK!")
            texto_verificacao_6.grid(row=10, column=0, sticky="w")
            texto_verificacao_7 = ttk.Label(tela_tombamento, text=f"Não OK!")
            texto_verificacao_7.grid(row=10, column=1, sticky="w")
            texto_verificacao_8 = ttk.Label(tela_tombamento, text=f"Recomenta-se aumentar a área ou o k_maj(aumentar a profundidade).")
            texto_verificacao_8.grid(row=11, column=0, columnspan=3, sticky="w")
        elif self.M_tomb1 * 1.5 > self.M_estab1 and self.M_tomb2 * 1.5 > self.M_estab2:
            texto_verificacao_6 = ttk.Label(tela_tombamento, text=f"Não OK!")
            texto_verificacao_6.grid(row=10, column=0, sticky="w")
            texto_verificacao_7 = ttk.Label(tela_tombamento, text=f"Não OK!")
            texto_verificacao_7.grid(row=10, column=1, sticky="w")
            texto_verificacao_8 = ttk.Label(tela_tombamento, text=f"Recomenta-se aumentar a área ou o k_maj(aumentar a profundidade).")
            texto_verificacao_8.grid(row=11, column=0, columnspan=3, sticky="w")
        else:
            texto_verificacao_6 = ttk.Label(tela_tombamento, text=f"OK!")
            texto_verificacao_6.grid(row=10, column=0, sticky="w")
            texto_verificacao_7 = ttk.Label(tela_tombamento, text=f"OK!")
            texto_verificacao_7.grid(row=10, column=1, sticky="w")

    def escorregamento(self):
        # tela escorregamento
        tela_escorregamento = ttk.Labelframe(self.tela_lateral_scroll.inner, text="Verificação do escorregamento", padding=5)
        tela_escorregamento.pack(expand=True, fill="both")
        tela_escorregamento.columnconfigure(0, weight=1)

        texto_normal_1 = ttk.Label(tela_escorregamento, text="A verificação não é realizada por não possuir dados do solo.")
        texto_normal_1.grid(row=0, column=0, sticky="w")


"""
    def tela_base(self) -> None:
        # define a tela de resultados - Base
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
            rf"S_{{sap}} = {self.S_sap} \ \mathrm{{{self.unidades["área"]}}} ≥ S_{{est}} = {self.S_est}"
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

    def equacao_base(self) -> None:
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

    #
    # def tela_altura(self) -> None:
    #     # define a tela de resultados - Altura
    #     self.tela_resultados_altura = ttk.LabelFrame(self.tela_lateral_scroll.inner, padding=5)
    #     self.tela_resultados_altura.pack(expand=True, fill="both", anchor="n")
    #     # configurações
    #     padx, pady = 5, 3
    #
    #     # Altura - limite de rigidez
    #     self.quadro_altura_limite_rigidez = ttk.Frame(self.tela_resultados_base, padding=5)
    #     self.quadro_altura_limite_rigidez.pack(expand=True, fill="both", anchor="n")
    #     self.quadro_altura_limite_rigidez.columnconfigure(0, weight=1)
    #     self.quadro_altura_limite_rigidez.columnconfigure(1, weight=1)
    #     self.texto_titulo_altura_limite_rigidez = ttk.Label(self.quadro_altura_limite_rigidez)
    #     self.texto_titulo_altura_limite_rigidez.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
    #     latex_altura_limite_rigidez_1: list = [
    #             r"H_1 = \dfrac{A - a}{3}",
    #             rf"H_1 = \dfrac{{{self.A} - {self.a}}}{{3}}",
    #             rf"H_1 = {self.H1} \ \mathrm{{{self.unidades["comprimento"]}}}"
    #     ]
    #     latex_altura_limite_rigidez_2: list = [
    #             r"H_2 = \dfrac{B - b}{3}",
    #             rf"H_2 = \dfrac{{{self.B} - {self.b}}}{{3}}",
    #             rf"H_2 = {self.H2} \ \mathrm{{{self.unidades["comprimento"]}}}"
    #     ]
    #     latex_altura_limite_rigidez: list = [
    #             rf"H_1 = {self.H1} \ \mathrm{{{self.unidades["comprimento"]}}}"
    #     ]
    #     imagem_altura_limite_rigidez_1 = Imagem_Latex.criar_imagem(latex_altura_limite_rigidez_1)
    #     self.texto_altura_limite_rigidez_equacao_1 = ttk.Label(self.quadro_altura_limite_rigidez, image=imagem_altura_limite_rigidez_1)
    #     self.texto_altura_limite_rigidez_equacao_1.image = imagem_altura_limite_rigidez_1
    #     self.texto_altura_limite_rigidez_equacao_1.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)
    #
    #     imagem_altura_limite_rigidez_2 = Imagem_Latex.criar_imagem(latex_altura_limite_rigidez_2)
    #     self.texto_altura_limite_rigidez_equacao_2 = ttk.Label(self.quadro_altura_limite_rigidez, image=imagem_altura_limite_rigidez_2)
    #     self.texto_altura_limite_rigidez_equacao_2.image = imagem_altura_limite_rigidez_2
    #     self.texto_altura_limite_rigidez_equacao_2.grid(column=1, row=1, sticky="w", padx=padx, pady=pady)
    #
    #     imagem_altura_limite_rigidez = Imagem_Latex.criar_imagem(latex_altura_limite_rigidez)
    #     self.texto_altura_limite_rigidez_equacao = ttk.Label(self.quadro_altura_limite_rigidez, image=imagem_altura_limite_rigidez)
    #     self.texto_altura_limite_rigidez_equacao.image = imagem_altura_limite_rigidez
    #     self.texto_altura_limite_rigidez_equacao.grid(column=0, row=2, sticky="w", padx=padx, pady=pady)
    #
    #     self.separador_altura_1 = ttk.Separator(self.tela_resultados_base, orient="horizontal")
    #     self.separador_altura_1.pack(fill="x")


    def ancoragem(self, bitola):
        return 50


    def altura(self):
        # tela altura
        if self.tela_altura:
            self.tela_altura.destroy()
        self.tela_altura = ttk.Labelframe(self.tela_lateral_scroll.inner, text="Altura da sapata", padding=5)
        self.tela_altura.pack(expand=True, fill="both")

        # limite de rigidez
        H1 = aprox_valor((self.A - self.a) / 3)
        H2 = aprox_valor((self.B - self.b) / 3)
        self.H = max(H1, H2)

        tela_limite_rigidez = ttk.Frame(self.tela_altura)
        tela_limite_rigidez.pack(expand=True, fill="both")
        texto_limite_rigidez_1 = ttk.Label(tela_limite_rigidez, text="Limite de rigidez")
        texto_limite_rigidez_1.grid(column=0, row=0, sticky="w")
        texto_limite_rigidez_2 = ttk.Label(tela_limite_rigidez, text="H_1 = (A - a_p) / 3")
        texto_limite_rigidez_2.grid(column=0, row=1, sticky="w")
        texto_limite_rigidez_3 = ttk.Label(tela_limite_rigidez, text=f"H_1 = ({self.A} - {self.a}) / 3")
        texto_limite_rigidez_3.grid(column=0, row=2, sticky="w")
        texto_limite_rigidez_4 = ttk.Label(tela_limite_rigidez, text=f"H_1 = {H1} {self.unidades["comprimento"]}")
        texto_limite_rigidez_4.grid(column=0, row=3, sticky="w")

        texto_limite_rigidez_5 = ttk.Label(tela_limite_rigidez, text="H_2 = (B - b_p) / 3")
        texto_limite_rigidez_5.grid(column=1, row=1, sticky="w")
        texto_limite_rigidez_6 = ttk.Label(tela_limite_rigidez, text=f"H_2 = ({self.B} - {self.b}) / 3")
        texto_limite_rigidez_6.grid(column=1, row=2, sticky="w")
        texto_limite_rigidez_7 = ttk.Label(tela_limite_rigidez, text=f"H_2 = {H2} {self.unidades["comprimento"]}")
        texto_limite_rigidez_7.grid(column=1, row=3, sticky="w")
        texto_limite_rigidez_8 = ttk.Label(tela_limite_rigidez, text=f"H = {self.H} {self.unidades["comprimento"]}")
        texto_limite_rigidez_8.grid(column=0, row=4, sticky="w")

        separador_1 = ttk.Separator(self.tela_altura, orient="horizontal")
        separador_1.pack(fill="x")

        # ancoragem
        self.l_b = aprox_valor(0.7 * self.ancoragem(self.pilar_bitola) / 10)

        tela_tipo_sapata = ttk.Frame(self.tela_altura)
        tela_tipo_sapata.pack(expand=True, fill="both")

        separador_2 = ttk.Separator(self.tela_altura, orient="horizontal")
        separador_2.pack(fill="x")

        tela_ancoragem = ttk.Frame(self.tela_altura)
        tela_ancoragem.pack(expand=True, fill="both")
        texto_comprimento_ancoragem_1 = ttk.Label(tela_ancoragem, text="Comprimento de ancoragem")
        texto_comprimento_ancoragem_1.grid(column=0, row=0, sticky="w")
        texto_comprimento_ancoragem_2 = ttk.Label(tela_ancoragem,
                                                  text=f"l_b,nec = {self.l_b} {self.unidades["comprimento"]}")
        texto_comprimento_ancoragem_2.grid(column=0, row=1, sticky="w")

        separador_3 = ttk.Separator(self.tela_altura, orient="horizontal")
        separador_3.pack(fill="x")

        tela_altura_def = ttk.Frame(self.tela_altura)
        tela_altura_def.pack(expand=True, fill="both")

        separador_4 = ttk.Separator(self.tela_altura, orient="horizontal")
        separador_4.pack(fill="x")

        tela_altura_util = ttk.Frame(self.tela_altura)
        tela_altura_util.pack(expand=True, fill="both")

        # altura e altura útil
        mudanca_tipo = 0
        if not self.rigidez:
            while True:
                sair_break = False
                self.h = aprox_valor((self.l_b // 5 + self.tentativa_altura) * 5)
                self.d = aprox_valor(self.h - (self.cobrimento + self.pilar_bitola / 2 / 10))
                if self.d >= self.l_b and self.h < self.H:
                    self.h += self.aumentar_altura
                    self.d += self.aumentar_altura
                    sair_break = True
                if self.h > self.H:
                    self.rigidez = True
                    mudanca_tipo = 1
                    self.tentativa_altura = 0
                    texto_para_tipo_sapata_1 = ttk.Label(tela_tipo_sapata, text="Tipo de sapata")
                    texto_para_tipo_sapata_1.grid(column=0, row=0, sticky="w")
                    texto_para_tipo_sapata_2 = ttk.Label(tela_tipo_sapata,
                                                         text="Não é possível ser flexível. Seguintes cálculos adotam a sapata como Rígida.")
                    texto_para_tipo_sapata_2.grid(column=0, row=1, columnspan=2, sticky="w")
                    sair_break = True
                else:
                    self.tentativa_altura += 1
                if sair_break:
                    break

        if not self.rigidez:
            texto_para_tipo_sapata_1 = ttk.Label(tela_tipo_sapata, text="Tipo de sapata")
            texto_para_tipo_sapata_1.grid(column=0, row=0, sticky="w")
            texto_para_tipo_sapata_2 = ttk.Label(tela_tipo_sapata, text="Flexível")
            texto_para_tipo_sapata_2.grid(column=0, row=1, sticky="w")

            texto_altura_1 = ttk.Label(tela_altura_def, text="Altura da sapata")
            texto_altura_1.grid(column=0, row=0, sticky="w")
            texto_altura_2 = ttk.Label(tela_altura_def, text=f"h < H")
            texto_altura_2.grid(column=0, row=1, sticky="w")
            texto_altura_3 = ttk.Label(tela_altura_def,
                                       text=f"h = {self.h} {self.unidades["comprimento"]} < H = {self.H} {self.unidades["comprimento"]}")
            texto_altura_3.grid(column=0, row=2, sticky="w")

            texto_altura_util_1 = ttk.Label(tela_altura_util, text="Altura útil da sapata")
            texto_altura_util_1.grid(column=0, row=0, sticky="w")
            texto_altura_util_2 = ttk.Label(tela_altura_util, text="d = h - (c + ⌀_pil / 2) ≥ l_b")
            texto_altura_util_2.grid(column=0, row=1, sticky="w")
            texto_altura_util_3 = ttk.Label(tela_altura_util,
                                            text=f"d = {self.h} - ({self.cobrimento} + {self.pilar_bitola / 10} / 2) ≥ {self.l_b} {self.unidades["bitola"]}")
            texto_altura_util_3.grid(column=0, row=2, sticky="w")
            texto_altura_util_4 = ttk.Label(tela_altura_util,
                                            text=f"d = {self.h - (self.cobrimento + self.pilar_bitola / 10 / 2)} {self.unidades["comprimento"]} ≥ {self.l_b} {self.unidades["bitola"]}")
            texto_altura_util_4.grid(column=0, row=3, sticky="w")
            if self.aumentar_altura != 0 and self.aumentar_altura is not None:
                texto_altura_util_5 = ttk.Label(tela_altura_util,
                                                text=f"d = {self.d} {self.unidades["comprimento"]} ≥ {self.l_b} {self.unidades["bitola"]}")
                texto_altura_util_5.grid(column=0, row=4, sticky="w")

        if self.rigidez:
            while True:
                self.h = aprox_valor((self.H // 5 + self.tentativa_altura) * 5)
                self.d = aprox_valor(self.h - (self.cobrimento + self.pilar_bitola / 2 / 10))
                if self.d >= self.l_b and self.h >= self.H:
                    self.h += self.aumentar_altura
                    self.d += self.aumentar_altura
                    break
                else:
                    self.tentativa_altura += 1
            try:
                if mudanca_tipo == 0:
                    texto_para_tipo_sapata_1 = ttk.Label(tela_tipo_sapata, text="Tipo de sapata")
                    texto_para_tipo_sapata_1.grid(column=0, row=0, sticky="w")
                    texto_para_tipo_sapata_2 = ttk.Label(tela_tipo_sapata, text="Rígida")
                    texto_para_tipo_sapata_2.grid(column=0, row=1, sticky="w")
            except:
                pass

            texto_altura_1 = ttk.Label(tela_altura_def, text="Altura da sapata")
            texto_altura_1.grid(column=0, row=0, sticky="w")
            texto_altura_2 = ttk.Label(tela_altura_def, text=f"h ≥ H")
            texto_altura_2.grid(column=0, row=1, sticky="w")
            texto_altura_3 = ttk.Label(tela_altura_def,
                                       text=f"h = {self.h} {self.unidades["comprimento"]} ≥ H = {self.H} {self.unidades["comprimento"]}")
            texto_altura_3.grid(column=0, row=2, sticky="w")

            texto_altura_util_1 = ttk.Label(tela_altura_util, text="Altura útil da sapata")
            texto_altura_util_1.grid(column=0, row=0, sticky="w")
            texto_altura_util_2 = ttk.Label(tela_altura_util, text="d = h - (cobrimento + ⌀_pil / 2) ≥ l_b")
            texto_altura_util_2.grid(column=0, row=1, sticky="w")
            texto_altura_util_3 = ttk.Label(tela_altura_util,
                                            text=f"d = {self.h} - ({self.cobrimento} + {self.pilar_bitola / 10} / 2) ≥ {self.l_b} {self.unidades["bitola"]}")
            texto_altura_util_3.grid(column=0, row=2, sticky="w")
            texto_altura_util_4 = ttk.Label(tela_altura_util,
                                            text=f"d = {self.h - (self.cobrimento + self.pilar_bitola / 10 / 2)} {self.unidades["comprimento"]} ≥ {self.l_b} {self.unidades["bitola"]}")
            texto_altura_util_4.grid(column=0, row=3, sticky="w")
            if self.aumentar_altura != 0 and self.aumentar_altura is not None:
                texto_altura_util_5 = ttk.Label(tela_altura_util,
                                                text=f"d = {self.d} {self.unidades["comprimento"]} ≥ {self.l_b} {self.unidades["bitola"]}")
                texto_altura_util_5.grid(column=0, row=4, sticky="w")

        # altura da face vertical
        self.h_0 = aprox_valor(max(self.h / 3, 15))

        separador_5 = ttk.Separator(self.tela_altura, orient="horizontal")
        separador_5.pack(fill="x")

        tela_face_vertical = ttk.Frame(self.tela_altura)
        tela_face_vertical.pack(expand=True, fill="both")

        texto_altura_face_1 = ttk.Label(tela_face_vertical,
                                        text="Altura das faces verticais nas extremidades da sapata")
        texto_altura_face_1.grid(column=0, row=0, sticky="w")
        if self.unidades["comprimento"] == "m":
            texto_altura_face_2 = ttk.Label(tela_face_vertical, text="h_0 = h / 3 ≥ 0.15 m")
            texto_altura_face_2.grid(column=0, row=1, sticky="w")
            texto_altura_face_3 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h} / 3 ≥ 0.15 m")
            texto_altura_face_3.grid(column=0, row=2, sticky="w")
            texto_altura_face_4 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h_0} m ≥ 0.15 m")
            texto_altura_face_4.grid(column=0, row=3, sticky="w")
        elif self.unidades["comprimento"] == "cm":
            texto_altura_face_2 = ttk.Label(tela_face_vertical, text="h_0 = h / 3 ≥ 15 cm")
            texto_altura_face_2.grid(column=0, row=1, sticky="w")
            texto_altura_face_3 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h} / 3 ≥ 15 cm")
            texto_altura_face_3.grid(column=0, row=2, sticky="w")
            texto_altura_face_4 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h_0} cm ≥ 15 cm")
            texto_altura_face_4.grid(column=0, row=3, sticky="w")
        elif self.unidades["comprimento"] == "mm":
            texto_altura_face_2 = ttk.Label(tela_face_vertical, text="h_0 = h / 3 ≥ 150 mm")
            texto_altura_face_2.grid(column=0, row=1, sticky="w")
            texto_altura_face_3 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h} / 3 ≥ 150 mm")
            texto_altura_face_3.grid(column=0, row=2, sticky="w")
            texto_altura_face_4 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h_0} mm ≥ 150 mm")
            texto_altura_face_4.grid(column=0, row=3, sticky="w")

        if self.h_0 % 5 > 0:
            self.h_0 = (self.h_0 // 5) * 5 + 5

        if self.unidades["comprimento"] == "m":
            texto_altura_face_5 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h_0} m")
            texto_altura_face_5.grid(column=0, row=4, sticky="w")
        if self.unidades["comprimento"] == "cm":
            texto_altura_face_5 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h_0} cm")
            texto_altura_face_5.grid(column=0, row=4, sticky="w")
        if self.unidades["comprimento"] == "mm":
            texto_altura_face_5 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h_0} mm")
            texto_altura_face_5.grid(column=0, row=4, sticky="w")

        # ângulo da superfície inclinada
        tg_alfa_a = (self.h - self.h_0) / self.c_a
        tg_alfa_b = (self.h - self.h_0) / self.c_b
        self.alfa_inca = aprox_valor(degrees(atan(tg_alfa_a)))  # maior que 30 tem que botar forma
        self.alfa_incb = aprox_valor(degrees(atan(tg_alfa_b)))  # maior que 30 tem que botar forma

        separador_6 = ttk.Separator(self.tela_altura, orient="horizontal")
        separador_6.pack(fill="x")

        tela_angulo_alfa = ttk.Frame(self.tela_altura)
        tela_angulo_alfa.pack(expand=True, fill="both")

        texto_angulo_alfa_1 = ttk.Label(tela_angulo_alfa, text="Ângulo da superfície inclinada da sapata")
        texto_angulo_alfa_1.grid(column=0, row=0, columnspan=2, sticky="w")
        texto_angulo_alfa_2 = ttk.Label(tela_angulo_alfa, text="tan(α_a) = (h - h_0) / c_a")
        texto_angulo_alfa_2.grid(column=0, row=1, sticky="w")
        texto_angulo_alfa_3 = ttk.Label(tela_angulo_alfa, text=f"tan(α_a) = ({self.h} - {self.h_0}) / {self.c_a}")
        texto_angulo_alfa_3.grid(column=0, row=2, sticky="w")
        texto_angulo_alfa_4 = ttk.Label(tela_angulo_alfa, text=f"α_a = {self.alfa_inca}°")
        texto_angulo_alfa_4.grid(column=0, row=3, sticky="w")
        texto_angulo_alfa_5 = ttk.Label(tela_angulo_alfa, text="tan(α_b) = (h - h_0) / c_b")
        texto_angulo_alfa_5.grid(column=1, row=1, sticky="w")
        texto_angulo_alfa_6 = ttk.Label(tela_angulo_alfa, text=f"tan(α_b) = ({self.h} - {self.h_0}) / {self.c_b}")
        texto_angulo_alfa_6.grid(column=1, row=2, sticky="w")
        texto_angulo_alfa_7 = ttk.Label(tela_angulo_alfa, text=f"α_b = {self.alfa_incb}°")
        texto_angulo_alfa_7.grid(column=1, row=3, sticky="w")
        if self.alfa_inca > 30:
            texto_angulo_alfa_8 = ttk.Label(tela_angulo_alfa, text=f"Necessário colocar forma na direção A")
            texto_angulo_alfa_8.grid(row=4, column=0, sticky="w")
        else:
            texto_angulo_alfa_8 = ttk.Label(tela_angulo_alfa, text=f"Desnecessário colocar forma na direção A")
            texto_angulo_alfa_8.grid(row=4, column=0, sticky="w")
        if self.alfa_incb > 30:
            texto_angulo_alfa_9 = ttk.Label(tela_angulo_alfa, text=f"Necessário colocar forma na direção B")
            texto_angulo_alfa_9.grid(row=4, column=1, sticky="w")
        else:
            texto_angulo_alfa_9 = ttk.Label(tela_angulo_alfa, text=f"Desnecessário colocar forma na direção B")
            texto_angulo_alfa_9.grid(row=4, column=1, sticky="w")


    def equacao_altura(self) -> None:

        # limite de rigidez
        self.H1 = aprox_valor((self.A - self.a) / 3)
        self.H2 = aprox_valor((self.B - self.b) / 3)
        self.H = max(self.H1, self.H2)
"""

# classe que cria imagens de equações
class Imagem_Latex:
    @staticmethod
    def criar_imagem(latex, tamanho=3):
        """ Cria imagens a partir de equações em Latex.

        Exemplo de múltiplas linhas
        latex_imagem = [
            r"\sigma = \frac{P}{A}",
            r"\ \ = \frac{150}{3}",
            r"\ \ = 50\ \mathrm{kPa}"
        ]
        """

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
