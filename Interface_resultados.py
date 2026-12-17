# geral
import tkinter, ttkthemes
from tkinter import ttk
import copy
from math import pi, atan, degrees, radians, sin, cos, isclose

from io import BytesIO
import matplotlib.pyplot as plt
from PIL import Image, ImageTk

# arquivos do programa
import Sistema_barra_rolagem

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
        # inicialização
        self.root = root
        self.aba_notebook = aba_notebook
        self.tradutor = traducao
        self.tradutor.registrar(self.atualizar_texto)
        self.dados_originais = dados
        self.dados = copy.deepcopy(self.dados_originais)     # dados com unidades convertidas
        self.unidades = {"comprimento": "cm", "carga": "kN", "momento": "kN.cm", "tensão": "kN/cm²", "área": "cm²", "bitola": "mm", "casas decimais": 4}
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
        self.P_adm = self.dados[f"sapata_{self.indice_sapata}"]["R_dsolo"]                        # kN/cm²
        # outros
        self.cobrimento = self.dados[f"sapata_{self.indice_sapata}"]["cobrimento"]                  # cm
        # self.bf = self.dados[f"sapata_{self.indice_sapata}"]["bf"]                                  # cm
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

        self.N_sk = 0
        self.S_est = 0
        self.S_sap = 0
        self.B = 0
        self.tentativa_area = 1
        self.A = 0
        self.c_a = 0
        self.c_b = 0
        # endregion

        # region altura
        self.tela_resultados_altura = None
        self.quadro_altura_limite_rigidez = None
        self.texto_titulo_altura_limite_rigidez = None
        self.texto_altura_limite_rigidez_1 = None
        self.texto_altura_limite_rigidez_2 = None
        self.texto_altura_limite_rigidez = None
        self.separador_altura_1 = None
        self.quadro_altura_tipo_sapata = None
        self.texto_titulo_altura_tipo_sapata = None
        self.texto_altura_tipo_sapata = None
        self.separador_altura_2 = None
        self.quadro_altura_ancoragem = None
        self.texto_titulo_altura_ancoragem = None
        self.texto_altura_ancoragem_equacao = None
        self.separador_altura_3 = None
        self.quadro_altura_altura = None
        self.texto_titulo_altura_altura = None
        self.separador_altura_4 = None
        self.quadro_altura_altura_util = None
        self.texto_titulo_altura_altura_util = None
        self.texto_altura_altura_equacao = None
        self.texto_altura_altura_util_equacao = None
        self.separador_altura_5 = None
        self.quadro_altura_face_vert = None
        self.texto_titulo_altura_face_vert = None
        self.texto_altura_face_vert_equacao = None
        self.separador_altura_6 = None
        self.quadro_altura_angulo_alfa = None
        self.texto_titulo_altura_angulo_alfa = None
        self.texto_altura_angulo_alfa_equacao_1 = None
        self.texto_altura_angulo_alfa_equacao_2 = None
        self.texto_altura_angulo_alfa = None

        self.H = None
        self.H1 = None
        self.H2 = None
        self.h = None
        self.d = None
        self.tentativa_altura = 1
        self.h_0 = None
        self.alfa_inca = None
        self.alfa_incb = None
        # endregion

        # region momentos_internos
        self.tela_resultados_momentos_internos = None
        self.p_d = None
        self.x_A = None
        self.x_B = None
        self.M_1Ad = None
        self.M_1Bd = None
        # endregion

        #momentos internos 1 excentricidade
        self.tela_resultados_momentos_uma_excentricidade = None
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

        # detalhamento
        self.tela_detalhamento = None

        #diagonal comprimida
        self.tela_diagonal_comprimida = None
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

        # força cortante
        self.tela_forca_cortante = None

        # tombamento
        self.tela_tombamento = None
        self.M_tomb1 = None
        self.M_tomb2 = None
        self.M_estab1 = None
        self.M_estab2 = None

        # escorregamento
        self.tela_escorregamento = None
        self.quadro_escorregamento = None
        self.texto_escorregamento = None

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
        traduzir = self.tradutor.traduzir                           #.configure(text=traduzir("tela_resultados."))

        # widgets gerais
        self.tela_resultados.configure(text=traduzir("tela_resultados.titulo_tela_resultados"))
        self.botao_voltar.configure(text=traduzir("tela_resultados.botao_voltar"))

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
        self.tela_resultados_altura.configure(text=traduzir("tela_resultados.altura_sapata"))
        self.texto_titulo_altura_limite_rigidez.configure(text=traduzir("tela_resultados.limite_rigidez"))
        self.texto_titulo_altura_tipo_sapata.configure(text=traduzir("tela_resultados.tipo_sapata"))
        self.texto_titulo_altura_ancoragem.configure(text=traduzir("tela_resultados.comprimento_ancoragem"))
        self.texto_titulo_altura_altura.configure(text=traduzir("tela_resultados.altura_sapata"))
        self.texto_titulo_altura_altura_util.configure(text=traduzir("tela_resultados.altura_util_sapata"))
        self.texto_titulo_altura_face_vert.configure(text=traduzir("tela_resultados.altura_face_vertical"))
        self.texto_titulo_altura_angulo_alfa.configure(text=traduzir("tela_resultados.altura_angulo_sup_incl"))
        if self.alfa_inca > 30:
            self.texto_altura_angulo_alfa.configure(text=f"{traduzir('tela_resultados.altura_angulo_sup_incl_nec')} A")
        else:
            self.texto_altura_angulo_alfa.configure(text=f"{traduzir('tela_resultados.altura_angulo_sup_incl_desnec')} A")
        if self.alfa_incb > 30:
            self.texto_altura_angulo_alfa.configure(text=f"{traduzir('tela_resultados.altura_angulo_sup_incl_nec')} B")
        else:
            self.texto_altura_angulo_alfa.configure(text=f"{traduzir('tela_resultados.altura_angulo_sup_incl_desnec')} B")


        if self.alfa_inca > 30:
            if self.alfa_incb > 30:
                self.texto_altura_angulo_alfa.configure(text=f"{traduzir('tela_resultados.altura_angulo_sup_incl_nec')} A. {traduzir('tela_resultados.altura_angulo_sup_incl_nec')} B.")
            else:
                self.texto_altura_angulo_alfa.configure(text=f"{traduzir('tela_resultados.altura_angulo_sup_incl_nec')} A. {traduzir('tela_resultados.altura_angulo_sup_incl_desnec')} B.")
        else:
            if self.alfa_incb > 30:
                self.texto_altura_angulo_alfa.configure(text=f"{traduzir('tela_resultados.altura_angulo_sup_incl_desnec')} A. {traduzir('tela_resultados.altura_angulo_sup_incl_nec')} B.")
            else:
                self.texto_altura_angulo_alfa.configure(text=f"{traduzir('tela_resultados.altura_angulo_sup_incl_desnec')} A. {traduzir('tela_resultados.altura_angulo_sup_incl_desnec')} B.")

        # endregion

        if self.M_a == 0 and self.M_b == 0:
            # region widgets dos momentos internos
            self.tela_resultados_momentos_internos.configure(text=traduzir("tela_resultados.momentos_internos"))
            self.texto_titulo_momentos_internos_limites.configure(text=traduzir("tela_resultados.momentos_internos_limites"))
            if 0.5 <= self.c_a / self.h <= 2:
                self.texto_momentos_internos_limites.configure(text=traduzir("tela_resultados.momentos_internos_limites_ok"))
                self.texto_titulo_momentos_internos_pressao_solo.configure(text=traduzir("tela_resultados.momentos_internos_pressao_solo"))
                self.texto_titulo_momentos_internos_distancia_referencia.configure(text=traduzir("tela_resultados.momentos_internos_distancia_referencia"))
                self.texto_titulo_momentos_internos_momento_referencia.configure(text=traduzir("tela_resultados.momentos_internos_momentos_referencia"))
            elif 0.5 > self.c_a / self.h:
                self.texto_momentos_internos_limites.configure(text=traduzir("tela_resultados.momentos_internos_limites_nao_ok"))
            elif self.c_a / self.h > 2:
                self.texto_momentos_internos_limites.configure(text=traduzir("tela_resultados.momentos_internos_limites_nao_ok"))
            # endregion

        elif (self.M_a != 0 and self.M_b == 0) or (self.M_a == 0 and self.M_b != 0):
            # region widgets dos momentos internos com uma excentricidade
            self.tela_resultados_momentos_uma_excentricidade.configure(text=traduzir("tela_resultados.momentos_internos"))
            self.texto_titulo_momentos_uma_excentricidade_limites.configure(text=traduzir("tela_resultados.momentos_internos_limites"))
            if 0.5 <= self.c_a / self.h <= 2:
                self.texto_momentos_uma_excentricidade_limites.configure(text=traduzir("tela_resultados.momentos_internos_limites_ok"))

                self.texto_titulo_momentos_uma_excentricidade_limite_exc.configure(text=traduzir("tela_resultados.momentos_uma_excentricidade_limite_exc"))
                self.texto_titulo_momentos_uma_excentricidade_excentricidade.configure(text=traduzir("tela_resultados.momentos_uma_excentricidade_excentricidade"))
                self.texto_titulo_momentos_uma_excentricidade_verificacao.configure(text=traduzir("tela_resultados.verificacao"))
                self.texto_titulo_momentos_uma_excentricidade_tensoes.configure(text=traduzir("tela_resultados.momentos_uma_excentricidade_tensao"))
                if self.rigidez:
                    self.texto_titulo_momentos_uma_excentricidade_pressao.configure(text=traduzir("tela_resultados.momentos_internos_pressao_solo"))
                    self.texto_titulo_momentos_uma_excentricidade_distancia.configure(text=traduzir("tela_resultados.momentos_internos_distancia_referencia"))
                    self.texto_titulo_momentos_uma_excentricidade_momento.configure(text=traduzir("tela_resultados.momentos_internos_momentos_referencia"))
                elif not self.rigidez:
                    self.texto_titulo_momentos_uma_excentricidade_pressao.configure(text=traduzir("tela_resultados.momentos_internos_pressao_solo"))
                    self.texto_titulo_momentos_uma_excentricidade_momento.configure(text=traduzir("tela_resultados.momentos_uma_excentricidade_momentos_max"))
                    self.texto_titulo_momentos_uma_excentricidade_forca.configure(text=traduzir("tela_resultados.momentos_uma_excentricidade_forca_normal"))
                    self.texto_titulo_momentos_uma_excentricidade_cortante.configure(text=traduzir("tela_resultados.momentos_uma_excentricidade_cortante"))
            elif 0.5 > self.c_a / self.h:
                self.texto_momentos_uma_excentricidade_limites.configure(text=traduzir("tela_resultados.momentos_internos_limites_nao_ok"))
            elif self.c_a / self.h > 2:
                self.texto_momentos_uma_excentricidade_limites.configure(text=traduzir("tela_resultados.momentos_internos_limites_nao_ok"))
            # endregion

        elif self.M_a != 0 and self.M_b != 0:
            # region tensões na base
            self.tela_tensoes_base.configure(text=traduzir("tela_resultados.tensoes_base"))
            self.texto_titulo_excentricidades.configure(text=traduzir("tela_resultados.tensoes_base_excentricidades"))
            self.texto_titulo_abaco.configure(text=traduzir("tela_resultados.tensoes_base_abaco"))
            self.texto_titulo_tensoes_vertices.configure(text=traduzir("tela_resultados.tensoes_base_vertices"))
            # endregion

            # region momentos internos com duas excentricidades
            self.tela_momentos_internos_2_excentricidade.configure(text=traduzir("tela_resultados.momentos_duas_exc"))
            self.texto_titulo_ceb70.configure(text=traduzir("tela_resultados.momentos_duas_exc_limites"))
            if 0.5 <= self.c_a / self.h <= 2:
                self.texto_ceb70_ok.configure(text=traduzir("tela_resultados.momentos_duas_exc_limites_ok"))
                if self.rigidez:
                    self.texto_titulo_pressao_solo.configure(text=traduzir("tela_resultados.momentos_duas_exc_pressao"))
                    self.texto_titulo_distancia_s1.configure(text=traduzir("tela_resultados.momentos_duas_exc_distancia"))
                    self.texto_titulo_momentos_s1.configure(text=traduzir("tela_resultados.momentos_duas_exc_momentos"))

                elif not self.rigidez:
                    self.texto_titulo_pressao_solo.configure(text=traduzir("tela_resultados.momentos_duas_exc_pressao"))
                    self.texto_titulo_forca_normal.configure(text=traduzir("tela_resultados.momentos_duas_exc_forca"))
                    self.texto_titulo_momentos_maximos.configure(text=traduzir("tela_resultados.momentos_duas_exc_momentos_max"))

            elif 0.5 > self.c_a / self.h:
                self.texto_ceb70_ok.configure(text=traduzir("tela_resultados.momentos_duas_exc_limites_nao_ok"))
            elif self.c_a / self.h > 2:
                self.texto_ceb70_ok.configure(text=traduzir("tela_resultados.momentos_duas_exc_limites_nao_ok"))
            # endregion

        # region armadura
        self.tela_armadura.configure(text=traduzir("tela_resultados.armadura"))
        self.texto_titulo_area_armadura.configure(text=traduzir("tela_resultados.armadura_area"))
        self.texto_titulo_area_metro.configure(text=traduzir("tela_resultados.armadura_area_metro"))
        self.texto_titulo_numero_barras.configure(text=traduzir("tela_resultados.armadura_barras"))
        self.texto_titulo_taxa_armadura.configure(text=traduzir("tela_resultados.armadura_taxa"))
        self.texto_titulo_espacamento.configure(text=traduzir("tela_resultados.armadura_esp"))
        self.texto_titulo_ancoragem.configure(text=traduzir("tela_resultados.armadura_ancoragem"))
        # endregion

        # region detalhamento
        self.tela_detalhamento.configure(text=traduzir("tela_resultados.detalhamento"))
        # endregion

        # region diagonal comprimida
        # superfície C'
        self.tela_diagonal_comprimida.configure(text=traduzir("tela_resultados.diagonal"))
        self.tela_C_linha.configure(text=traduzir("tela_resultados.diagonal_crit_c'"))
        self.texto_titulo_distancia_a.configure(text=traduzir("tela_resultados.diagonal_dist_a'"))
        self.texto_titulo_area_C_linha.configure(text=traduzir("tela_resultados.diagonal_area_c'"))
        self.texto_titulo_forca_reduzida.configure(text=traduzir("tela_resultados.diagonal_forca_reduzida"))
        self.texto_titulo_perimetro_C_linha.configure(text=traduzir("tela_resultados.diagonal_perimetro_c'"))
        self.texto_titulo_altura_util_C_linha.configure(text=traduzir("tela_resultados.diagonal_altura_util"))
        if self.M_a == 0 and self.M_b == 0:
            self.texto_titulo_tensao_atuante_C_linha.configure(text=traduzir("tela_resultados.diagonal_tensao_cisa"))
        if self.M_a != 0:
            self.texto_titulo_tensao_atuante_A.configure(text=traduzir("tela_resultados.diagonal_tensao_cisa_ma"))
        if self.M_b != 0:
            self.texto_titulo_tensao_atuante_B.configure(text=traduzir("tela_resultados.diagonal_tensao_cisa_mb"))
        self.texto_titulo_taxa_geometrica.configure(text=traduzir("tela_resultados.diagonal_taxa_geo"))
        self.texto_titulo_coeficiente_escala.configure(text=traduzir("tela_resultados.diagonal_coef_escala"))
        self.texto_titulo_resistencia_concreto.configure(text=traduzir("tela_resultados.diagonal_resist_conc"))
        self.texto_titulo_tensao_resistente.configure(text=traduzir("tela_resultados.diagonal_tensao_resist"))
        self.texto_titulo_verificacao_C_linha.configure(text=traduzir("tela_resultados.diagonal_ver"))
        if self.M_a == 0 and self.M_b == 0:
            if self.tau_Sd1 <= self.tau_Rd1:
                self.texto_resultado_verificacao_sem_momento.configure(text=traduzir("tela_resultados.diagonal_ver_ok"))
            else:
                self.texto_resultado_verificacao_sem_momento.configure(text=traduzir("tela_resultados.diagonal_ver_nao_ok"))
        if self.M_a != 0:
            if self.tau_Sd1A <= self.tau_Rd1:
                self.texto_resultado_verificacao_Ma.configure(text=traduzir("tela_resultados.diagonal_ver_ok"))
            else:
                self.texto_resultado_verificacao_Ma.configure(text=traduzir("tela_resultados.diagonal_ver_nao_ok"))
        if self.M_b != 0:
            if self.tau_Sd1B <= self.tau_Rd1:
                self.texto_resultado_verificacao_Mb.configure(text=traduzir("tela_resultados.diagonal_ver_ok"))
            else:
                self.texto_resultado_verificacao_Mb.configure(text=traduzir("tela_resultados.diagonal_ver_nao_ok"))
        # superficie C
        self.tela_superficie_C.configure(text=traduzir("tela_resultados.diagonal_crit_c"))
        self.texto_titulo_perimetro_C.configure(text=traduzir("tela_resultados.diagonal_perimetro_c"))
        self.texto_titulo_tensao_atuante_C.configure(text=traduzir("tela_resultados.diagonal_tensao_cisa"))
        self.texto_titulo_tensao_resistente_C.configure(text=traduzir("tela_resultados.diagonal_tensao_resist"))
        self.texto_titulo_verificacao_superficie_C.configure(text=traduzir("tela_resultados.diagonal_ver"))
        if self.tau_Sd <= self.tau_Rd2:
            self.texto_resultado_superficie_C.configure(text=traduzir("tela_resultados.diagonal_ver_c_ok"))
        else:
            self.texto_resultado_superficie_C.configure(text=traduzir("tela_resultados.diagonal_ver_c_nao_ok"))
        # endregion

        # region força cortante
        if not self.rigidez:          # sapata flexível
            self.tela_forca_cortante.configure(text=traduzir("tela_resultados.cortante"))
            self.texto_titulo_forca_cortante.configure(text=traduzir("tela_resultados.cortante_forca"))
            self.texto_titulo_tensao_resistente.configure(text=traduzir("tela_resultados.cortante_resist"))
            self.texto_titulo_coeficiente_k.configure(text=traduzir("tela_resultados.cortante_k"))
            self.texto_titulo_taxa_armadura.configure(text=traduzir("tela_resultados.cortante_armadura"))
            self.texto_titulo_tensao_inicial.configure(text=traduzir("tela_resultados.cortante_tensao_i"))
            self.texto_titulo_resistencia_cisalhamento.configure(text=traduzir("tela_resultados.cortante_resist_cis"))
            self.texto_titulo_verificacao_cisalhamento.configure(text=traduzir("tela_resultados.cortante_verif"))

            tau_Rd = aprox_valor(0.25 * self.f_ctd)
            if self.unidades["comprimento"] == "m":
                k = 1.6 - self.d
            elif self.unidades["comprimento"] == "cm":
                k = 1.6 - self.d / 100
            else:
                k = 1.6 - self.d / 1000
            k = abs(k)
            k = max(k, 1)
            area_bitola = ((self.bitola_sapata / 10 / 2) ** 2) * pi
            rho_1A = max(aprox_valor(self.barras_A * area_bitola / (100 * self.d)), 0.02)
            rho_1B = max(aprox_valor(self.barras_B * area_bitola / (100 * self.d)), 0.02)
            V_rd1A = aprox_valor((tau_Rd * k * (1.2 + 40 * rho_1A)) * 100 * self.d)
            V_rd1B = aprox_valor((tau_Rd * k * (1.2 + 40 * rho_1B)) * 100 * self.d)
            if self.A >= 5 * self.d:
                if self.V_Ad <= V_rd1A:
                    self.texto_resultado_verificacao_A.configure(text=traduzir("tela_resultados.cortante_ok"))
                else:
                    self.texto_resultado_verificacao_A.configure(text=traduzir("tela_resultados.cortante_nao_ok"))
            if self.B >= 5 * self.d:
                if self.V_Bd <= V_rd1B:
                    self.texto_resultado_verificacao_B.configure(text=traduzir("tela_resultados.cortante_ok"))
                else:
                    self.texto_resultado_verificacao_B.configure(text=traduzir("tela_resultados.cortante_nao_ok"))
        # endregion

        if self.bitola_sapata >= 25:
            # region fendilhamento
            self.tela_fendilhamento.configure(text=traduzir("tela_resultados.fendilhamento"))
            self.texto_titulo_fendilhamento_forca.configure(text=traduzir("tela_resultados.fendilhamento_forca"))
            self.texto_titulo_fendilhamento_resistencia.configure(text=traduzir("tela_resultados.fendilhamento_resist"))
            self.texto_titulo_fendilhamento_verificacao.configure(text=traduzir("tela_resultados.fendilhamento_verif"))

            if self.M_a == 0 and self.M_b == 0:
                tensao_max = self.p_d
            else:
                tensao_max = self.sigma1
            # força de fendilhamento
            N_sd = aprox_valor(self.gama_f * self.S_sap * tensao_max)
            F_rd_teorico = self.a_p * self.b_p * self.f_cd * (self.S_sap / (self.a_p * self.b_p)) ** 0.5
            F_rd_limite = 3.3 * self.f_cd * self.a_p * self.b_p
            F_rd = F_rd_teorico if F_rd_teorico <= F_rd_limite else F_rd_limite
            F_rd = aprox_valor(F_rd)
            verificacao_fendilhamento = N_sd <= F_rd
            if verificacao_fendilhamento:
                self.texto_resultado_fendilhamento.configure(text=traduzir("tela_resultados.fendilhamento_ok"))
            else:
                self.texto_resultado_fendilhamento.configure(text=traduzir("tela_resultados.fendilhamento_recomendacao"))
            # endregion

        # region tombamento
        self.tela_tombamento.configure(text=traduzir("tela_resultados.tombamento"))
        self.texto_titulo_tombamento_momento.configure(text=traduzir("tela_resultados.tombamento_momento"))
        self.texto_titulo_tombamento_estabilizador.configure(text=traduzir("tela_resultados.tombamento_estab"))
        self.texto_titulo_tombamento_verificacao.configure(text=traduzir("tela_resultados.tombamento_verif"))
        verificacao_A = self.M_tomb1 * 1.5 <= self.M_estab1
        verificacao_B = self.M_tomb2 * 1.5 <= self.M_estab2
        if verificacao_A:
            self.texto_tombamento_resultado_verificacao_A.configure(text=traduzir("tela_resultados.tombamento_ok"))
        elif not verificacao_A:
            self.texto_tombamento_resultado_verificacao_A.configure(text=traduzir("tela_resultados.tombamento_nao_ok"))
        if verificacao_B:
            self.texto_tombamento_resultado_verificacao_B.configure(text=traduzir("tela_resultados.tombamento_ok"))
        if not verificacao_B:
            self.texto_tombamento_resultado_verificacao_B.configure(text=traduzir("tela_resultados.tombamento_nao_ok"))
        if not verificacao_A or not verificacao_B:
            self.texto_recomendacao_tombamento.configure(text=traduzir("tela_resultados.tombamento_recomendacao"))
        # endregion

        # region escorregamento
        self.tela_escorregamento.configure(text=traduzir("tela_resultados.escorregamento"))
        self.texto_escorregamento.configure(text=traduzir("tela_resultados.escorregamento_ver"))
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
        # define a tela de resultados - Base
        if self.tela_resultados_base:
            self.tela_resultados_base.destroy()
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
            self.N_sk = aprox_valor(self.k_maj * self.N_k)
            latex_base_carga_vertical: list = [
                r"N_{sk} = k_{maj} \cdot N_k",
                rf"N_{{sk}} = {self.k_maj} \cdot {self.N_k}",
                rf"N_{{sk}} = {self.N_sk} \ \mathrm{{{self.unidades["carga"]}}}"
            ]
        else:
            self.N_sk = aprox_valor(self.k_maj * self.N_gk + self.N_qk)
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
        
        self.S_est = aprox_valor(self.N_sk / self.P_adm)
        latex_base_estimativa_area: list = [
            r"S_{est} = \dfrac{N_{sk}}{P_{adm}}",
            rf"S_{{est}} = \dfrac{{{self.N_sk}}}{{{self.P_adm}}}",
            rf"S_{{est}} = {self.S_est} \ \mathrm{{{self.unidades["área"]}}}"
        ]
        imagem_base_estimativa_area = Imagem_Latex.criar_imagem(latex_base_estimativa_area)
        self.texto_base_estimativa_area_equacao = ttk.Label(self.quadro_base_estimativa_area, image=imagem_base_estimativa_area)
        self.texto_base_estimativa_area_equacao.image = imagem_base_estimativa_area
        self.texto_base_estimativa_area_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

        self.separador_base_2 = ttk.Separator(self.tela_resultados_base, orient="horizontal")
        self.separador_base_2.pack(fill="x")

        while True:
            if self.balanco_igual:
                # lado 2
                self.B = aprox_valor(0.5 * (self.b_p - self.a_p) + (0.25 * (self.b_p - self.a_p) ** 2 + self.S_est) ** 0.5)
                self.B = (self.B // 5 + self.tentativa_area) * 5
                if self.B < 60:
                    self.B = 60
                # lado 1
                self.A = self.B - self.b_p + self.a_p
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
                break
            else:
                self.tentativa_area += 1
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

        # Base - lado 2
        self.quadro_base_lado_2_sapata = ttk.Frame(self.tela_resultados_base, padding=5)
        self.quadro_base_lado_2_sapata.pack(expand=True, fill="both", anchor="n")
        self.texto_titulo_base_lado_2_sapata = ttk.Label(self.quadro_base_lado_2_sapata)
        self.texto_titulo_base_lado_2_sapata.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
        if self.balanco_igual:
            latex_base_lado_2: list = [
                r"B = \dfrac{b_p - a_p}{2} + \sqrt{\dfrac{(b_p - a_p)^2}{4} + S_{est}}",
                rf"B = \dfrac{{{self.b_p} - {self.a_p}}}{{2}} + \sqrt{{\dfrac{{({self.b_p} - {self.a_p})^2}}{{4}}  + {self.S_est}}}",
                rf"B = {aprox_valor(0.5 * (self.b_p - self.a_p) + (0.25 * (self.b_p - self.a_p) ** 2 + self.S_est) ** 0.5)} \ \mathrm{{{self.unidades["comprimento"]}}}",
                rf"B = {self.B} \ \mathrm{{{self.unidades["comprimento"]}}}"
            ]
        else:
            latex_base_lado_2: list = [
                r"B = \sqrt{\dfrac{S_{est}}{R}}",
                rf"B = \sqrt{{\dfrac{{{self.S_est}}}{{{self.R}}}}}",
                rf"B = {aprox_valor((self.S_est / self.R) ** 0.5)} \ \mathrm{{{self.unidades["comprimento"]}}}",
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
                r"A = B - b_p + a_p",
                rf"A = {self.B} - {self.b_p} + {self.a_p}",
                rf"A = {self.B - self.b_p + self.a_p} \ \mathrm{{{self.unidades["comprimento"]}}}",
                rf"A = {self.A} \ \mathrm{{{self.unidades["comprimento"]}}}"
            ]
        else:
            latex_base_lado_1: list = [
                r"A = B \cdot R",
                rf"A = {self.B} \cdot {self.R}",
                rf"A = {self.B * self.R} \ \mathrm{{{self.unidades["comprimento"]}}}"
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
            rf"S_{{sap}} = {self.S_sap} \ \mathrm{{{self.unidades["área"]}}} \ ≥ \ S_{{est}} = {self.S_est}"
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
        
        self.c_a = (self.A - self.a_p) / 2
        self.c_b = (self.B - self.b_p) / 2
        latex_base_abas: list = [
            r"c_a = \dfrac{A - a_p}{2}",
            rf"c_a = \dfrac{{{self.A} - {self.a_p}}}{{2}}",
            rf"c_a = {self.c_a} \ \mathrm{{{self.unidades["comprimento"]}}}",
        ]
        latex_base_abas_2: list = [
            r"c_b = \dfrac{B - b_p}{2}",
            rf"c_b = \dfrac{{{self.B} - {self.b_p}}}{{2}}",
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

    def altura(self):
        traduzir = self.tradutor.traduzir                           # .configure(text=traduzir("tela_resultados."))
        # define a tela de resultados - Altura
        if self.tela_resultados_altura:
            self.tela_resultados_altura.destroy()
        self.tela_resultados_altura = ttk.Labelframe(self.tela_lateral_scroll.inner, padding=5)
        self.tela_resultados_altura.pack(expand=True, fill="both", anchor="n")
        # configurações
        padx, pady = 5, 3
        
        # region limite de rigidez
        self.H1 = aprox_valor((self.A - self.a_p) / 3)
        self.H2 = aprox_valor((self.B - self.b_p) / 3)
        self.H = max(self.H1, self.H2)

        self.quadro_altura_limite_rigidez = ttk.Frame(self.tela_resultados_altura, padding=5)
        self.quadro_altura_limite_rigidez.pack(expand=True, fill="both", anchor="n")
        self.quadro_altura_limite_rigidez.columnconfigure(0, weight=1)
        self.quadro_altura_limite_rigidez.columnconfigure(1, weight=1)

        self.texto_titulo_altura_limite_rigidez = ttk.Label(self.quadro_altura_limite_rigidez)
        self.texto_titulo_altura_limite_rigidez.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
        latex_altura_limite_rigidez_1: list = [
            r"H_1 = \dfrac{A - a_p}{3}",
            rf"H_1 = \dfrac{{{self.A} - {self.a_p}}}{{3}}",
            rf"H_1 = {self.H1} \ \mathrm{{{self.unidades["comprimento"]}}}"
        ]
        latex_altura_limite_rigidez_2: list = [
            r"H_2 = \dfrac{B - b_p}{3}",
            rf"H_2 = \dfrac{{{self.B} - {self.b_p}}}{{3}}",
            rf"H_2 = {self.H2} \ \mathrm{{{self.unidades["comprimento"]}}}"
        ]
        latex_altura_limite_rigidez: list = [
            rf"H = {self.H} \ \mathrm{{{self.unidades["comprimento"]}}}"
        ]

        imagem_altura_limite_rigidez_1 = Imagem_Latex.criar_imagem(latex_altura_limite_rigidez_1)
        self.texto_altura_limite_rigidez_1 = ttk.Label(self.quadro_altura_limite_rigidez, image=imagem_altura_limite_rigidez_1)
        self.texto_altura_limite_rigidez_1.image = imagem_altura_limite_rigidez_1
        self.texto_altura_limite_rigidez_1.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

        imagem_altura_limite_rigidez_2 = Imagem_Latex.criar_imagem(latex_altura_limite_rigidez_2)
        self.texto_altura_limite_rigidez_2 = ttk.Label(self.quadro_altura_limite_rigidez, image=imagem_altura_limite_rigidez_2)
        self.texto_altura_limite_rigidez_2.image = imagem_altura_limite_rigidez_2
        self.texto_altura_limite_rigidez_2.grid(column=1, row=1, sticky="w", padx=padx, pady=pady)

        imagem_altura_limite_rigidez = Imagem_Latex.criar_imagem(latex_altura_limite_rigidez)
        self.texto_altura_limite_rigidez = ttk.Label(self.quadro_altura_limite_rigidez, image=imagem_altura_limite_rigidez)
        self.texto_altura_limite_rigidez.image = imagem_altura_limite_rigidez
        self.texto_altura_limite_rigidez.grid(column=0, row=2, sticky="w", padx=padx, pady=pady)
        # endregion

        self.separador_altura_1 = ttk.Separator(self.tela_resultados_altura, orient="horizontal")
        self.separador_altura_1.pack(fill="x")

        # region tipo de sapata e ancoragem
        self.l_b =aprox_valor(0.7 * self.ancoragem(self.pilar_bitola)/10)

        self.quadro_altura_tipo_sapata = ttk.Frame(self.tela_resultados_altura, padding=5)
        self.quadro_altura_tipo_sapata.pack(expand=True, fill="both", anchor="n")
        self.texto_titulo_altura_tipo_sapata = ttk.Label(self.quadro_altura_tipo_sapata)
        self.texto_titulo_altura_tipo_sapata.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
        self.texto_altura_tipo_sapata = ttk.Label(self.quadro_altura_tipo_sapata)
        self.texto_altura_tipo_sapata.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

        self.separador_altura_2 = ttk.Separator(self.tela_resultados_altura, orient="horizontal")
        self.separador_altura_2.pack(fill="x")

        self.quadro_altura_ancoragem = ttk.Frame(self.tela_resultados_altura, padding=5)
        self.quadro_altura_ancoragem.pack(expand=True, fill="both", anchor="n")
        self.texto_titulo_altura_ancoragem = ttk.Label(self.quadro_altura_ancoragem)
        self.texto_titulo_altura_ancoragem.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
        latex_altura_ancoragem: list = [
            r"l_{b,nec} = 0.7 \cdot l_b",
            rf"l_{{b,nec}} = 0.7 \cdot {self.ancoragem(self.pilar_bitola)/10}",
            rf"l_{{b,nec}} = {self.l_b} \ \mathrm{{{self.unidades["comprimento"]}}}"
        ]
        imagem_altura_ancoragem = Imagem_Latex.criar_imagem(latex_altura_ancoragem)
        self.texto_altura_ancoragem_equacao = ttk.Label(self.quadro_altura_ancoragem, image=imagem_altura_ancoragem)
        self.texto_altura_ancoragem_equacao.image = imagem_altura_ancoragem
        self.texto_altura_ancoragem_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)
        # endregion

        self.separador_altura_3 = ttk.Separator(self.tela_resultados_altura, orient="horizontal")
        self.separador_altura_3.pack(fill="x")

        # region altura e altura útil
        self.quadro_altura_altura = ttk.Frame(self.tela_resultados_altura, padding=5)
        self.quadro_altura_altura.pack(expand=True, fill="both", anchor="n")
        self.texto_titulo_altura_altura = ttk.Label(self.quadro_altura_altura)
        self.texto_titulo_altura_altura.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)

        self.separador_altura_4 = ttk.Separator(self.tela_resultados_altura, orient="horizontal")
        self.separador_altura_4.pack(fill="x")

        self.quadro_altura_altura_util = ttk.Frame(self.tela_resultados_altura, padding=5)
        self.quadro_altura_altura_util.pack(expand=True, fill="both", anchor="n")
        self.texto_titulo_altura_altura_util = ttk.Label(self.quadro_altura_altura_util)
        self.texto_titulo_altura_altura_util.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)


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
                    self.texto_altura_tipo_sapata.configure(text=traduzir("tela_resultados.tipo_sapata_nao_pode_flexivel"))
                    sair_break = True
                else:
                    self.tentativa_altura += 1
                if sair_break:
                    break

        if not self.rigidez:
            self.texto_altura_tipo_sapata.configure(text=traduzir("tela_resultados.tipo_sapata_flexivel"))

            latex_altura_altura: list = [
                r"h \ < \ H",
                rf"h = {self.h} \ \mathrm{{{self.unidades["comprimento"]}}} \ < \ H = {self.H} \ \mathrm{{{self.unidades["comprimento"]}}}"
            ]
            imagem_altura_altura = Imagem_Latex.criar_imagem(latex_altura_altura)
            self.texto_altura_altura_equacao = ttk.Label(self.quadro_altura_altura, image=imagem_altura_altura)
            self.texto_altura_altura_equacao.image = imagem_altura_altura
            self.texto_altura_altura_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

            latex_altura_altura_util: list = [
                r"d = h - \left ( c + \dfrac{\phi_{pil}}{2} \right ) \ ≥ \ l_b",
                rf"d = {self.h} - \left ( {self.cobrimento} + \dfrac{{{self.pilar_bitola / 10}}}{{2}} \right ) \ ≥ \ {self.l_b} \ \mathrm{{{self.unidades["comprimento"]}}}",
                rf"d = {self.d} \ \mathrm{{{self.unidades["comprimento"]}}} \ ≥ \ {self.l_b} \ \mathrm{{{self.unidades["comprimento"]}}}"
            ]
            imagem_altura_altura_util = Imagem_Latex.criar_imagem(latex_altura_altura_util)
            self.texto_altura_altura_util_equacao = ttk.Label(self.quadro_altura_altura_util, image=imagem_altura_altura_util)
            self.texto_altura_altura_util_equacao.image = imagem_altura_altura_util
            self.texto_altura_altura_util_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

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
                    self.texto_altura_tipo_sapata.configure(text=traduzir("tela_resultados.tipo_sapata_rigida"))
            except KeyError:
                pass

            latex_altura_altura: list = [
                r"h \ ≥ \ H",
                rf"h = {self.h} \ \mathrm{{{self.unidades["comprimento"]}}} \ ≥ \ H = {self.H} \ \mathrm{{{self.unidades["comprimento"]}}}"
            ]
            imagem_altura_altura = Imagem_Latex.criar_imagem(latex_altura_altura)
            self.texto_altura_altura_equacao = ttk.Label(self.quadro_altura_altura, image=imagem_altura_altura)
            self.texto_altura_altura_equacao.image = imagem_altura_altura
            self.texto_altura_altura_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

            latex_altura_altura_util: list = [
                r"d = h - \left ( c + \dfrac{\phi_{pil}}{2} \right ) \ ≥ \ l_b",
                rf"d = {self.h} - \left ( {self.cobrimento} + \dfrac{{{self.pilar_bitola / 10}}}{{2}} \right ) \ ≥ \ {self.l_b} \ \mathrm{{{self.unidades["comprimento"]}}}",
                rf"d = {self.d} \ \mathrm{{{self.unidades["comprimento"]}}} \ ≥ \ {self.l_b} \ \mathrm{{{self.unidades["comprimento"]}}}"
            ]
            imagem_altura_altura_util = Imagem_Latex.criar_imagem(latex_altura_altura_util)
            self.texto_altura_altura_util_equacao = ttk.Label(self.quadro_altura_altura_util, image=imagem_altura_altura_util)
            self.texto_altura_altura_util_equacao.image = imagem_altura_altura_util
            self.texto_altura_altura_util_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)
        # endregion

        self.separador_altura_5 = ttk.Separator(self.tela_resultados_altura, orient="horizontal")
        self.separador_altura_5.pack(fill="x")

        # region altura da face vertical
        self.quadro_altura_face_vert = ttk.Frame(self.tela_resultados_altura, padding=5)
        self.quadro_altura_face_vert.pack(expand=True, fill="both", anchor="n")
        self.texto_titulo_altura_face_vert = ttk.Label(self.quadro_altura_face_vert)
        self.texto_titulo_altura_face_vert.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)

        self.h_0 = aprox_valor(max(self.h / 3, 15))
        if self.h_0 % 5 > 0:
            self.h_0 = (self.h_0 // 5) * 5 + 5

        if self.unidades["comprimento"] == "m":
            latex_altura_face_vert: list = [
                r"h_0 = \dfrac{h}{3} \ ≥ \ 0.15 m",
                rf"h_0 = \dfrac{{{self.h}}}{{3}} \ ≥ \ 0.15 m",
                rf"h_0 = {aprox_valor(max(self.h / 3, 0.15))} \ \mathrm{{{self.unidades["comprimento"]}}} \ ≥ \ 0.15 m",
                rf"h_0 = {self.h_0} \ \mathrm{{{self.unidades["comprimento"]}}}"
            ]
        elif self.unidades["comprimento"] == "cm":
            latex_altura_face_vert: list = [
                r"h_0 = \dfrac{h}{3} \ ≥ \ 15 cm",
                rf"h_0 = \dfrac{{{self.h}}}{{3}} \ ≥ \ 15 cm",
                rf"h_0 = {aprox_valor(max(self.h / 3, 15))} \ \mathrm{{{self.unidades["comprimento"]}}} \ ≥ \ 15 cm",
                rf"h_0 = {self.h_0} \ \mathrm{{{self.unidades["comprimento"]}}}"
            ]
        elif self.unidades["comprimento"] == "mm":
            latex_altura_face_vert: list = [
                r"h_0 = \dfrac{h}{3} \ ≥ \ 150 mm",
                rf"h_0 = \dfrac{{{self.h}}}{{3}} \ ≥ \ 150 mm",
                rf"h_0 = {aprox_valor(max(self.h / 3, 150))} \ \mathrm{{{self.unidades["comprimento"]}}} \ ≥ \ 150 mm",
                rf"h_0 = {self.h_0} \ \mathrm{{{self.unidades["comprimento"]}}}"
            ]
        imagem_altura_face_vert = Imagem_Latex.criar_imagem(latex_altura_face_vert)
        self.texto_altura_face_vert_equacao = ttk.Label(self.quadro_altura_face_vert, image=imagem_altura_face_vert)
        self.texto_altura_face_vert_equacao.image = imagem_altura_face_vert
        self.texto_altura_face_vert_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)
        # endregion

        self.separador_altura_6 = ttk.Separator(self.tela_resultados_altura, orient="horizontal")
        self.separador_altura_6.pack(fill="x")

        # region ângulo da superfície inclinada
        tg_alfa_a = (self.h - self.h_0) / self.c_a
        tg_alfa_b = (self.h - self.h_0) / self.c_b
        self.alfa_inca = aprox_valor(degrees(atan(tg_alfa_a)))  # maior que 30 tem que botar forma
        self.alfa_incb = aprox_valor(degrees(atan(tg_alfa_b)))  # maior que 30 tem que botar forma


        self.quadro_altura_angulo_alfa = ttk.Frame(self.tela_resultados_altura, padding=5)
        self.quadro_altura_angulo_alfa.pack(expand=True, fill="both", anchor="n")
        self.quadro_altura_angulo_alfa.columnconfigure(0, weight=1)
        self.quadro_altura_angulo_alfa.columnconfigure(1, weight=1)

        self.texto_titulo_altura_angulo_alfa = ttk.Label(self.quadro_altura_angulo_alfa)
        self.texto_titulo_altura_angulo_alfa.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
        latex_altura_angulo_alfa_1: list = [
            r"tan(α_a) = \dfrac{h - h_0}{c_a}",
            rf"tan(α_a) = \dfrac{{{self.h} - {self.h_0}}}{{{self.c_a}}}",
            rf"α_a = {self.alfa_inca}°"
        ]
        latex_altura_angulo_alfa_2: list = [
            r"tan(α_b) = \dfrac{h - h_0}{c_b}",
            rf"tan(α_b) = \dfrac{{{self.h} - {self.h_0}}}{{{self.c_b}}}",
            rf"α_b = {self.alfa_incb}°"
        ]
        imagem_altura_angulo_alfa_1 = Imagem_Latex.criar_imagem(latex_altura_angulo_alfa_1)
        self.texto_altura_angulo_alfa_equacao_1 = ttk.Label(self.quadro_altura_angulo_alfa, image=imagem_altura_angulo_alfa_1)
        self.texto_altura_angulo_alfa_equacao_1.image = imagem_altura_angulo_alfa_1
        self.texto_altura_angulo_alfa_equacao_1.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

        imagem_altura_angulo_alfa_2 = Imagem_Latex.criar_imagem(latex_altura_angulo_alfa_2)
        self.texto_altura_angulo_alfa_equacao_2 = ttk.Label(self.quadro_altura_angulo_alfa, image=imagem_altura_angulo_alfa_2)
        self.texto_altura_angulo_alfa_equacao_2.image = imagem_altura_angulo_alfa_2
        self.texto_altura_angulo_alfa_equacao_2.grid(column=1, row=1, sticky="w", padx=padx, pady=pady)

        self.texto_altura_angulo_alfa = ttk.Label(self.quadro_altura_angulo_alfa)
        self.texto_altura_angulo_alfa.grid(column=0, row=2, columnspan=2, sticky="w", padx=padx, pady=pady)
        # endregion

    def momentos_internos(self):
        # define a tela de resultados - Momentos internos
        if self.tela_resultados_momentos_internos:
            self.tela_resultados_momentos_internos.destroy()
        self.tela_resultados_momentos_internos = ttk.Labelframe(self.tela_lateral_scroll.inner, padding=5)
        self.tela_resultados_momentos_internos.pack(expand=True, fill="both", anchor="n")
        # configurações
        padx, pady = 5, 3

        # pelo CEB-70
        self.quadro_momentos_internos_limites = ttk.Frame(self.tela_resultados_momentos_internos, padding=5)
        self.quadro_momentos_internos_limites.pack(expand=True, fill="both", anchor="n")
        self.texto_titulo_momentos_internos_limites = ttk.Label(self.quadro_momentos_internos_limites)
        self.texto_titulo_momentos_internos_limites.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
        latex_momentos_internos_limites: list = [
            r"\dfrac{h}{2} \ ≤ \ c_a \ ≤ \ 2 \cdot h",
            rf"\dfrac{{{self.h}}}{{2}} \ ≤ \ {self.c_a} \ ≤ \ 2 \cdot {self.h}",
            rf"{self.h / 2} \ ≤ \ {self.c_a} \ ≤ \ {2 * self.h}"
        ]
        imagem_momentos_internos_limites = Imagem_Latex.criar_imagem(latex_momentos_internos_limites)
        self.texto_momentos_internos_limites_equacao = ttk.Label(self.quadro_momentos_internos_limites, image=imagem_momentos_internos_limites)
        self.texto_momentos_internos_limites_equacao.image = imagem_momentos_internos_limites
        self.texto_momentos_internos_limites_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)
        self.texto_momentos_internos_limites = ttk.Label(self.quadro_momentos_internos_limites)
        self.texto_momentos_internos_limites.grid(column=0, row=2, sticky="w", padx=padx, pady=pady)

        if 0.5 <= self.c_a / self.h <= 2:
            self.separador_momentos_internos_1 = ttk.Separator(self.tela_resultados_momentos_internos, orient="horizontal")
            self.separador_momentos_internos_1.pack(fill="x")

            if self.rigidez:
                # pressão no solo
                self.p_d = aprox_valor(self.gama_f * self.N_k / self.S_sap)
                self.quadro_momentos_internos_pressao_solo = ttk.Frame(self.tela_resultados_momentos_internos, padding=5)
                self.quadro_momentos_internos_pressao_solo.pack(expand=True, fill="both", anchor="n")
                self.texto_titulo_momentos_internos_pressao_solo = ttk.Label(self.quadro_momentos_internos_pressao_solo)
                self.texto_titulo_momentos_internos_pressao_solo.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
                latex_momentos_internos_pressao_solo: list = [
                    r"p_d = \dfrac{\gamma_f \cdot N_k}{S_{sap}}",
                    rf"p_d = \dfrac{{{self.gama_f} \cdot {self.N_k}}}{{{self.S_sap}}}",
                    rf"p_d = {self.p_d} \ \mathrm{{{self.unidades["tensão"]}}}"
                ]
                imagem_momentos_internos_pressao_solo = Imagem_Latex.criar_imagem(latex_momentos_internos_pressao_solo)
                self.texto_momentos_internos_pressao_solo_equacao = ttk.Label(self.quadro_momentos_internos_pressao_solo, image=imagem_momentos_internos_pressao_solo)
                self.texto_momentos_internos_pressao_solo_equacao.image = imagem_momentos_internos_pressao_solo
                self.texto_momentos_internos_pressao_solo_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

                self.separador_momentos_internos_2 = ttk.Separator(self.tela_resultados_momentos_internos, orient="horizontal")
                self.separador_momentos_internos_2.pack(fill="x")

                # distâncias das seções de referência S1
                self.x_A = aprox_valor(self.c_a + 0.15 * self.a_p)
                self.x_B = aprox_valor(self.c_b + 0.15 * self.b_p)
                self.quadro_momentos_internos_distancia_referencia = ttk.Frame(self.tela_resultados_momentos_internos, padding=5)
                self.quadro_momentos_internos_distancia_referencia.pack(expand=True, fill="both", anchor="n")
                self.quadro_momentos_internos_distancia_referencia.columnconfigure(0, weight=1)
                self.quadro_momentos_internos_distancia_referencia.columnconfigure(1, weight=1)
                self.texto_titulo_momentos_internos_distancia_referencia = ttk.Label(self.quadro_momentos_internos_distancia_referencia)
                self.texto_titulo_momentos_internos_distancia_referencia.grid(column=0, row=0, columnspan=2, sticky="w", padx=padx, pady=pady)
                latex_momentos_internos_distancia_referencia_1: list = [
                    r"x_A = c_a + 0.15 \cdot a_p",
                    rf"x_A = {self.c_a} + 0.15 \cdot {self.a_p}",
                    rf"x_A = {self.x_A} \ \mathrm{{{self.unidades["comprimento"]}}}"
                ]
                latex_momentos_internos_distancia_referencia_2: list = [
                    r"x_B = c_b + 0.15 \cdot b_p",
                    rf"x_B = {self.c_b} + 0.15 \cdot {self.b_p}",
                    rf"x_B = {self.x_B} \ \mathrm{{{self.unidades["comprimento"]}}}"
                ]
                imagem_momentos_internos_distancia_referencia_1 = Imagem_Latex.criar_imagem(latex_momentos_internos_distancia_referencia_1)
                self.texto_momentos_internos_distancia_referencia_1_equacao = ttk.Label(self.quadro_momentos_internos_distancia_referencia, image=imagem_momentos_internos_distancia_referencia_1)
                self.texto_momentos_internos_distancia_referencia_1_equacao.image = imagem_momentos_internos_distancia_referencia_1
                self.texto_momentos_internos_distancia_referencia_1_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)
                imagem_momentos_internos_distancia_referencia_2 = Imagem_Latex.criar_imagem(latex_momentos_internos_distancia_referencia_2)
                self.texto_momentos_internos_distancia_referencia_2_equacao = ttk.Label(self.quadro_momentos_internos_distancia_referencia, image=imagem_momentos_internos_distancia_referencia_2)
                self.texto_momentos_internos_distancia_referencia_2_equacao.image = imagem_momentos_internos_distancia_referencia_2
                self.texto_momentos_internos_distancia_referencia_2_equacao.grid(column=1, row=1, sticky="w", padx=padx, pady=pady)

                self.separador_momentos_internos_3 = ttk.Separator(self.tela_resultados_momentos_internos, orient="horizontal")
                self.separador_momentos_internos_3.pack(fill="x")

                # momento fletores nas seções de referência S1
                self.M_1Ad = aprox_valor(self.p_d * (self.x_A ** 2) * self.B / 2)
                self.M_1Bd = aprox_valor(self.p_d * (self.x_B ** 2) * self.A / 2)
                self.quadro_momentos_internos_momento_referencia = ttk.Frame(self.tela_resultados_momentos_internos, padding=5)
                self.quadro_momentos_internos_momento_referencia.pack(expand=True, fill="both", anchor="n")
                self.quadro_momentos_internos_momento_referencia.columnconfigure(0, weight=1)
                self.quadro_momentos_internos_momento_referencia.columnconfigure(1, weight=1)
                self.texto_titulo_momentos_internos_momento_referencia = ttk.Label(self.quadro_momentos_internos_momento_referencia)
                self.texto_titulo_momentos_internos_momento_referencia.grid(column=0, row=0, columnspan=2, sticky="w", padx=padx, pady=pady)
                latex_momentos_internos_momento_referencia_1: list = [
                    r"M_{1Ad} = p_d \cdot \dfrac{x_A^2 \cdot B}{2}",
                    rf"M_{{1Ad}} = {self.p_d} \cdot \dfrac{{{self.x_A}^2 \cdot {self.B}}}{{2}}",
                    rf"M_{{1Ad}} = {self.M_1Ad} \ \mathrm{{{self.unidades["momento"]}}}"
                ]
                latex_momentos_internos_momento_referencia_2: list = [
                    r"M_{1Bd} = p_d \cdot \dfrac{x_B^2 \cdot A}{2}",
                    rf"M_{{1Bd}} = {self.p_d} \cdot \dfrac{{{self.x_B}^2 \cdot {self.A}}}{{2}}",
                    rf"M_{{1Bd}} = {self.M_1Bd} \ \mathrm{{{self.unidades["momento"]}}}"
                ]
                imagem_momentos_internos_momento_referencia_1 = Imagem_Latex.criar_imagem(latex_momentos_internos_momento_referencia_1)
                self.texto_momentos_internos_momento_referencia_1_equacao = ttk.Label(self.quadro_momentos_internos_momento_referencia, image=imagem_momentos_internos_momento_referencia_1)
                self.texto_momentos_internos_momento_referencia_1_equacao.image = imagem_momentos_internos_momento_referencia_1
                self.texto_momentos_internos_momento_referencia_1_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)
                imagem_momentos_internos_momento_referencia_2 = Imagem_Latex.criar_imagem(latex_momentos_internos_momento_referencia_2)
                self.texto_momentos_internos_momento_referencia_2_equacao = ttk.Label(self.quadro_momentos_internos_momento_referencia, image=imagem_momentos_internos_momento_referencia_2)
                self.texto_momentos_internos_momento_referencia_2_equacao.image = imagem_momentos_internos_momento_referencia_2
                self.texto_momentos_internos_momento_referencia_2_equacao.grid(column=1, row=1, sticky="w", padx=padx, pady=pady)

            elif not self.rigidez:
                self.p_d = aprox_valor(self.gama_f * self.N_k / self.S_sap)
                self.N_d = aprox_valor(self.gama_f * self.N_k)
                lado = self.A
                lado_pilar = self.a_p
                outro_lado = self.B
                outro_pilar = self.b_p
                # área por trapézios
                self.M_1Ad = self.N_d / 4 * ((((lado - lado_pilar) / 6)* ((2 * outro_lado + outro_pilar) / (outro_lado + outro_pilar))) + lado_pilar / 6)
                self.M_1Bd = self.N_d / 4 * ((((outro_lado - outro_pilar) / 6) * ((2 * lado + lado_pilar) / (lado + lado_pilar))) + outro_pilar / 6)
                self.M_1Ad = aprox_valor(self.M_1Ad)
                self.M_1Bd = aprox_valor(self.M_1Bd)
                self.V_Ad = aprox_valor(self.N_d / 4 * (1 - self.b_p / self.B) * (1 - self.a_p / self.A))
                self.V_Bd = aprox_valor(self.N_d / 4 * (1 - self.b_p / self.B) * (1 - self.a_p / self.A))

                # region força normal
                self.quadro_forca_normal = ttk.Frame(self.tela_resultados_momentos_internos,padding=5)
                self.quadro_forca_normal.pack(expand=True,fill="both",anchor="n")
                self.texto_titulo_forca_normal = ttk.Label(self.quadro_forca_normal,text="Força normal de cálculo")
                self.texto_titulo_forca_normal.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
                latex_forca_normal: list = [
                    r"N_d = \gamma_f \cdot N_k",
                    rf"N_d = {self.gama_f} \cdot {self.N_k}",
                    rf"N_d = {self.N_d} \ \mathrm{{{self.unidades["carga"]}}}"
                ]
                imagem_forca_normal = Imagem_Latex.criar_imagem(latex_forca_normal)
                self.texto_forca_normal = ttk.Label(self.quadro_forca_normal,image=imagem_forca_normal)
                self.texto_forca_normal.image = imagem_forca_normal
                self.texto_forca_normal.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
                # endregion

                self.separador_momentos_8 = ttk.Separator(self.tela_resultados_momentos_internos,orient="horizontal")
                self.separador_momentos_8.pack(fill="x")

                # region momentos fletores
                self.quadro_momentos_fletores = ttk.Frame(self.tela_resultados_momentos_internos,padding=5)
                self.quadro_momentos_fletores.pack(expand=True,fill="both",anchor="n")
                self.quadro_momentos_fletores.columnconfigure(0, weight=1)
                self.quadro_momentos_fletores.columnconfigure(1, weight=1)
                self.texto_titulo_momentos_fletores = ttk.Label(self.quadro_momentos_fletores,text="Cálculo dos momentos fletores máximos")
                self.texto_titulo_momentos_fletores.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
                latex_momento_A: list = [
                    r"M_{1Ad} = \dfrac{N_d}{4} \cdot \left( \left(\dfrac{A - a_p}{6}\right) \cdot \left(\dfrac{2 \cdot B + b_p}{B + b_p}\right) + \dfrac{a_p}{6} \right)",
                    rf"M_{{1Ad}} = \dfrac{{{self.N_d}}}{{4}} \cdot \left( \left(\dfrac{{{lado} - {lado_pilar}}}{{6}}\right) \cdot \left(\dfrac{{2 \cdot {outro_lado} + {outro_pilar}}}{{{outro_lado} + {outro_pilar}}}\right) + \dfrac{{{lado_pilar}}}{{6}} \right)",
                    rf"M_{{1Ad}} = {self.M_1Ad} \ \mathrm{{{self.unidades["momento"]}}}"
                ]
                imagem_momento_A = Imagem_Latex.criar_imagem(latex_momento_A)
                self.texto_momento_A = ttk.Label(self.quadro_momentos_fletores,image=imagem_momento_A)
                self.texto_momento_A.image = imagem_momento_A
                self.texto_momento_A.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
                latex_momento_B: list = [
                    r"M_{1Bd} = \dfrac{N_d}{4} \cdot \left( \left(\dfrac{B - b_p}{6}\right) \cdot \left(\dfrac{2 \cdot A + a_p}{A + a_p}\right) + \dfrac{b_p}{6} \right)",
                    rf"M_{{1Bd}} = \dfrac{{{self.N_d}}}{{4}} \cdot \left( \left(\dfrac{{{outro_lado} - {outro_pilar}}}{{6}}\right) \cdot \left(\dfrac{{2 \cdot {lado} + {lado_pilar}}}{{{lado} + {lado_pilar}}}\right) + \dfrac{{{outro_pilar}}}{{6}} \right)",
                    rf"M_{{1Bd}} = {self.M_1Bd} \ \mathrm{{{self.unidades["momento"]}}}"
                ]
                imagem_momento_B = Imagem_Latex.criar_imagem(latex_momento_B)
                self.texto_momento_B = ttk.Label(self.quadro_momentos_fletores,image=imagem_momento_B)
                self.texto_momento_B.image = imagem_momento_B
                self.texto_momento_B.grid(column=1,row=1,sticky="w",padx=padx,pady=pady)
                # endregion

                self.separador_momentos_9 = ttk.Separator(self.tela_resultados_momentos_internos,orient="horizontal")
                self.separador_momentos_9.pack(fill="x")

                # region esforço cortante
                self.quadro_esforco_cortante = ttk.Frame(self.tela_resultados_momentos_internos,padding=5)
                self.quadro_esforco_cortante.pack(expand=True,fill="both",anchor="n")
                self.texto_titulo_esforco_cortante = ttk.Label(self.quadro_esforco_cortante,text="Cálculo dos esforços cortantes")
                self.texto_titulo_esforco_cortante.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
                latex_esforco_cortante: list = [
                    r"V_{Ad} = V_{Bd} = \dfrac{N_d}{4} \cdot \left(1 - \dfrac{b_p}{B}\right) \cdot \left(1 - \dfrac{a_p}{A}\right)",
                    rf"V_{{Ad}} = V_{{Bd}} = \dfrac{{{self.N_d}}}{{4}} \cdot \left(1 - \dfrac{{{self.b_p}}}{{{self.B}}}\right) \cdot \left(1 - \dfrac{{{self.a_p}}}{{{self.A}}}\right)",
                    rf"V_{{Ad}} = V_{{Bd}} = {self.V_Ad} \ \mathrm{{{self.unidades["carga"]}}}"
                ]
                imagem_esforco_cortante = Imagem_Latex.criar_imagem(latex_esforco_cortante)
                self.texto_esforco_cortante = ttk.Label(self.quadro_esforco_cortante,image=imagem_esforco_cortante)
                self.texto_esforco_cortante.image = imagem_esforco_cortante
                self.texto_esforco_cortante.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
                # endregion

        elif 0.5 > self.c_a / self.h:
            self.tentativa_area += 1
            self.base()
            self.altura()
            self.momentos_internos()

        elif self.c_a / self.h > 2:
            self.tentativa_altura += 1
            self.base()
            self.altura()
            self.momentos_internos()

    def momentos_internos_1_excentricidade(self):
        # define a tela de resultados - Momentos internos 1 excentricidade
        if self.tela_resultados_momentos_uma_excentricidade:
            self.tela_resultados_momentos_uma_excentricidade.destroy()
        self.tela_resultados_momentos_uma_excentricidade = ttk.Labelframe(self.tela_lateral_scroll.inner, padding=5)
        self.tela_resultados_momentos_uma_excentricidade.pack(expand=True, fill="both", anchor="n")

        # configurações
        padx, pady = 5, 3

        # pelo CEB-70
        self.quadro_momentos_uma_excentricidade_limites = ttk.Frame(self.tela_resultados_momentos_uma_excentricidade, padding=5)
        self.quadro_momentos_uma_excentricidade_limites.pack(expand=True, fill="both", anchor="n")
        self.texto_titulo_momentos_uma_excentricidade_limites = ttk.Label(self.quadro_momentos_uma_excentricidade_limites)
        self.texto_titulo_momentos_uma_excentricidade_limites.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
        latex_momentos_uma_excentricidade_limites: list = [
            r"\dfrac{h}{2} \ ≤ \ c_a \ ≤ \ 2 \cdot h",
            rf"\dfrac{{{self.h}}}{{2}} \ ≤ \ {self.c_a} \ ≤ \ 2 \cdot {self.h}",
            rf"{self.h / 2} \ ≤ \ {self.c_a} \ ≤ \ {2 * self.h}"
        ]
        imagem_momentos_uma_excentricidade_limites = Imagem_Latex.criar_imagem(latex_momentos_uma_excentricidade_limites)
        self.texto_momentos_uma_excentricidade_limites_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_limites, image=imagem_momentos_uma_excentricidade_limites)
        self.texto_momentos_uma_excentricidade_limites_equacao.image = imagem_momentos_uma_excentricidade_limites
        self.texto_momentos_uma_excentricidade_limites_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)
        self.texto_momentos_uma_excentricidade_limites = ttk.Label(self.quadro_momentos_uma_excentricidade_limites)
        self.texto_momentos_uma_excentricidade_limites.grid(column=0, row=2, sticky="w", padx=padx, pady=pady)

        if 0.5 <= self.c_a / self.h <= 2:
            self.separador_momentos_uma_excentricidade_1 = ttk.Separator(self.tela_resultados_momentos_uma_excentricidade, orient="horizontal")
            self.separador_momentos_uma_excentricidade_1.pack(fill="x")

            # region excentricidade para tensões (valores de cálculo) máxima e mínima aplicadas no solo
            self.quadro_momentos_uma_excentricidade_limite_exc = ttk.Frame(self.tela_resultados_momentos_uma_excentricidade, padding=5)
            self.quadro_momentos_uma_excentricidade_limite_exc.pack(expand=True, fill="both", anchor="n")
            self.texto_titulo_momentos_uma_excentricidade_limite_exc = ttk.Label(self.quadro_momentos_uma_excentricidade_limite_exc)
            self.texto_titulo_momentos_uma_excentricidade_limite_exc.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
            
            if self.M_a != 0:
                self.M_d = self.M_a
                lim_nucleo_inercia = aprox_valor(self.A / 6)
                lado = self.A
                outro_lado = self.B
                lado_balanco = self.c_a
                outro_lado_balanco = self.c_b
                lado_pilar = self.a_p
                outro_pilar = self.b_p
                latex_momentos_uma_excentricidade_limite_exc: list = [
                    rf"\dfrac{{A}}{{6}} = \dfrac{{{self.A}}}{{6}}",
                    rf"{lim_nucleo_inercia} \ \mathrm{{{self.unidades["comprimento"]}}}"
                ]
            elif self.M_b != 0:
                self.M_d = self.M_b
                lim_nucleo_inercia = self.B / 6
                lado = self.B
                outro_lado = self.A
                lado_balanco = self.c_b
                outro_lado_balanco = self.c_a
                lado_pilar = self.b_p
                outro_pilar = self.a_p
                latex_momentos_uma_excentricidade_limite_exc: list = [
                    rf"\dfrac{{B}}{{6}} = \dfrac{{{self.B}}}{{6}}",
                    rf"{lim_nucleo_inercia} \ \mathrm{{{self.unidades["comprimento"]}}}"
                ]
            imagem_momentos_uma_excentricidade_limite_exc = Imagem_Latex.criar_imagem(latex_momentos_uma_excentricidade_limite_exc)
            self.texto_momentos_uma_excentricidade_limite_exc_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_limite_exc, image=imagem_momentos_uma_excentricidade_limite_exc)
            self.texto_momentos_uma_excentricidade_limite_exc_equacao.image = imagem_momentos_uma_excentricidade_limite_exc
            self.texto_momentos_uma_excentricidade_limite_exc_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

            self.separador_momentos_uma_excentricidade_2 = ttk.Separator(self.tela_resultados_momentos_uma_excentricidade, orient="horizontal")
            self.separador_momentos_uma_excentricidade_2.pack(fill="x")


            self.e_d = aprox_valor(self.gama_f * self.M_d / (self.gama_f * self.N_k))
            self.quadro_momentos_uma_excentricidade_excentricidade = ttk.Frame(self.tela_resultados_momentos_uma_excentricidade, padding=5)
            self.quadro_momentos_uma_excentricidade_excentricidade.pack(expand=True, fill="both", anchor="n")
            self.texto_titulo_momentos_uma_excentricidade_excentricidade = ttk.Label(self.quadro_momentos_uma_excentricidade_excentricidade)
            self.texto_titulo_momentos_uma_excentricidade_excentricidade.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
            latex_momentos_uma_excentricidade_excentricidade: list = [
                r"e_d = \dfrac{\gamma_f \cdot M_d}{\gamma_f \cdot N_k}",
                rf"e_d = \dfrac{{{self.gama_f} \cdot {self.M_d}}}{{{self.gama_f} \cdot {self.N_k}}}",
                rf"e_d = {self.e_d} \ \mathrm{{{self.unidades["comprimento"]}}}"
            ]
            imagem_momentos_uma_excentricidade_excentricidade = Imagem_Latex.criar_imagem(latex_momentos_uma_excentricidade_excentricidade)
            self.texto_momentos_uma_excentricidade_excentricidade_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_excentricidade, image=imagem_momentos_uma_excentricidade_excentricidade)
            self.texto_momentos_uma_excentricidade_excentricidade_equacao.image = imagem_momentos_uma_excentricidade_excentricidade
            self.texto_momentos_uma_excentricidade_excentricidade_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)
            self.texto_momentos_uma_excentricidade_excentricidade = ttk.Label(self.quadro_momentos_uma_excentricidade_excentricidade)
            self.texto_momentos_uma_excentricidade_excentricidade.grid(column=0, row=2, sticky="w", padx=padx, pady=pady)
            # endregion

            self.separador_momentos_uma_excentricidade_3 = ttk.Separator(self.tela_resultados_momentos_uma_excentricidade, orient="horizontal")
            self.separador_momentos_uma_excentricidade_3.pack(fill="x")

            # region verificação e tensões
            self.quadro_momentos_uma_excentricidade_verificacao = ttk.Frame(self.tela_resultados_momentos_uma_excentricidade, padding=5)
            self.quadro_momentos_uma_excentricidade_verificacao.pack(expand=True, fill="both", anchor="n")
            self.texto_titulo_momentos_uma_excentricidade_verificacao = ttk.Label(self.quadro_momentos_uma_excentricidade_verificacao)
            self.texto_titulo_momentos_uma_excentricidade_verificacao.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)

            self.separador_momentos_uma_excentricidade_4 = ttk.Separator(self.tela_resultados_momentos_uma_excentricidade, orient="horizontal")
            self.separador_momentos_uma_excentricidade_4.pack(fill="x")

            self.quadro_momentos_uma_excentricidade_tensoes = ttk.Frame(self.tela_resultados_momentos_uma_excentricidade, padding=5)
            self.quadro_momentos_uma_excentricidade_tensoes.pack(expand=True, fill="both", anchor="n")
            self.quadro_momentos_uma_excentricidade_tensoes.columnconfigure(0, weight=1)
            self.quadro_momentos_uma_excentricidade_tensoes.columnconfigure(1, weight=1)
            self.texto_titulo_momentos_uma_excentricidade_tensoes = ttk.Label(self.quadro_momentos_uma_excentricidade_tensoes)
            self.texto_titulo_momentos_uma_excentricidade_tensoes.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)

            if self.e_d < lim_nucleo_inercia:
                if self.M_a != 0:
                    latex_momentos_uma_excentricidade_verificacao: list = [
                        r"e_d \ < \ \dfrac{A}{6}",
                        rf"{self.e_d} \ \mathrm{{{self.unidades["comprimento"]}}} \ < \ {lim_nucleo_inercia} \ \mathrm{{{self.unidades["comprimento"]}}}"
                    ]
                elif self.M_b != 0:
                    latex_momentos_uma_excentricidade_verificacao: list = [
                        r"e_d \ < \ \dfrac{B}{6}",
                        rf"{self.e_d} \ \mathrm{{{self.unidades["comprimento"]}}} \ < \ {lim_nucleo_inercia} \ \mathrm{{{self.unidades["comprimento"]}}}"
                    ]
                imagem_momentos_uma_excentricidade_verificacao = Imagem_Latex.criar_imagem(latex_momentos_uma_excentricidade_verificacao)
                self.texto_momentos_uma_excentricidade_verificacao_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_verificacao, image=imagem_momentos_uma_excentricidade_verificacao)
                self.texto_momentos_uma_excentricidade_verificacao_equacao.image = imagem_momentos_uma_excentricidade_verificacao
                self.texto_momentos_uma_excentricidade_verificacao_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

                sigma_max = aprox_valor(self.gama_f * self.N_k / self.S_sap * (1 + 6 * self.e_d / lado))
                sigma_min = aprox_valor(self.gama_f * self.N_k / self.S_sap * (1 - 6 * self.e_d / lado))

                if self.M_a != 0:
                    latex_momentos_uma_excentricidade_tensoes: list = [
                        r"\sigma = \dfrac{\gamma_f \cdot N_k}{S_{sap}} \cdot \left ( 1 ± \dfrac{6 \cdot e_d}{A} \right )"
                    ]
                elif self.M_b != 0:
                    latex_momentos_uma_excentricidade_tensoes: list = [
                        r"\sigma = \dfrac{\gamma_f \cdot N_k}{S_{sap}} \cdot \left ( 1 ± \dfrac{6 \cdot e_d}{B} \right )"
                    ]
                imagem_momentos_uma_excentricidade_tensoes = Imagem_Latex.criar_imagem(latex_momentos_uma_excentricidade_tensoes)
                self.texto_momentos_uma_excentricidade_tensoes_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_tensoes, image=imagem_momentos_uma_excentricidade_tensoes)
                self.texto_momentos_uma_excentricidade_tensoes_equacao.image = imagem_momentos_uma_excentricidade_tensoes
                self.texto_momentos_uma_excentricidade_tensoes_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

                latex_momentos_uma_excentricidade_tensoes_max: list = [
                    rf"\sigma_{{max}} = \dfrac{{{self.gama_f} \cdot {self.N_k}}}{{{self.S_sap}}} \cdot \left ( 1 + \dfrac{{6 \cdot {self.e_d}}}{{{lado}}} \right )",
                    rf"\sigma_{{max}} = {sigma_max} \ \mathrm{{{self.unidades["tensão"]}}}"
                ]
                latex_momentos_uma_excentricidade_tensoes_min: list = [
                    rf"\sigma_{{min}} = \dfrac{{{self.gama_f} \cdot {self.N_k}}}{{{self.S_sap}}} \cdot \left ( 1 - \dfrac{{6 \cdot {self.e_d}}}{{{lado}}} \right )",
                    rf"\sigma_{{min}} = {sigma_min} \ \mathrm{{{self.unidades["tensão"]}}}"
                ]
                imagem_momentos_uma_excentricidade_tensoes_1 = Imagem_Latex.criar_imagem(latex_momentos_uma_excentricidade_tensoes_max)
                self.texto_momentos_uma_excentricidade_tensoes_1_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_tensoes, image=imagem_momentos_uma_excentricidade_tensoes_1)
                self.texto_momentos_uma_excentricidade_tensoes_1_equacao.image = imagem_momentos_uma_excentricidade_tensoes_1
                self.texto_momentos_uma_excentricidade_tensoes_1_equacao.grid(column=0, row=2, sticky="w", padx=padx, pady=pady)
                imagem_momentos_uma_excentricidade_tensoes_2 = Imagem_Latex.criar_imagem(latex_momentos_uma_excentricidade_tensoes_min)
                self.texto_momentos_uma_excentricidade_tensoes_2_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_tensoes, image=imagem_momentos_uma_excentricidade_tensoes_2)
                self.texto_momentos_uma_excentricidade_tensoes_2_equacao.image = imagem_momentos_uma_excentricidade_tensoes_2
                self.texto_momentos_uma_excentricidade_tensoes_2_equacao.grid(column=1, row=2, sticky="w", padx=padx, pady=pady)

            elif self.e_d == lim_nucleo_inercia:
                if self.M_a != 0:
                    latex_momentos_uma_excentricidade_verificacao: list = [
                        r"e_d = \dfrac{A}{6}",
                        rf"{self.e_d} \ \mathrm{{{self.unidades["comprimento"]}}} = {lim_nucleo_inercia} \ \mathrm{{{self.unidades["comprimento"]}}}"
                    ]
                elif self.M_b != 0:
                    latex_momentos_uma_excentricidade_verificacao: list = [
                        r"e_d = \dfrac{B}{6}",
                        rf"{self.e_d} \ \mathrm{{{self.unidades["comprimento"]}}} = {lim_nucleo_inercia} \ \mathrm{{{self.unidades["comprimento"]}}}"
                    ]
                imagem_momentos_uma_excentricidade_verificacao = Imagem_Latex.criar_imagem(latex_momentos_uma_excentricidade_verificacao)
                self.texto_momentos_uma_excentricidade_verificacao_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_verificacao,image=imagem_momentos_uma_excentricidade_verificacao)
                self.texto_momentos_uma_excentricidade_verificacao_equacao.image = imagem_momentos_uma_excentricidade_verificacao
                self.texto_momentos_uma_excentricidade_verificacao_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

                sigma_max = aprox_valor(2 * self.gama_f * self.N_k / self.S_sap)
                sigma_min = 0

                latex_momentos_uma_excentricidade_tensoes: list = [
                    r"\sigma_{max} = \dfrac{2 \cdot \gamma_f \cdot N_k}{S_{sap}}",
                    rf"\sigma_{{max}} = \dfrac{{2 \cdot {self.gama_f} \cdot {self.N_k}}}{{{self.S_sap}}}",
                    rf"\sigma_{{max}} = {sigma_max} \ \mathrm{{{self.unidades["tensão"]}}}"
                ]
                imagem_momentos_uma_excentricidade_tensoes = Imagem_Latex.criar_imagem(latex_momentos_uma_excentricidade_tensoes)
                self.texto_momentos_uma_excentricidade_tensoes_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_tensoes, image=imagem_momentos_uma_excentricidade_tensoes)
                self.texto_momentos_uma_excentricidade_tensoes_equacao.image = imagem_momentos_uma_excentricidade_tensoes
                self.texto_momentos_uma_excentricidade_tensoes_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

                latex_momentos_uma_excentricidade_tensoes_min: list = [
                    rf"\sigma_{{min}} = {sigma_min} \ \mathrm{{{self.unidades["tensão"]}}}"
                ]
                imagem_momentos_uma_excentricidade_tensoes_min = Imagem_Latex.criar_imagem(latex_momentos_uma_excentricidade_tensoes_min)
                self.texto_momentos_uma_excentricidade_tensoes_min_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_tensoes, image=imagem_momentos_uma_excentricidade_tensoes_min)
                self.texto_momentos_uma_excentricidade_tensoes_min_equacao.image = imagem_momentos_uma_excentricidade_tensoes_min
                self.texto_momentos_uma_excentricidade_tensoes_min_equacao.grid(column=1, row=1, sticky="w", padx=padx, pady=pady)

            elif self.e_d > lim_nucleo_inercia:
                if self.M_a != 0:
                    latex_momentos_uma_excentricidade_verificacao: list = [
                        r"e_d \ > \ \dfrac{A}{6}",
                        rf"{self.e_d} \ \mathrm{{{self.unidades["comprimento"]}}} \ > \ {lim_nucleo_inercia} \ \mathrm{{{self.unidades["comprimento"]}}}"
                    ]
                elif self.M_b != 0:
                    latex_momentos_uma_excentricidade_verificacao: list = [
                        r"e_d \ > \ \dfrac{B}{6}",
                        rf"{self.e_d} \ \mathrm{{{self.unidades["comprimento"]}}} \ > \ {lim_nucleo_inercia} \ \mathrm{{{self.unidades["comprimento"]}}}"
                    ]
                imagem_momentos_uma_excentricidade_verificacao = Imagem_Latex.criar_imagem(latex_momentos_uma_excentricidade_verificacao)
                self.texto_momentos_uma_excentricidade_verificacao_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_verificacao, image=imagem_momentos_uma_excentricidade_verificacao)
                self.texto_momentos_uma_excentricidade_verificacao_equacao.image = imagem_momentos_uma_excentricidade_verificacao
                self.texto_momentos_uma_excentricidade_verificacao_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

                sigma_max = aprox_valor(2 * self.gama_f * self.N_k / (3 * outro_lado * (lado / 2 - self.e_d)))
                sigma_min = 0

                if self.M_a != 0:
                    latex_momentos_uma_excentricidade_tensoes: list = [
                        r"\sigma_{max} = \dfrac{2 \cdot \gamma_f \cdot N_k}{3 \cdot B \cdot \left ( \dfrac{A}{2} - e_d \right )}"
                    ]
                elif self.M_b != 0:
                    latex_momentos_uma_excentricidade_tensoes: list = [
                        r"\sigma_{max} = \dfrac{2 \cdot \gamma_f \cdot N_k}{3 \cdot A \cdot \left ( \dfrac{B}{2} - e_d \right )}"
                    ]
                imagem_momentos_uma_excentricidade_tensoes = Imagem_Latex.criar_imagem(latex_momentos_uma_excentricidade_tensoes)
                self.texto_momentos_uma_excentricidade_tensoes_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_tensoes, image=imagem_momentos_uma_excentricidade_tensoes)
                self.texto_momentos_uma_excentricidade_tensoes_equacao.image = imagem_momentos_uma_excentricidade_tensoes
                self.texto_momentos_uma_excentricidade_tensoes_equacao.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)

                latex_momentos_uma_excentricidade_tensoes_max: list = [
                    rf"\sigma_{{max}} = \dfrac{{2 \cdot {self.gama_f} \cdot {self.N_k}}}{{3 \cdot {outro_lado} \cdot \left ( \dfrac{{{lado}}}{{2}} - {self.e_d} \right )}}",
                    rf"\sigma_{{max}} = {sigma_max} \ \mathrm{{{self.unidades["tensão"]}}}"
                ]
                imagem_momentos_uma_excentricidade_tensoes_max = Imagem_Latex.criar_imagem(latex_momentos_uma_excentricidade_tensoes_max)
                self.texto_momentos_uma_excentricidade_tensoes_max_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_tensoes, image=imagem_momentos_uma_excentricidade_tensoes_max)
                self.texto_momentos_uma_excentricidade_tensoes_max_equacao.image = imagem_momentos_uma_excentricidade_tensoes_max
                self.texto_momentos_uma_excentricidade_tensoes_max_equacao.grid(column=0, row=2, sticky="w", padx=padx, pady=pady)

                latex_momentos_uma_excentricidade_tensoes_min: list = [
                    rf"\sigma_{{min}} = {sigma_min} \ \mathrm{{{self.unidades["tensão"]}}}"
                ]
                imagem_momentos_uma_excentricidade_tensoes_min = Imagem_Latex.criar_imagem(latex_momentos_uma_excentricidade_tensoes_min)
                self.texto_momentos_uma_excentricidade_tensoes_min_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_tensoes, image=imagem_momentos_uma_excentricidade_tensoes_min)
                self.texto_momentos_uma_excentricidade_tensoes_min_equacao.image = imagem_momentos_uma_excentricidade_tensoes_min
                self.texto_momentos_uma_excentricidade_tensoes_min_equacao.grid(column=1, row=2, sticky="w", padx=padx, pady=pady)
            # endregion

            self.separador_momentos_uma_excentricidade_5 = ttk.Separator(self.tela_resultados_momentos_uma_excentricidade, orient="horizontal")
            self.separador_momentos_uma_excentricidade_5.pack(fill="x")


            if self.rigidez:
                self.quadro_momentos_uma_excentricidade_distancia_referencia = ttk.Frame(self.tela_resultados_momentos_uma_excentricidade, padding=5)
                self.quadro_momentos_uma_excentricidade_distancia_referencia.pack(expand=True, fill="both", anchor="n")
                self.quadro_momentos_uma_excentricidade_distancia_referencia.columnconfigure(0, weight=1)
                self.quadro_momentos_uma_excentricidade_distancia_referencia.columnconfigure(1, weight=1)
                self.texto_titulo_momentos_uma_excentricidade_distancia = ttk.Label(self.quadro_momentos_uma_excentricidade_distancia_referencia)
                self.texto_titulo_momentos_uma_excentricidade_distancia.grid(row=0, column=0, columnspan=3, sticky="w", padx=padx, pady=pady)

                self.separador_momentos_uma_excentricidade_6 = ttk.Separator(self.tela_resultados_momentos_uma_excentricidade, orient="horizontal")
                self.separador_momentos_uma_excentricidade_6.pack(fill="x")

                self.quadro_momentos_uma_excentricidade_pressao = ttk.Frame(self.tela_resultados_momentos_uma_excentricidade, padding=5)
                self.quadro_momentos_uma_excentricidade_pressao.pack(expand=True, fill="both", anchor="n")
                self.quadro_momentos_uma_excentricidade_pressao.columnconfigure(0, weight=1)
                self.quadro_momentos_uma_excentricidade_pressao.columnconfigure(1, weight=1)
                self.texto_titulo_momentos_uma_excentricidade_pressao = ttk.Label(self.quadro_momentos_uma_excentricidade_pressao)
                self.texto_titulo_momentos_uma_excentricidade_pressao.grid(row=0, column=0, sticky="w", padx=padx, pady=pady)

                self.separador_momentos_uma_excentricidade_7 = ttk.Separator(self.tela_resultados_momentos_uma_excentricidade, orient="horizontal")
                self.separador_momentos_uma_excentricidade_7.pack(fill="x")

                self.quadro_momentos_uma_excentricidade_momento = ttk.Frame(self.tela_resultados_momentos_uma_excentricidade, padding=5)
                self.quadro_momentos_uma_excentricidade_momento.pack(expand=True, fill="both", anchor="n")
                self.quadro_momentos_uma_excentricidade_momento.columnconfigure(0, weight=1)
                self.quadro_momentos_uma_excentricidade_momento.columnconfigure(1, weight=1)
                self.texto_titulo_momentos_uma_excentricidade_momento = ttk.Label(self.quadro_momentos_uma_excentricidade_momento)
                self.texto_titulo_momentos_uma_excentricidade_momento.grid(row=0, column=0, columnspan=2, sticky="w", padx=padx, pady=pady)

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

                # region distancia
                if self.M_a != 0:
                    latex_distancia_referencia_xA: list = [
                        r"x_A = c_a + 0.15 \cdot a_p",
                        rf"x_A = {self.c_a} + 0.15 \cdot {self.a_p}",
                        rf"x_A = {x_lado} \ \mathrm{{{self.unidades["comprimento"]}}}"
                    ]
                    latex_distancia_referencia_xB: list = [
                        r"x_B = c_b + 0.15 \cdot b_p",
                        rf"x_B = {self.c_b} + 0.15 \cdot {self.b_p}",
                        rf"x_B = {x_outro} \ \mathrm{{{self.unidades["comprimento"]}}}"
                    ]
                elif self.M_b != 0:
                    latex_distancia_referencia_xA: list = [
                        r"x_A = c_a + 0.15 \cdot a_p",
                        rf"x_A = {self.c_a} + 0.15 \cdot {self.a_p}",
                        rf"x_A = {x_outro} \ \mathrm{{{self.unidades["comprimento"]}}}"
                    ]
                    latex_distancia_referencia_xB: list = [
                        r"x_B = c_b + 0.15 \cdot b_p",
                        rf"x_B = {self.c_b} + 0.15 \cdot {self.b_p}",
                        rf"x_B = {x_lado} \ \mathrm{{{self.unidades["comprimento"]}}}"
                    ]

                imagem_distancia_referencia_xA = Imagem_Latex.criar_imagem(latex_distancia_referencia_xA)
                self.texto_distancia_referencia_xA_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_distancia_referencia, image=imagem_distancia_referencia_xA)
                self.texto_distancia_referencia_xA_equacao.image = imagem_distancia_referencia_xA
                self.texto_distancia_referencia_xA_equacao.grid(row=1, column=0, sticky="w", padx=padx, pady=pady)

                imagem_distancia_referencia_xB = Imagem_Latex.criar_imagem(latex_distancia_referencia_xB)
                self.texto_distancia_referencia_xB_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_distancia_referencia, image=imagem_distancia_referencia_xB)
                self.texto_distancia_referencia_xB_equacao.image = imagem_distancia_referencia_xB
                self.texto_distancia_referencia_xB_equacao.grid(row=1, column=1, sticky="w", padx=padx, pady=pady)
                # endregion

                # region pressão
                if self.M_a != 0:
                    if self.e_d <= lim_nucleo_inercia:
                        latex_pressao_solo_p1: list = [
                            r"p_{1A} = \sigma_{max} - (\sigma_{max} - \sigma_{min}) \cdot \dfrac{x_A}{A}",
                            rf"p_{{1A}} = {sigma_max} - ({sigma_max} - {sigma_min}) \cdot \dfrac{{{x_lado}}}{{{lado}}}",
                            rf"p_{{1A}} = {p_1lado} \ \mathrm{{{self.unidades["tensão"]}}}"
                        ]
                    else:
                        latex_pressao_solo_p1: list = [
                            r"p_{1A} = \sigma_{max} - (\sigma_{max} - \sigma_{min}) \cdot \dfrac{x_A}{3 \cdot \left ( \dfrac{A}{2} - e_d \right )}",
                            rf"p_{{1A}} = {sigma_max} - ({sigma_max} - {sigma_min}) \cdot \dfrac{{{x_lado}}}{{3 \cdot \left ( \dfrac{{{lado}}}{{2}} - {self.e_d} \right )}}",
                            rf"p_{{1A}} = {p_1lado} \ \mathrm{{{self.unidades["tensão"]}}}"
                        ]

                elif self.M_b != 0:
                    if self.e_d <= lim_nucleo_inercia:
                        latex_pressao_solo_p1: list = [
                            r"p_{1B} = \sigma_{max} - (\sigma_{max} - \sigma_{min}) \cdot \dfrac{x_B}{B}",
                            rf"p_{{1B}} = {sigma_max} - ({sigma_max} - {sigma_min}) \cdot \dfrac{{{x_lado}}}{{{lado}}}",
                            rf"p_{{1B}} = {p_1lado} \ \mathrm{{{self.unidades["tensão"]}}}"
                        ]
                    else:
                        latex_pressao_solo_p1: list = [
                            r"p_{1B} = \sigma_{max} - (\sigma_{max} - \sigma_{min}) \cdot \dfrac{x_B}{3 \cdot \left ( \dfrac{B}{2} - e_d \right )}",
                            rf"p_{{1B}} = {sigma_max} - ({sigma_max} - {sigma_min}) \cdot \dfrac{{{x_lado}}}{{3 \cdot \left ( \dfrac{{{lado}}}{{2}} - {self.e_d} \right )}}",
                            rf"p_{{1B}} = {p_1lado} \ \mathrm{{{self.unidades["tensão"]}}}"
                        ]

                imagem_pressao_solo_p1 = Imagem_Latex.criar_imagem(latex_pressao_solo_p1)
                self.texto_pressao_solo_p1_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_pressao, image=imagem_pressao_solo_p1)
                self.texto_pressao_solo_p1_equacao.image = imagem_pressao_solo_p1
                self.texto_pressao_solo_p1_equacao.grid(row=1, column=0, sticky="w", padx=padx, pady=pady)

                if self.M_a != 0:
                    latex_pressao_solo_resultante_1: list = [
                        r"p_1 = p_{1A} \cdot x_A",
                        rf"p_1 = {p_1lado} \cdot {x_lado}",
                        rf"p_1 = {p_1} \ \mathrm{{{self.unidades["carga"]}/{self.unidades["comprimento"]}}}"
                    ]
                    latex_pressao_solo_resultante_2: list = [
                        r"p_2 = (\sigma_{max} - p_{1A}) \cdot \dfrac{x_A}{2}",
                        rf"p_2 = ({sigma_max} - {p_1lado}) \cdot \dfrac{{{x_lado}}}{{2}}",
                        rf"p_2 = {p_2} \ \mathrm{{{self.unidades["carga"]}/{self.unidades["comprimento"]}}}"
                    ]

                elif self.M_b != 0:
                    latex_pressao_solo_resultante_1: list = [
                        r"p_1 = p_{1B} \cdot x_B",
                        rf"p_1 = {p_1lado} \cdot {x_lado}",
                        rf"p_1 = {p_1} \ \mathrm{{{self.unidades["carga"]}/{self.unidades["comprimento"]}}}"
                    ]
                    latex_pressao_solo_resultante_2: list = [
                        r"p_2 = (\sigma_{max} - p_{1B}) \cdot \dfrac{x_B}{2}",
                        rf"p_2 = ({sigma_max} - {p_1lado}) \cdot \dfrac{{{x_lado}}}{{2}}",
                        rf"p_2 = {p_2} \ \mathrm{{{self.unidades["carga"]}/{self.unidades["comprimento"]}}}"
                    ]
                imagem_pressao_solo_resultante_1 = Imagem_Latex.criar_imagem(latex_pressao_solo_resultante_1)

                self.texto_pressao_solo_resultante_1_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_pressao, image=imagem_pressao_solo_resultante_1)
                self.texto_pressao_solo_resultante_1_equacao.image = imagem_pressao_solo_resultante_1
                self.texto_pressao_solo_resultante_1_equacao.grid(row=2, column=0, sticky="w", padx=padx, pady=pady)

                imagem_pressao_solo_resultante_2 = Imagem_Latex.criar_imagem(latex_pressao_solo_resultante_2)
                self.texto_pressao_solo_resultante_2_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_pressao, image=imagem_pressao_solo_resultante_2)
                self.texto_pressao_solo_resultante_2_equacao.image = imagem_pressao_solo_resultante_2
                self.texto_pressao_solo_resultante_2_equacao.grid(row=2, column=1, sticky="w", padx=padx, pady=pady)
                # endregion

                # region momento
                if self.M_a != 0:
                    latex_momento_fletor_1: list = [
                        r"M_{1Ad} = \left ( p_1 \cdot \dfrac{x_A}{2} + p_2 \cdot x_A \cdot \dfrac{2}{3} \right ) \cdot B",
                        rf"M_{{1Ad}} = \left ( {p_1} \cdot \dfrac{{{x_lado}}}{{2}} + {p_2} \cdot {x_lado} \cdot \dfrac{{2}}{{3}} \right ) \cdot {outro_lado}",
                        rf"M_{{1Ad}} = {self.M_1Ad} \ \mathrm{{{self.unidades["momento"]}}}"
                    ]
                elif self.M_b != 0:
                    latex_momento_fletor_1: list = [
                        r"M_{1Bd} = \left ( p_1 \cdot \dfrac{x_B}{2} + p_2 \cdot x_B \cdot \dfrac{2}{3} \right ) \cdot A",
                        rf"M_{{1Bd}} = \left ( {p_1} \cdot \dfrac{{{x_lado}}}{{2}} + {p_2} \cdot {x_lado} \cdot \dfrac{{2}}{{3}} \right ) \cdot {outro_lado}",
                        rf"M_{{1Bd}} = {self.M_1Bd} \ \mathrm{{{self.unidades["momento"]}}}"
                    ]
                imagem_momento_fletor_1 = Imagem_Latex.criar_imagem(latex_momento_fletor_1)
                self.texto_momento_fletor_1_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_momento, image=imagem_momento_fletor_1)
                self.texto_momento_fletor_1_equacao.image = imagem_momento_fletor_1
                self.texto_momento_fletor_1_equacao.grid(row=1, column=0, sticky="w", padx=padx, pady=pady)

                latex_pressao_media: list = [
                    r"p_{med} = \dfrac{\sigma_{max} + \sigma_{min}}{2}",
                    rf"p_{{med}} = \dfrac{{{sigma_max} + {sigma_min}}}{{2}}",
                    rf"p_{{med}} = {p_med}"
                ]
                imagem_pressao_media = Imagem_Latex.criar_imagem(latex_pressao_media)
                self.texto_pressao_media_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_pressao, image=imagem_pressao_media)
                self.texto_pressao_media_equacao.image = imagem_pressao_media
                self.texto_pressao_media_equacao.grid(row=3, column=0, sticky="w", padx=padx, pady=pady)

                if self.M_a != 0:
                    latex_momento_fletor_2: list = [
                        r"M_{1Bd} = p_{med} \cdot x_B^2 \cdot \dfrac{A}{2}",
                        rf"M_{{1Bd}} = {p_med} \cdot {x_outro}^2 \cdot \dfrac{{{lado}}}{{2}}",
                        rf"M_{{1Bd}} = {self.M_1Bd} \ \mathrm{{{self.unidades["momento"]}}}"
                    ]
                elif self.M_b != 0:
                    latex_momento_fletor_2: list = [
                        r"M_{1Ad} = p_{med} \cdot x_A^2 \cdot \dfrac{B}{2}",
                        rf"M_{{1Ad}} = {p_med} \cdot {x_outro}^2 \cdot \dfrac{{{lado}}}{{2}}",
                        rf"M_{{1Ad}} = {self.M_1Ad} \ \mathrm{{{self.unidades["momento"]}}}"
                    ]
                imagem_momento_fletor_2 = Imagem_Latex.criar_imagem(latex_momento_fletor_2)
                self.texto_momento_fletor_2_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_momento, image=imagem_momento_fletor_2)
                self.texto_momento_fletor_2_equacao.image = imagem_momento_fletor_2
                self.texto_momento_fletor_2_equacao.grid(row=1, column=1, sticky="w", padx=padx, pady=pady)
                # endregion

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

                self.quadro_momentos_uma_excentricidade_pressao = ttk.Frame(self.tela_resultados_momentos_uma_excentricidade, padding=5)
                self.quadro_momentos_uma_excentricidade_pressao.pack(expand=True, fill="both", anchor="n")
                self.quadro_momentos_uma_excentricidade_pressao.columnconfigure(0, weight=1)
                self.quadro_momentos_uma_excentricidade_pressao.columnconfigure(1, weight=1)
                self.texto_titulo_momentos_uma_excentricidade_pressao = ttk.Label(self.quadro_momentos_uma_excentricidade_pressao)
                self.texto_titulo_momentos_uma_excentricidade_pressao.grid(row=0, column=0, sticky="w", padx=padx, pady=pady)


                self.separador_momentos_uma_excentricidade_8 = ttk.Separator(self.tela_resultados_momentos_uma_excentricidade, orient="horizontal")
                self.separador_momentos_uma_excentricidade_8.pack(fill="x")


                self.quadro_momentos_uma_excentricidade_forca = ttk.Frame(self.tela_resultados_momentos_uma_excentricidade, padding=5)
                self.quadro_momentos_uma_excentricidade_forca.pack(expand=True, fill="both", anchor="n")
                self.quadro_momentos_uma_excentricidade_forca.columnconfigure(0, weight=1)
                self.quadro_momentos_uma_excentricidade_forca.columnconfigure(1, weight=1)
                self.texto_titulo_momentos_uma_excentricidade_forca = ttk.Label(self.quadro_momentos_uma_excentricidade_forca)
                self.texto_titulo_momentos_uma_excentricidade_forca.grid(row=0, column=0, columnspan=2, sticky="w", padx=padx, pady=pady)

                self.separador_momentos_uma_excentricidade_9 = ttk.Separator(self.tela_resultados_momentos_uma_excentricidade, orient="horizontal")
                self.separador_momentos_uma_excentricidade_9.pack(fill="x")

                self.quadro_momentos_uma_excentricidade_momento = ttk.Frame(self.tela_resultados_momentos_uma_excentricidade, padding=5)
                self.quadro_momentos_uma_excentricidade_momento.pack(expand=True, fill="both", anchor="n")
                self.quadro_momentos_uma_excentricidade_momento.columnconfigure(0, weight=1)
                self.quadro_momentos_uma_excentricidade_momento.columnconfigure(1, weight=1)
                self.texto_titulo_momentos_uma_excentricidade_momento = ttk.Label(self.quadro_momentos_uma_excentricidade_momento)
                self.texto_titulo_momentos_uma_excentricidade_momento.grid(row=0, column=0, columnspan=2, sticky="w", padx=padx, pady=pady)

                self.separador_momentos_uma_excentricidade_10 = ttk.Separator(self.tela_resultados_momentos_uma_excentricidade, orient="horizontal")
                self.separador_momentos_uma_excentricidade_10.pack(fill="x")

                self.quadro_momentos_uma_excentricidade_cortante = ttk.Frame(self.tela_resultados_momentos_uma_excentricidade, padding=5)
                self.quadro_momentos_uma_excentricidade_cortante.pack(expand=True, fill="both", anchor="n")
                self.quadro_momentos_uma_excentricidade_cortante.columnconfigure(0, weight=1)
                self.quadro_momentos_uma_excentricidade_cortante.columnconfigure(1, weight=1)
                self.texto_titulo_momentos_uma_excentricidade_cortante = ttk.Label(self.quadro_momentos_uma_excentricidade_cortante)
                self.texto_titulo_momentos_uma_excentricidade_cortante.grid(row=0, column=0, columnspan=2, sticky="w", padx=padx, pady=pady)

                latex_pressao_solo_pd_1: list = [
                    r"p_d \geq \left\{ \begin{array}{l} 0.8 \cdot \sigma_{max} \\ \dfrac{\sigma_{max} + \sigma_{min}}{2} \end{array} \right."
                ]
                latex_pressao_solo_pd_2: list = [
                    rf"p_d \geq \left\{{ \begin{{array}}{{l}} 0.8 \cdot {self.sigma1} \\ \dfrac{{{self.sigma1} + {self.sigma4}}}{{2}} \end{{array}} \right.",
                ]
                latex_pressao_solo_pd_3: list = [
                    rf"p_d \geq \left\{{ \begin{{array}}{{l}} {0.8 * self.sigma1} \\ {(self.sigma1 + self.sigma4) / 2} \end{{array}} \right.",
                    rf"p_d = {self.p_d} \ \mathrm{{{self.unidades["tensão"]}}}"
                ]
                imagem_pressao_solo_pd_1 = Imagem_Latex.criar_imagem(latex_pressao_solo_pd_1)
                self.texto_pressao_solo_pd_1_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_pressao,image=imagem_pressao_solo_pd_1)
                self.texto_pressao_solo_pd_1_equacao.image = imagem_pressao_solo_pd_1
                self.texto_pressao_solo_pd_1_equacao.grid(row=1,column=0,sticky="w",padx=padx,pady=pady)
                imagem_pressao_solo_pd_2 = Imagem_Latex.criar_imagem(latex_pressao_solo_pd_2)
                self.texto_pressao_solo_pd_2_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_pressao,image=imagem_pressao_solo_pd_2)
                self.texto_pressao_solo_pd_2_equacao.image = imagem_pressao_solo_pd_2
                self.texto_pressao_solo_pd_2_equacao.grid(row=2,column=0,sticky="w",padx=padx,pady=pady)
                imagem_pressao_solo_pd_3 = Imagem_Latex.criar_imagem(latex_pressao_solo_pd_3)
                self.texto_pressao_solo_pd_3_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_pressao,image=imagem_pressao_solo_pd_3)
                self.texto_pressao_solo_pd_3_equacao.image = imagem_pressao_solo_pd_3
                self.texto_pressao_solo_pd_3_equacao.grid(row=3,column=0,sticky="w",padx=padx,pady=pady)

                latex_forca_normal: list = [
                    r"N_d = p_d \cdot S_{sap}",
                    rf"N_d = {self.p_d} \cdot {self.S_sap}",
                    rf"N_d = {self.N_d} \ \mathrm{{{self.unidades["carga"]}}}"
                ]
                imagem_forca_normal = Imagem_Latex.criar_imagem(latex_forca_normal)
                self.texto_forca_normal_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_forca,image=imagem_forca_normal)
                self.texto_forca_normal_equacao.image = imagem_forca_normal
                self.texto_forca_normal_equacao.grid(row=1,column=0,sticky="w",padx=padx,pady=pady)

                if self.M_d == self.M_a:
                    latex_momento_maximo_A: list = [
                        r"M_{1Ad} = \dfrac{N_d}{4} \cdot \left ( \left ( \dfrac{A - a_p}{6} \right ) \cdot \left ( \dfrac{2 \cdot B + b_p}{B + b_p} \right ) + \dfrac{a_p}{6} \right )",
                        rf"M_{{1Ad}} = \dfrac{{{self.N_d}}}{{4}} \cdot \left ( \left ( \dfrac{{{lado} - {lado_pilar}}}{{6}} \right ) \cdot \left ( \dfrac{{2 \cdot {outro_lado} + {outro_pilar}}}{{{outro_lado} + {outro_pilar}}} \right ) + \dfrac{{{lado_pilar}}}{{6}} \right )",
                        rf"M_{{1Ad}} = {self.M_1Ad} \ \mathrm{{{self.unidades["momento"]}}}"
                    ]
                    latex_momento_maximo_B: list = [
                        r"M_{1Bd} = \dfrac{N_d}{4} \cdot \left ( \left ( \dfrac{B - b_p}{6} \right ) \cdot \left ( \dfrac{2 \cdot A + a_p}{A + a_p} \right ) + \dfrac{b_p}{6} \right )",
                        rf"M_{{1Bd}} = \dfrac{{{self.N_d}}}{{4}} \cdot \left ( \left ( \dfrac{{{outro_lado} - {outro_pilar}}}{{6}} \right ) \cdot \left ( \dfrac{{2 \cdot {lado} + {lado_pilar}}}{{{lado} + {lado_pilar}}} \right ) + \dfrac{{{outro_pilar}}}{{6}} \right )",
                        rf"M_{{1Bd}} = {self.M_1Bd} \ \mathrm{{{self.unidades["momento"]}}}"
                    ]
                else:
                    latex_momento_maximo_A: list = [
                        r"M_{1Ad} = \dfrac{N_d}{4} \cdot \left ( \left ( \dfrac{A - a_p}{6} \right ) \cdot \left ( \dfrac{2 \cdot B + b_p}{B + b_p} \right ) + \dfrac{a_p}{6} \right )",
                        rf"M_{{1Ad}} = \dfrac{{{self.N_d}}}{{4}} \cdot \left ( \left ( \dfrac{{{outro_lado} - {outro_pilar}}}{{6}} \right ) \cdot \left ( \dfrac{{2 \cdot {lado} + {lado_pilar}}}{{{lado} + {lado_pilar}}} \right ) + \dfrac{{{outro_pilar}}}{{6}} \right )",
                        rf"M_{{1Ad}} = {self.M_1Ad} \ \mathrm{{{self.unidades["momento"]}}}"
                    ]
                    latex_momento_maximo_B: list = [
                        r"M_{1Bd} = \dfrac{N_d}{4} \cdot \left ( \left ( \dfrac{B - b_p}{6} \right ) \cdot \left ( \dfrac{2 \cdot A + a_p}{A + a_p} \right ) + \dfrac{b_p}{6} \right )",
                        rf"M_{{1Bd}} = \dfrac{{{self.N_d}}}{{4}} \cdot \left ( \left ( \dfrac{{{lado} - {lado_pilar}}}{{6}} \right ) \cdot \left ( \dfrac{{2 \cdot {outro_lado} + {outro_pilar}}}{{{outro_lado} + {outro_pilar}}} \right ) + \dfrac{{{lado_pilar}}}{{6}} \right )",
                        rf"M_{{1Bd}} = {self.M_1Bd} \ \mathrm{{{self.unidades["momento"]}}}"
                    ]
                imagem_momento_maximo_A = Imagem_Latex.criar_imagem(latex_momento_maximo_A)
                self.texto_momento_maximo_A_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_momento,image=imagem_momento_maximo_A)
                self.texto_momento_maximo_A_equacao.image = imagem_momento_maximo_A
                self.texto_momento_maximo_A_equacao.grid(row=1,column=0,sticky="w",padx=padx,pady=pady)
                imagem_momento_maximo_B = Imagem_Latex.criar_imagem(latex_momento_maximo_B)
                self.texto_momento_maximo_B_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_momento,image=imagem_momento_maximo_B)
                self.texto_momento_maximo_B_equacao.image = imagem_momento_maximo_B
                self.texto_momento_maximo_B_equacao.grid(row=1,column=1,sticky="w",padx=padx,pady=pady)

                latex_cortante: list = [
                    r"V_{Ad} = V_{Bd} = \dfrac{N_d}{4} \cdot \left ( 1 - \dfrac{b_p}{B} \right ) \cdot \left ( 1 - \dfrac{a_p}{A} \right )",
                    rf"V_{{Ad}} = V_{{Bd}} = \dfrac{{{self.N_d}}}{{4}} \cdot \left ( 1 - \dfrac{{{self.b_p}}}{{{self.B}}} \right ) \cdot \left ( 1 - \dfrac{{{self.a_p}}}{{{self.A}}} \right )",
                    rf"V_{{Ad}} = V_{{Bd}} = {self.V_Ad} \ \mathrm{{{self.unidades["carga"]}}}"
                ]
                imagem_cortante = Imagem_Latex.criar_imagem(latex_cortante)
                self.texto_cortante_equacao = ttk.Label(self.quadro_momentos_uma_excentricidade_cortante,image=imagem_cortante)
                self.texto_cortante_equacao.image = imagem_cortante
                self.texto_cortante_equacao.grid(row=1,column=0,sticky="w",padx=padx,pady=pady)

        elif 0.5 > self.c_a / self.h:
            self.tentativa_area += 1
            self.base()
            self.altura()
            self.momentos_internos_1_excentricidade()

        elif self.c_a / self.h > 2:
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
        self.tela_tensoes_base = ttk.Labelframe(self.tela_lateral_scroll.inner, padding=5)
        self.tela_tensoes_base.pack(expand=True, fill="both", anchor="n")

        # configurações
        padx, pady = 5, 3

        # region excentricidades
        self.quadro_excentricidades = ttk.Frame(self.tela_tensoes_base, padding=5)
        self.quadro_excentricidades.pack(expand=True, fill="both", anchor="n")
        self.quadro_excentricidades.columnconfigure(0, weight=1)
        self.quadro_excentricidades.columnconfigure(1, weight=1)
        self.texto_titulo_excentricidades = ttk.Label(self.quadro_excentricidades)
        self.texto_titulo_excentricidades.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        latex_excentricidade_a: list = [
            r"e_a = \dfrac{M_a}{N_k}",
            rf"e_a = \dfrac{{{self.M_a}}}{{{self.N_k}}}",
            rf"e_a = {self.e_a} \ \mathrm{{{self.unidades["comprimento"]}}}"
        ]
        latex_excentricidade_b: list = [
            r"e_b = \dfrac{M_b}{N_k}",
            rf"e_b = \dfrac{{{self.M_b}}}{{{self.N_k}}}",
            rf"e_b = {self.e_b} \ \mathrm{{{self.unidades["comprimento"]}}}"
        ]
        imagem_excentricidade_a = Imagem_Latex.criar_imagem(latex_excentricidade_a)
        self.texto_excentricidade_a = ttk.Label(self.quadro_excentricidades,image=imagem_excentricidade_a)
        self.texto_excentricidade_a.image = imagem_excentricidade_a
        self.texto_excentricidade_a.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        imagem_excentricidade_b = Imagem_Latex.criar_imagem(latex_excentricidade_b)
        self.texto_excentricidade_b = ttk.Label(self.quadro_excentricidades,image=imagem_excentricidade_b)
        self.texto_excentricidade_b.image = imagem_excentricidade_b
        self.texto_excentricidade_b.grid(column=1,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_tensoes_base_1 = ttk.Separator(self.tela_tensoes_base,orient="horizontal")
        self.separador_tensoes_base_1.pack(fill="x")

        # region dados do ábaco
        self.quadro_abaco = ttk.Frame(self.tela_tensoes_base, padding=5)
        self.quadro_abaco.pack(expand=True, fill="both", anchor="n")
        self.quadro_abaco.columnconfigure(0, weight=1)
        self.quadro_abaco.columnconfigure(1, weight=1)
        self.texto_titulo_abaco = ttk.Label(self.quadro_abaco)
        self.texto_titulo_abaco.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        latex_eta_a: list = [
            r"\eta_a = \dfrac{e_a}{A}",
            rf"\eta_a = \dfrac{{{self.e_a}}}{{{self.A}}}",
            rf"\eta_a = {self.n_a}"
        ]
        latex_eta_b: list = [
            r"\eta_b = \dfrac{e_b}{B}",
            rf"\eta_b = \dfrac{{{self.e_b}}}{{{self.B}}}",
            rf"\eta_b = {self.n_b}"
        ]
        latex_abaco: list = [
            rf"\mathrm{{Zona}} = {self.zona}",
            rf"\lambda_1 = {self.lambda1}",
            rf"\lambda_4 = {self.lambda4}",
            rf"\alpha = {self.angulo}^\circ"
        ]
        imagem_eta_a = Imagem_Latex.criar_imagem(latex_eta_a)
        self.texto_eta_a = ttk.Label(self.quadro_abaco,image=imagem_eta_a)
        self.texto_eta_a.image = imagem_eta_a
        self.texto_eta_a.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        imagem_eta_b = Imagem_Latex.criar_imagem(latex_eta_b)
        self.texto_eta_b = ttk.Label(self.quadro_abaco,image=imagem_eta_b)
        self.texto_eta_b.image = imagem_eta_b
        self.texto_eta_b.grid(column=1,row=1,sticky="w",padx=padx,pady=pady)
        imagem_abaco = Imagem_Latex.criar_imagem(latex_abaco)
        self.texto_abaco = ttk.Label(self.quadro_abaco,image=imagem_abaco)
        self.texto_abaco.image = imagem_abaco
        self.texto_abaco.grid(column=0,row=2,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_tensoes_base_2 = ttk.Separator(self.tela_tensoes_base,orient="horizontal")
        self.separador_tensoes_base_2.pack(fill="x")

        # region tensões nos vértices
        self.quadro_tensoes_vertices = ttk.Frame(self.tela_tensoes_base, padding=5)
        self.quadro_tensoes_vertices.pack(expand=True, fill="both", anchor="n")
        self.quadro_tensoes_vertices.columnconfigure(0, weight=1)
        self.quadro_tensoes_vertices.columnconfigure(1, weight=1)
        self.texto_titulo_tensoes_vertices = ttk.Label(self.quadro_tensoes_vertices,text="Tensões nos vértices da sapata")
        self.texto_titulo_tensoes_vertices.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)

        latex_sigma1: list = [
            r"\sigma_1 = \dfrac{k_{maj} \cdot N_k}{\lambda_1 \cdot S_{sap}} \leq \dfrac{4}{3} \cdot P_{adm}",
            rf"\sigma_1 = \dfrac{{{self.k_maj} \cdot {self.N_k}}}{{{self.lambda1} \cdot {self.S_sap}}} \leq \dfrac{{4}}{{3}} \cdot {self.P_adm}",
            rf"\sigma_1 = {self.sigma1} \ \mathrm{{{self.unidades["tensão"]}}} \leq {self.sigma1_lim} \ \mathrm{{{self.unidades["tensão"]}}}"
        ]
        latex_sigma4: list = [
            r"\sigma_4 = \lambda_4 \cdot \sigma_1",
            rf"\sigma_4 = {self.lambda4} \cdot {self.sigma1}",
            rf"\sigma_4 = {self.sigma4} \ \mathrm{{{self.unidades["tensão"]}}}"
        ]
        imagem_sigma1 = Imagem_Latex.criar_imagem(latex_sigma1)
        self.texto_sigma1 = ttk.Label(self.quadro_tensoes_vertices,image=imagem_sigma1)
        self.texto_sigma1.image = imagem_sigma1
        self.texto_sigma1.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        imagem_sigma4 = Imagem_Latex.criar_imagem(latex_sigma4)
        self.texto_sigma4 = ttk.Label(self.quadro_tensoes_vertices,image=imagem_sigma4)
        self.texto_sigma4.image = imagem_sigma4
        self.texto_sigma4.grid(column=1,row=1,sticky="w",padx=padx,pady=pady)

        if self.rigidez:
            latex_sigma2: list = [
                r"\sigma_2 = \sigma_1 - \dfrac{(\sigma_1 - \sigma_4) \cdot \sin(\alpha)}{\sin(\alpha) + \cos(\alpha)}",
                rf"\sigma_2 = {self.sigma1} - \dfrac{{({self.sigma1} - {self.sigma4}) \cdot \sin({self.alpha_tensao})}}{{\sin({self.alpha_tensao}) + \cos({self.alpha_tensao})}}",
                rf"\sigma_2 = {self.sigma2} \ \mathrm{{{self.unidades["tensão"]}}}"
            ]
            latex_sigma3: list = [
                r"\sigma_3 = \sigma_1 - \dfrac{(\sigma_1 - \sigma_4) \cdot \cos(\alpha)}{\sin(\alpha) + \cos(\alpha)}",
                rf"\sigma_3 = {self.sigma1} - \dfrac{{({self.sigma1} - {self.sigma4}) \cdot \cos({self.alpha_tensao})}}{{\sin({self.alpha_tensao}) + \cos({self.alpha_tensao})}}",
                rf"\sigma_3 = {self.sigma3} \ \mathrm{{{self.unidades["tensão"]}}}"
            ]
            imagem_sigma2 = Imagem_Latex.criar_imagem(latex_sigma2)
            self.texto_sigma2 = ttk.Label(self.quadro_tensoes_vertices,image=imagem_sigma2)
            self.texto_sigma2.image = imagem_sigma2
            self.texto_sigma2.grid(column=0,row=2,sticky="w",padx=padx,pady=pady)
            imagem_sigma3 = Imagem_Latex.criar_imagem(latex_sigma3)
            self.texto_sigma3 = ttk.Label(self.quadro_tensoes_vertices,image=imagem_sigma3)
            self.texto_sigma3.image = imagem_sigma3
            self.texto_sigma3.grid(column=1,row=2,sticky="w",padx=padx,pady=pady)

        else:
            if self.sigma4 < 0:
                self.sigma4 = 0
                latex_sigma4_negativo: list = [
                    rf"\sigma_4 = {self.sigma4} \ \mathrm{{{self.unidades["tensão"]}}}"
                ]
                imagem_sigma4_negativo = Imagem_Latex.criar_imagem(latex_sigma4_negativo)
                self.texto_sigma4_negativo = ttk.Label(self.quadro_tensoes_vertices,image=imagem_sigma4_negativo)
                self.texto_sigma4_negativo.image = imagem_sigma4_negativo
                self.texto_sigma4_negativo.grid(column=1,row=2,sticky="w",padx=padx,pady=pady)
        # endregion

    def momentos_internos_2_excentricidade(self):
        # tela de momentos internos 2 excentricidades
        if self.tela_momentos_internos_2_excentricidade:
            self.tela_momentos_internos_2_excentricidade.destroy()
        self.tela_momentos_internos_2_excentricidade = ttk.Labelframe(self.tela_lateral_scroll.inner,padding=5)
        self.tela_momentos_internos_2_excentricidade.pack(expand=True,fill="both",anchor="n")

        # configurações
        padx, pady = 5, 3

        # region CEB-70
        self.quadro_ceb70 = ttk.Frame(self.tela_momentos_internos_2_excentricidade,padding=5)
        self.quadro_ceb70.pack(expand=True, fill="both", anchor="n")
        self.quadro_ceb70.columnconfigure(0, weight=1)

        self.texto_titulo_ceb70 = ttk.Label(self.quadro_ceb70)
        self.texto_titulo_ceb70.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        latex_ceb70: list = [
            r"\dfrac{h}{2} \leq c_a \leq 2h",
            rf"\dfrac{{{self.h}}}{{2}} \leq {self.c_a} \leq 2 \cdot {self.h}",
            rf"{self.h / 2} \leq {self.c_a} \leq {2 * self.h}"
        ]
        imagem_ceb70 = Imagem_Latex.criar_imagem(latex_ceb70)
        self.texto_ceb70 = ttk.Label(self.quadro_ceb70,image=imagem_ceb70)
        self.texto_ceb70.image = imagem_ceb70
        self.texto_ceb70.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)

        self.texto_ceb70_ok = ttk.Label(self.quadro_ceb70)
        self.texto_ceb70_ok.grid(column=0,row=2,sticky="w",padx=padx,pady=pady)

        if 0.5 <= self.c_a / self.h <= 2:
            self.separador_momentos_1 = ttk.Separator(self.tela_momentos_internos_2_excentricidade,orient="horizontal")
            self.separador_momentos_1.pack(fill="x")

            if self.rigidez:
                # region pressão no solo
                self.p_dA = aprox_valor(max(2 / 3 * self.sigma1, (self.sigma1 + self.sigma2) / 2))
                self.p_dB = aprox_valor(max(2 / 3 * self.sigma1, (self.sigma1 + self.sigma3) / 2))
                self.p_d = aprox_valor(max(self.p_dA, self.p_dB))

                self.quadro_pressao_solo = ttk.Frame(self.tela_momentos_internos_2_excentricidade,padding=5)
                self.quadro_pressao_solo.pack(expand=True,fill="both",anchor="n")
                self.quadro_pressao_solo.columnconfigure(0, weight=1)
                self.quadro_pressao_solo.columnconfigure(1, weight=1)

                self.texto_titulo_pressao_solo = ttk.Label(self.quadro_pressao_solo)
                self.texto_titulo_pressao_solo.grid(column=0,row=0,columnspan=2,sticky="w",padx=padx,pady=pady)
                latex_pressao_solo_a: list = [
                    r"p_{dA} \geq \max \left( \dfrac{2}{3}\sigma_1,\dfrac{\sigma_1+\sigma_2}{2} \right)",
                    rf"p_{{dA}} \geq \max \left( \dfrac{{2}}{{3}} \cdot {self.sigma1},\dfrac{{{self.sigma1}+{self.sigma2}}}{{2}} \right)",
                    rf"p_{{dA}} = {self.p_dA} \ \mathrm{{{self.unidades["tensão"]}}}"
                ]
                latex_pressao_solo_b: list = [
                    r"p_{dB} \geq \max \left( \dfrac{2}{3}\sigma_1,\dfrac{\sigma_1+\sigma_3}{2} \right)",
                    rf"p_{{dB}} \geq \max \left( \dfrac{{2}}{{3}} \cdot {self.sigma1},\dfrac{{{self.sigma1}+{self.sigma3}}}{{2}} \right)",
                    rf"p_{{dB}} = {self.p_dB} \ \mathrm{{{self.unidades["tensão"]}}}"
                ]
                imagem_pressao_solo_a = Imagem_Latex.criar_imagem(latex_pressao_solo_a)
                self.texto_pressao_solo_a = ttk.Label(self.quadro_pressao_solo,image=imagem_pressao_solo_a)
                self.texto_pressao_solo_a.image = imagem_pressao_solo_a
                self.texto_pressao_solo_a.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)

                imagem_pressao_solo_b = Imagem_Latex.criar_imagem(latex_pressao_solo_b)
                self.texto_pressao_solo_b = ttk.Label(self.quadro_pressao_solo,image=imagem_pressao_solo_b)
                self.texto_pressao_solo_b.image = imagem_pressao_solo_b
                self.texto_pressao_solo_b.grid(column=1,row=1,sticky="w",padx=padx,pady=pady)
                # endregion

                self.separador_momentos_2 = ttk.Separator(self.tela_momentos_internos_2_excentricidade,orient="horizontal")
                self.separador_momentos_2.pack(fill="x")

                # region distância seção S1
                self.x_A = aprox_valor(self.c_a + 0.15 * self.a_p)
                self.x_B = aprox_valor(self.c_b + 0.15 * self.b_p)

                self.quadro_distancia_s1 = ttk.Frame(self.tela_momentos_internos_2_excentricidade,padding=5)
                self.quadro_distancia_s1.pack(expand=True,fill="both",anchor="n")
                self.quadro_distancia_s1.columnconfigure(0, weight=1)
                self.quadro_distancia_s1.columnconfigure(1, weight=1)

                self.texto_titulo_distancia_s1 = ttk.Label(self.quadro_distancia_s1)
                self.texto_titulo_distancia_s1.grid(column=0,row=0,columnspan=2,sticky="w",padx=padx,pady=pady)
                latex_distancia_s1_a: list = [
                    r"x_A = c_a + 0.15 \cdot a_p",
                    rf"x_A = {self.c_a} + 0.15 \cdot {self.a_p}",
                    rf"x_A = {self.x_A} \ \mathrm{{{self.unidades["comprimento"]}}}"
                ]
                latex_distancia_s1_b: list = [
                    r"x_B = c_b + 0.15 \cdot b_p",
                    rf"x_B = {self.c_b} + 0.15 \cdot {self.b_p}",
                    rf"x_B = {self.x_B} \ \mathrm{{{self.unidades["comprimento"]}}}"
                ]
                imagem_distancia_s1_a = Imagem_Latex.criar_imagem(latex_distancia_s1_a)
                self.texto_distancia_s1_a = ttk.Label(self.quadro_distancia_s1,image=imagem_distancia_s1_a)
                self.texto_distancia_s1_a.image = imagem_distancia_s1_a
                self.texto_distancia_s1_a.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
                imagem_distancia_s1_b = Imagem_Latex.criar_imagem(latex_distancia_s1_b)
                self.texto_distancia_s1_b = ttk.Label(self.quadro_distancia_s1,image=imagem_distancia_s1_b)
                self.texto_distancia_s1_b.image = imagem_distancia_s1_b
                self.texto_distancia_s1_b.grid(column=1,row=1,sticky="w",padx=padx,pady=pady)
                # endregion

                self.separador_momentos_3 = ttk.Separator(self.tela_momentos_internos_2_excentricidade,orient="horizontal")
                self.separador_momentos_3.pack(fill="x")

                # region momentos fletores S1
                self.M_1Ad = aprox_valor(self.gama_f * self.p_dA * (self.x_A ** 2) * self.B / 2)
                self.M_1Bd = aprox_valor(self.gama_f * self.p_dB * (self.x_B ** 2) * self.A / 2)

                self.quadro_momentos_s1 = ttk.Frame(self.tela_momentos_internos_2_excentricidade,padding=5)
                self.quadro_momentos_s1.pack(expand=True,fill="both",anchor="n")
                self.quadro_momentos_s1.columnconfigure(0, weight=1)
                self.quadro_momentos_s1.columnconfigure(1, weight=1)

                self.texto_titulo_momentos_s1 = ttk.Label(self.quadro_momentos_s1)
                self.texto_titulo_momentos_s1.grid(column=0,row=0,columnspan=2,sticky="w",padx=padx,pady=pady)
                latex_momento_s1a: list = [
                    r"M_{1Ad} = \dfrac{\gamma_f \cdot p_{dA} \cdot x_A^2 \cdot B}{2}",
                    rf"M_{{1Ad}} = \dfrac{{{self.gama_f} \cdot {self.p_dA} \cdot ({self.x_A})^2 \cdot {self.B}}}{{2}}",
                    rf"M_{{1Ad}} = {self.M_1Ad} \ \mathrm{{{self.unidades["momento"]}}}"
                ]
                latex_momento_s1b: list = [
                    r"M_{1Bd} = \dfrac{\gamma_f \cdot p_{dB} \cdot x_B^2 \cdot A}{2}",
                    rf"M_{{1Bd}} = \dfrac{{{self.gama_f} \cdot {self.p_dB} \cdot ({self.x_B})^2 \cdot {self.A}}}{{2}}",
                    rf"M_{{1Bd}} = {self.M_1Bd} \ \mathrm{{{self.unidades["momento"]}}}"
                ]
                imagem_momento_s1a = Imagem_Latex.criar_imagem(latex_momento_s1a)
                self.texto_momento_s1a = ttk.Label(self.quadro_momentos_s1,image=imagem_momento_s1a)
                self.texto_momento_s1a.image = imagem_momento_s1a
                self.texto_momento_s1a.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
                imagem_momento_s1b = Imagem_Latex.criar_imagem(latex_momento_s1b)
                self.texto_momento_s1b = ttk.Label(self.quadro_momentos_s1,image=imagem_momento_s1b)
                self.texto_momento_s1b.image = imagem_momento_s1b
                self.texto_momento_s1b.grid(column=1,row=1,sticky="w",padx=padx,pady=pady)
                # endregion

            elif not self.rigidez:
                # region cálculos
                self.p_d = aprox_valor(max(0.8 * self.sigma1, (self.sigma1 + self.sigma4) / 2))
                self.N_d = aprox_valor(self.p_d * self.S_sap)
                lado = self.A
                lado_pilar = self.a_p
                outro_lado = self.B
                outro_pilar = self.b_p

                # área por trapézios
                self.M_1Ad = self.N_d / 4 * ((((lado - lado_pilar) / 6) * ((2 * outro_lado + outro_pilar) / (outro_lado + outro_pilar))) + lado_pilar / 6)
                self.M_1Bd = self.N_d / 4 * ((((outro_lado - outro_pilar) / 6) * ((2 * lado + lado_pilar) / (lado + lado_pilar))) + outro_pilar / 6)

                self.M_1Bd = aprox_valor(self.M_1Bd)
                self.M_1Ad = aprox_valor(self.M_1Ad)

                self.V_Ad = aprox_valor(self.N_d / 4 * (1 - self.b_p / self.B) * (1 - self.a_p / self.A))
                self.V_Bd = aprox_valor(self.N_d / 4 * (1 - self.b_p / self.B) * (1 - self.a_p / self.A))
                # endregion

                # region pressão no solo
                self.quadro_pressao_solo = ttk.Frame(self.tela_momentos_internos_2_excentricidade,padding=5)
                self.quadro_pressao_solo.pack(expand=True,fill="both",anchor="n")
                self.quadro_pressao_solo.columnconfigure(0, weight=1)

                self.texto_titulo_pressao_solo = ttk.Label(self.quadro_pressao_solo)
                self.texto_titulo_pressao_solo.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
                latex_pressao_solo: list = [
                    r"p_d \geq \max \left( 0.8 \cdot \sigma_{max}, \dfrac{\sigma_{max} + \sigma_{min}}{2} \right)",
                    rf"p_d \geq \max \left( 0.8 \cdot {self.sigma1}, \dfrac{{{self.sigma1} + {self.sigma4}}}{{2}} \right)",
                    rf"p_d = {self.p_d} \ \mathrm{{{self.unidades["tensão"]}}}"
                ]
                imagem_pressao_solo = Imagem_Latex.criar_imagem(latex_pressao_solo)
                self.texto_pressao_solo = ttk.Label(self.quadro_pressao_solo,image=imagem_pressao_solo)
                self.texto_pressao_solo.image = imagem_pressao_solo
                self.texto_pressao_solo.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
                # endregion

                self.separador_momentos_4 = ttk.Separator(self.tela_momentos_internos_2_excentricidade,orient="horizontal")
                self.separador_momentos_4.pack(fill="x")

                # region força normal
                self.quadro_forca_normal = ttk.Frame(self.tela_momentos_internos_2_excentricidade,padding=5)
                self.quadro_forca_normal.pack(expand=True,fill="both",anchor="n")
                self.texto_titulo_forca_normal = ttk.Label(self.quadro_forca_normal)
                self.texto_titulo_forca_normal.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
                latex_forca_normal: list = [
                    r"N_d = p_d \cdot S_{sap}",
                    rf"N_d = {self.p_d} \cdot {self.S_sap}",
                    rf"N_d = {self.N_d} \ \mathrm{{{self.unidades["carga"]}}}"
                ]
                imagem_forca_normal = Imagem_Latex.criar_imagem(latex_forca_normal)
                self.texto_forca_normal = ttk.Label(self.quadro_forca_normal,image=imagem_forca_normal)
                self.texto_forca_normal.image = imagem_forca_normal
                self.texto_forca_normal.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
                # endregion

                self.separador_momentos_5 = ttk.Separator(self.tela_momentos_internos_2_excentricidade,orient="horizontal")
                self.separador_momentos_5.pack(fill="x")

                # region momentos fletores máximos
                self.quadro_momentos_maximos = ttk.Frame(self.tela_momentos_internos_2_excentricidade,padding=5)
                self.quadro_momentos_maximos.pack(expand=True,fill="both",anchor="n")
                self.quadro_momentos_maximos.columnconfigure(0, weight=1)
                self.quadro_momentos_maximos.columnconfigure(1, weight=1)

                self.texto_titulo_momentos_maximos = ttk.Label(self.quadro_momentos_maximos)
                self.texto_titulo_momentos_maximos.grid(column=0,row=0,columnspan=2,sticky="w",padx=padx,pady=pady)
                latex_momento_maximo_a: list = [
                    r"M_{1Ad} = \dfrac{N_d}{4} \left( \dfrac{(A - a_p)}{6} \cdot \dfrac{(2B + b_p)}{(B + b_p)} + \dfrac{a_p}{6} \right)",
                    rf"M_{{1Ad}} = \dfrac{{{self.N_d}}}{{4}} \left( \dfrac{{({lado}-{lado_pilar})}}{{6}} \cdot \dfrac{{(2 \cdot {outro_lado}+{outro_pilar})}}{{({outro_lado}+{outro_pilar})}} + \dfrac{{{lado_pilar}}}{{6}} \right)",
                    rf"M_{{1Ad}} = {self.M_1Ad} \ \mathrm{{{self.unidades["momento"]}}}"
                ]
                latex_momento_maximo_b: list = [
                    r"M_{1Bd} = \dfrac{N_d}{4} \left( \dfrac{(B - b_p)}{6} \cdot \dfrac{(2A + a_p)}{(A + a_p)} + \dfrac{b_p}{6} \right)",
                    rf"M_{{1Bd}} = \dfrac{{{self.N_d}}}{{4}} \left( \dfrac{{({outro_lado}-{outro_pilar})}}{{6}} \cdot \dfrac{{(2 \cdot {lado}+{lado_pilar})}}{{({lado}+{lado_pilar})}} + \dfrac{{{outro_pilar}}}{{6}} \right)",
                    rf"M_{{1Bd}} = {self.M_1Bd} \ \mathrm{{{self.unidades["momento"]}}}"
                ]
                imagem_momento_maximo_a = Imagem_Latex.criar_imagem(latex_momento_maximo_a)
                self.texto_momento_maximo_a = ttk.Label(self.quadro_momentos_maximos,image=imagem_momento_maximo_a)
                self.texto_momento_maximo_a.image = imagem_momento_maximo_a
                self.texto_momento_maximo_a.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
                imagem_momento_maximo_b = Imagem_Latex.criar_imagem(latex_momento_maximo_b)
                self.texto_momento_maximo_b = ttk.Label(self.quadro_momentos_maximos,image=imagem_momento_maximo_b)
                self.texto_momento_maximo_b.image = imagem_momento_maximo_b
                self.texto_momento_maximo_b.grid(column=1,row=1,sticky="w",padx=padx,pady=pady)
                # endregion

                self.separador_momentos_6 = ttk.Separator(self.tela_momentos_internos_2_excentricidade,orient="horizontal")
                self.separador_momentos_6.pack(fill="x")

                # region esforço cortante
                self.quadro_cortante = ttk.Frame(self.tela_momentos_internos_2_excentricidade,padding=5)
                self.quadro_cortante.pack(expand=True,fill="both",anchor="n")
                self.texto_titulo_cortante = ttk.Label(self.quadro_cortante,text="Cálculo dos esforços cortantes máximos")
                self.texto_titulo_cortante.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
                latex_cortante: list = [
                    r"V_{Ad} = V_{Bd} = \dfrac{N_d}{4} \left(1 - \dfrac{b_p}{B} \right)\left(1 - \dfrac{a_p}{A} \right)",
                    rf"V_{{Ad}} = V_{{Bd}} = \dfrac{{{self.N_d}}}{{4}} \left(1 - \dfrac{{{self.b_p}}}{{{self.B}}} \right)\left(1 - \dfrac{{{self.a_p}}}{{{self.A}}} \right)",
                    rf"V_{{Ad}} = V_{{Bd}} = {self.V_Ad} \ \mathrm{{{self.unidades["carga"]}}}"
                ]
                imagem_cortante = Imagem_Latex.criar_imagem(latex_cortante)
                self.texto_cortante = ttk.Label(self.quadro_cortante,image=imagem_cortante)
                self.texto_cortante.image = imagem_cortante
                self.texto_cortante.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
                # endregion

        elif 0.5 > self.c_a / self.h:
            self.tentativa_area += 1
            self.base()
            self.tensoes_na_base()
            self.altura()
            self.momentos_internos_2_excentricidade()

        elif self.c_a / self.h > 2:
            self.tentativa_altura += 1
            self.base()
            self.tensoes_na_base()
            self.altura()
            self.momentos_internos_2_excentricidade()

    def armadura(self):
        # tela armaduras
        self.tela_armadura = ttk.Labelframe(self.tela_lateral_scroll.inner,padding=5)
        self.tela_armadura.pack(expand=True,fill="both",anchor="n")

        # configurações
        padx, pady = 5, 3

        # region área da armadura
        self.A_sA = aprox_valor(self.M_1Ad / (0.85 * self.d * self.f_yd))       # distribuída ao longo de B
        self.A_sB = aprox_valor(self.M_1Bd / (0.85 * self.d * self.f_yd))       # distribuída ao longo de A

        self.quadro_area_armadura = ttk.Frame(self.tela_armadura,padding=5)
        self.quadro_area_armadura.pack(expand=True,fill="both",anchor="n")
        self.quadro_area_armadura.columnconfigure(0, weight=1)
        self.quadro_area_armadura.columnconfigure(1, weight=1)

        self.texto_titulo_area_armadura = ttk.Label(self.quadro_area_armadura)
        self.texto_titulo_area_armadura.grid(column=0,row=0,columnspan=2,sticky="w",padx=padx,pady=pady)
        latex_area_armadura_a: list = [
            r"A_{sA} = \dfrac{M_{1Ad}}{0.85 \cdot d \cdot f_{yd}}",
            rf"A_{{sA}} = \dfrac{{{self.M_1Ad}}}{{0.85 \cdot {self.d} \cdot {self.f_yd}}}",
            rf"A_{{sA}} = {self.A_sA} \ \mathrm{{{self.unidades["área"]}}}"
        ]
        latex_area_armadura_b: list = [
            r"A_{sB} = \dfrac{M_{1Bd}}{0.85 \cdot d \cdot f_{yd}}",
            rf"A_{{sB}} = \dfrac{{{self.M_1Bd}}}{{0.85 \cdot {self.d} \cdot {self.f_yd}}}",
            rf"A_{{sB}} = {self.A_sB} \ \mathrm{{{self.unidades["área"]}}}"
        ]
        imagem_area_armadura_a = Imagem_Latex.criar_imagem(latex_area_armadura_a)
        self.texto_area_armadura_a = ttk.Label(self.quadro_area_armadura,image=imagem_area_armadura_a)
        self.texto_area_armadura_a.image = imagem_area_armadura_a
        self.texto_area_armadura_a.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        imagem_area_armadura_b = Imagem_Latex.criar_imagem(latex_area_armadura_b)
        self.texto_area_armadura_b = ttk.Label(self.quadro_area_armadura,image=imagem_area_armadura_b)
        self.texto_area_armadura_b.image = imagem_area_armadura_b
        self.texto_area_armadura_b.grid(column=1,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_armadura_1 = ttk.Separator(self.tela_armadura,orient="horizontal")
        self.separador_armadura_1.pack(fill="x")

        # region área por metro
        self.Tx_A = aprox_valor(self.A_sA / ((self.B - 2 * self.cobrimento) / 100))
        self.Tx_B = aprox_valor(self.A_sB / ((self.A - 2 * self.cobrimento) / 100))

        self.quadro_area_metro = ttk.Frame(self.tela_armadura,padding=5)
        self.quadro_area_metro.pack(expand=True,fill="both",anchor="n")
        self.quadro_area_metro.columnconfigure(0, weight=1)
        self.quadro_area_metro.columnconfigure(1, weight=1)

        self.texto_titulo_area_metro = ttk.Label(self.quadro_area_metro)
        self.texto_titulo_area_metro.grid(column=0,row=0,columnspan=2,sticky="w",padx=padx,pady=pady)
        latex_area_metro_a: list = [
            r"Tx_A = \dfrac{A_{sA}}{B - 2 \cdot c}",
            rf"Tx_A = \dfrac{{{self.A_sA}}}{{{self.B} - 2 \cdot {self.cobrimento}}}",
            rf"Tx_A = {self.Tx_A} \ \mathrm{{{self.unidades["área"]}/m}}"
        ]
        latex_area_metro_b: list = [
            r"Tx_B = \dfrac{A_{sB}}{A - 2 \cdot c}",
            rf"Tx_B = \dfrac{{{self.A_sB}}}{{{self.A} - 2 \cdot {self.cobrimento}}}",
            rf"Tx_B = {self.Tx_B} \ \mathrm{{{self.unidades["área"]}/m}}"
        ]
        imagem_area_metro_a = Imagem_Latex.criar_imagem(latex_area_metro_a)
        self.texto_area_metro_a = ttk.Label(self.quadro_area_metro,image=imagem_area_metro_a)
        self.texto_area_metro_a.image = imagem_area_metro_a
        self.texto_area_metro_a.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        imagem_area_metro_b = Imagem_Latex.criar_imagem(latex_area_metro_b)
        self.texto_area_metro_b = ttk.Label(self.quadro_area_metro,image=imagem_area_metro_b)
        self.texto_area_metro_b.image = imagem_area_metro_b
        self.texto_area_metro_b.grid(column=1,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_armadura_2 = ttk.Separator(self.tela_armadura,orient="horizontal")
        self.separador_armadura_2.pack(fill="x")

        # region número de barras
        area_bitola = ((self.bitola_sapata / 10 / 2) ** 2) * pi
        self.barras_A = aprox_valor(self.A_sA / area_bitola)
        self.barras_B = aprox_valor(self.A_sB / area_bitola)

        self.quadro_numero_barras = ttk.Frame(self.tela_armadura,padding=5)
        self.quadro_numero_barras.pack(expand=True,fill="both",anchor="n")
        self.quadro_numero_barras.columnconfigure(0, weight=1)
        self.quadro_numero_barras.columnconfigure(1, weight=1)

        self.texto_titulo_numero_barras = ttk.Label(self.quadro_numero_barras)
        self.texto_titulo_numero_barras.grid(column=0,row=0,columnspan=2,sticky="w",padx=padx,pady=pady)
        latex_numero_barras_a: list = [
            r"n_A = \dfrac{A_{sA}}{\pi \cdot \left(\dfrac{\phi}{2}\right)^2}",
            rf"n_A = \dfrac{{{self.A_sA}}}{{\pi \cdot \left(\dfrac{{{self.bitola_sapata / 10}}}{{2}}\right)^2}}",
            rf"n_A = {self.barras_A}"
        ]
        latex_numero_barras_b: list = [
            r"n_B = \dfrac{A_{sB}}{\pi \cdot \left(\dfrac{\phi}{2}\right)^2}",
            rf"n_B = \dfrac{{{self.A_sB}}}{{\pi \cdot \left(\dfrac{{{self.bitola_sapata / 10}}}{{2}}\right)^2}}",
            rf"n_B = {self.barras_B}"
        ]
        imagem_numero_barras_a = Imagem_Latex.criar_imagem(latex_numero_barras_a)
        self.texto_numero_barras_a = ttk.Label(self.quadro_numero_barras,image=imagem_numero_barras_a)
        self.texto_numero_barras_a.image = imagem_numero_barras_a
        self.texto_numero_barras_a.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        imagem_numero_barras_b = Imagem_Latex.criar_imagem(latex_numero_barras_b)
        self.texto_numero_barras_b = ttk.Label(self.quadro_numero_barras,image=imagem_numero_barras_b)
        self.texto_numero_barras_b.image = imagem_numero_barras_b
        self.texto_numero_barras_b.grid(column=1,row=1,sticky="w",padx=padx,pady=pady)

        if self.barras_A % 1 > 0:
            self.barras_A = int((self.barras_A // 1) + 1)
        if self.barras_B % 1 > 0:
            self.barras_B = int((self.barras_B // 1) + 1)

        latex_numero_barras_final: list = [
            rf"n_A = {self.barras_A}"
        ]
        imagem_numero_barras_final = Imagem_Latex.criar_imagem(latex_numero_barras_final)
        self.texto_numero_barras_final = ttk.Label(self.quadro_numero_barras,image=imagem_numero_barras_final)
        self.texto_numero_barras_final.image = imagem_numero_barras_final
        self.texto_numero_barras_final.grid(column=0,row=2,columnspan=1,sticky="w",padx=padx,pady=pady)
        latex_numero_barras_final1: list = [
            rf"n_B = {self.barras_B}"
        ]
        imagem_numero_barras_final1 = Imagem_Latex.criar_imagem(latex_numero_barras_final1)
        self.texto_numero_barras_final1 = ttk.Label(self.quadro_numero_barras,image=imagem_numero_barras_final1)
        self.texto_numero_barras_final1.image = imagem_numero_barras_final1
        self.texto_numero_barras_final1.grid(column=1,row=2,columnspan=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_armadura_3 = ttk.Separator(self.tela_armadura,orient="horizontal")
        self.separador_armadura_3.pack(fill="x")

        # region taxa de armadura
        self.rho_A = aprox_valor(self.barras_A * area_bitola / (100 * self.d))
        self.rho_B = aprox_valor(self.barras_B * area_bitola / (100 * self.d))

        self.quadro_taxa_armadura = ttk.Frame(self.tela_armadura,padding=5)
        self.quadro_taxa_armadura.pack(expand=True,fill="both",anchor="n")
        self.quadro_taxa_armadura.columnconfigure(0, weight=1)
        self.quadro_taxa_armadura.columnconfigure(1, weight=1)

        self.texto_titulo_taxa_armadura = ttk.Label(self.quadro_taxa_armadura)
        self.texto_titulo_taxa_armadura.grid(column=0,row=0,columnspan=2,sticky="w",padx=padx,pady=pady)
        latex_taxa_armadura_a: list = [
            r"\rho_A = \dfrac{n_A \cdot \pi \cdot \left(\dfrac{\phi}{2}\right)^2}{100 \cdot d}",
            rf"\rho_A = \dfrac{{{self.barras_A} \cdot \pi \cdot \left(\dfrac{{{self.bitola_sapata / 10}}}{{2}}\right)^2}}{{100 \cdot {self.d}}}",
            rf"\rho_A = {self.rho_A}"
        ]
        latex_taxa_armadura_b: list = [
            r"\rho_B = \dfrac{n_B \cdot \pi \cdot \left(\dfrac{\phi}{2}\right)^2}{100 \cdot d}",
            rf"\rho_B = \dfrac{{{self.barras_B} \cdot \pi \cdot \left(\dfrac{{{self.bitola_sapata / 10}}}{{2}}\right)^2}}{{100 \cdot {self.d}}}",
            rf"\rho_B = {self.rho_B}"
        ]
        imagem_taxa_armadura_a = Imagem_Latex.criar_imagem(latex_taxa_armadura_a)
        self.texto_taxa_armadura_a = ttk.Label(self.quadro_taxa_armadura,image=imagem_taxa_armadura_a)
        self.texto_taxa_armadura_a.image = imagem_taxa_armadura_a
        self.texto_taxa_armadura_a.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        imagem_taxa_armadura_b = Imagem_Latex.criar_imagem(latex_taxa_armadura_b)
        self.texto_taxa_armadura_b = ttk.Label(self.quadro_taxa_armadura,image=imagem_taxa_armadura_b)
        self.texto_taxa_armadura_b.image = imagem_taxa_armadura_b
        self.texto_taxa_armadura_b.grid(column=1,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_armadura_4 = ttk.Separator(self.tela_armadura,orient="horizontal")
        self.separador_armadura_4.pack(fill="x")

        # region espaçamento
        self.s_A = aprox_valor((self.B - 2 * self.cobrimento) / self.barras_A)
        self.s_B = aprox_valor((self.A - 2 * self.cobrimento) / self.barras_B)

        self.quadro_espacamento = ttk.Frame(self.tela_armadura,padding=5)
        self.quadro_espacamento.pack(expand=True,fill="both",anchor="n")
        self.quadro_espacamento.columnconfigure(0, weight=1)
        self.quadro_espacamento.columnconfigure(1, weight=1)

        self.texto_titulo_espacamento = ttk.Label(self.quadro_espacamento)
        self.texto_titulo_espacamento.grid(column=0,row=0,columnspan=2,sticky="w",padx=padx,pady=pady)
        latex_espacamento_a: list = [
            r"s_A = \dfrac{B - 2 \cdot c}{n_A}",
            rf"s_A = \dfrac{{{self.B} - 2 \cdot {self.cobrimento}}}{{{self.barras_A}}}",
            rf"s_A = {self.s_A} \ \mathrm{{{self.unidades["comprimento"]}}}"
        ]
        latex_espacamento_b: list = [
            r"s_B = \dfrac{A - 2 \cdot c}{n_B}",
            rf"s_B = \dfrac{{{self.A} - 2 \cdot {self.cobrimento}}}{{{self.barras_B}}}",
            rf"s_B = {self.s_B} \ \mathrm{{{self.unidades["comprimento"]}}}"
        ]
        imagem_espacamento_a = Imagem_Latex.criar_imagem(latex_espacamento_a)
        self.texto_espacamento_a = ttk.Label(self.quadro_espacamento,image=imagem_espacamento_a)
        self.texto_espacamento_a.image = imagem_espacamento_a
        self.texto_espacamento_a.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        imagem_espacamento_b = Imagem_Latex.criar_imagem(latex_espacamento_b)
        self.texto_espacamento_b = ttk.Label(self.quadro_espacamento,image=imagem_espacamento_b)
        self.texto_espacamento_b.image = imagem_espacamento_b
        self.texto_espacamento_b.grid(column=1,row=1,sticky="w",padx=padx,pady=pady)

        self.s_A = ((self.s_A // 0.5) + 1) / 2
        self.s_B = ((self.s_B // 0.5) + 1) / 2

        latex_espacamento_final: list = [
            rf"s_A = {self.s_A} \ \mathrm{{{self.unidades["comprimento"]}}}"
        ]
        imagem_espacamento_final = Imagem_Latex.criar_imagem(latex_espacamento_final)
        self.texto_espacamento_final = ttk.Label(self.quadro_espacamento,image=imagem_espacamento_final)
        self.texto_espacamento_final.image = imagem_espacamento_final
        self.texto_espacamento_final.grid(column=0,row=2,columnspan=1,sticky="w",padx=padx,pady=pady)
        latex_espacamento_final1: list = [
            rf"s_B = {self.s_B} \ \mathrm{{{self.unidades["comprimento"]}}}"
        ]
        imagem_espacamento_final1 = Imagem_Latex.criar_imagem(latex_espacamento_final1)
        self.texto_espacamento_final1 = ttk.Label(self.quadro_espacamento,image=imagem_espacamento_final1)
        self.texto_espacamento_final1.image = imagem_espacamento_final1
        self.texto_espacamento_final1.grid(column=1,row=2,columnspan=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_armadura_5 = ttk.Separator(self.tela_armadura,orient="horizontal")
        self.separador_armadura_5.pack(fill="x")

        # region comprimento de ancoragem
        self.l_b_sap = aprox_valor(self.ancoragem(self.bitola_sapata) / 10)
        self.gancho_vert = int((self.h_0 - 2 * (self.cobrimento + self.bitola_sapata / 20)) // 1)
        self.gancho_incl = int((self.l_b_sap - self.gancho_vert) // 1 + 1)

        self.quadro_ancoragem = ttk.Frame(self.tela_armadura,padding=5)
        self.quadro_ancoragem.pack(expand=True,fill="both",anchor="n")
        self.quadro_ancoragem.columnconfigure(0, weight=1)
        self.quadro_ancoragem.columnconfigure(1, weight=1)

        self.texto_titulo_ancoragem = ttk.Label(self.quadro_ancoragem)
        self.texto_titulo_ancoragem.grid(column=0,row=0,columnspan=2,sticky="w",padx=padx,pady=pady)
        latex_ancoragem: list = [
            rf"l_{{b,nec}} = {self.l_b_sap} \ \mathrm{{{self.unidades["comprimento"]}}}",
            rf"gancho_{{vert}} = {self.gancho_vert} \ \mathrm{{{self.unidades["comprimento"]}}}",
            rf"gancho_{{incl}} = {self.gancho_incl} \ \mathrm{{{self.unidades["comprimento"]}}}"
        ]
        imagem_ancoragem = Imagem_Latex.criar_imagem(latex_ancoragem)
        self.texto_ancoragem = ttk.Label(self.quadro_ancoragem,image=imagem_ancoragem)
        self.texto_ancoragem.image = imagem_ancoragem
        self.texto_ancoragem.grid(column=0,row=1,columnspan=2,sticky="w",padx=padx,pady=pady)
        # endregion

    def detalhamento(self):
        # tela detalhamento
        if self.tela_detalhamento:
            self.tela_detalhamento.destroy()
        self.tela_detalhamento = ttk.Labelframe(self.tela_lateral_scroll.inner,padding=5)
        self.tela_detalhamento.pack(expand=True,fill="both",anchor="n")

        # configurações
        largura_canvas = self.A + 100
        altura_canvas = 20 + self.B + 30 + self.gancho_vert + self.gancho_incl * sin(radians(self.alfa_inca)) + 50 + 50 + self.h - self.cobrimento + 30 + 20
        espessura_estrutura = 1
        espessura_barras = 3

        # region desenho plano
        self.canvas_detalhamento = tkinter.Canvas(self.tela_detalhamento,width=largura_canvas,height=altura_canvas)
        self.canvas_detalhamento.pack(expand=True,fill="both",anchor="center")

        # coordenadas base
        x0 = 20
        y0 = 20
        x1 = x0 + self.A
        y1 = y0 + self.B
        xp0 = x0 + self.A / 2 - self.a_p / 2
        yp0 = y0 + self.B / 2 - self.b_p / 2
        xp1 = x0 + self.A / 2 + self.a_p / 2
        yp1 = y0 + self.B / 2 + self.b_p / 2

        # sapata
        self.canvas_detalhamento.create_rectangle(x0,y0,x1,y1,width=espessura_estrutura)
        # pilar
        self.canvas_detalhamento.create_rectangle(xp0,yp0,xp1,yp1,width=espessura_estrutura,fill="#d9d9d9")
        # diagonais
        self.canvas_detalhamento.create_line(x0,y0,xp0,yp0)
        self.canvas_detalhamento.create_line(x0,y1,xp0,yp1)
        self.canvas_detalhamento.create_line(x1,y0,xp1,yp0)
        self.canvas_detalhamento.create_line(x1,y1,xp1,yp1)
        # textos das dimensões
        self.canvas_detalhamento.create_text(x0 + self.A / 2,y0,anchor="s",text=f"{self.A}")
        self.canvas_detalhamento.create_text(x0,y0 + self.B / 2,angle=90,anchor="s",text=f"{self.B}")
        self.canvas_detalhamento.create_text(x0 + self.A / 2,yp0,anchor="s",text=f"{self.a_p}")
        self.canvas_detalhamento.create_text(xp0,y0 + self.B / 2,angle=90,anchor="s",text=f"{self.b_p}")
        # setas armaduras
        self.canvas_detalhamento.create_line(x0 + 5 / 6 * self.A,y0,x0 + 5 / 6 * self.A,y1,width=1,arrow="both")
        self.canvas_detalhamento.create_line(x0,y0 + 1 / 5 * self.B,x1,y0 + 1 / 5 * self.B,width=1,arrow="both")
        self.canvas_detalhamento.create_text(x0 + 5 / 6 * self.A - 1,y0 + self.B / 2, anchor="s", angle=90,text=f"N1 - {self.barras_A} c/{self.s_A}")
        self.canvas_detalhamento.create_text(x0 + self.A / 2,y0 + 1 / 5 * self.B,anchor="s",text=f"N2 - {self.barras_B} c/{self.s_B}")
        # endregion

        # region barra A
        base_barraA = 20 + self.B + 30 + self.gancho_vert + self.gancho_incl * sin(radians(self.alfa_inca))
        x1_barraA = x0+ self.cobrimento+ self.gancho_incl * cos(radians(self.alfa_inca))
        y1_barraA = base_barraA - self.gancho_vert - self.gancho_incl * sin(radians(self.alfa_inca))
        x2_barraA = x0 + self.cobrimento
        y2_barraA = base_barraA - self.gancho_vert
        x3_barraA = x0 + self.cobrimento
        y3_barraA = base_barraA
        x4_barraA = x0 + self.A - self.cobrimento
        y4_barraA = y3_barraA
        x5_barraA = x0 + self.A - self.cobrimento
        y5_barraA = y2_barraA
        x6_barraA = x0 + self.A - self.cobrimento - self.gancho_incl * cos(radians(self.alfa_inca))
        y6_barraA = y1_barraA
        C_A = self.A - self.cobrimento * 2 + (self.gancho_vert + self.gancho_incl) * 2

        self.canvas_detalhamento.create_line(x1_barraA, y1_barraA, x2_barraA, y2_barraA, x3_barraA, y3_barraA, x4_barraA, y4_barraA, x5_barraA, y5_barraA, x6_barraA, y6_barraA, width=espessura_barras)
        self.canvas_detalhamento.create_text(x0 + self.A / 2, y3_barraA, anchor="n", text=(f"{self.barras_A} N1 - "f"Ø {self.bitola_sapata} "f"{self.unidades['bitola']} "f"c/{self.s_A} "f"C = {C_A}"))
        self.canvas_detalhamento.create_text(x0 + self.A / 2, y3_barraA, anchor="s", text=f"{self.A - self.cobrimento * 2}")
        self.canvas_detalhamento.create_text(x2_barraA, y3_barraA - self.gancho_vert / 2,anchor="n", angle=90, text=f"{self.gancho_vert}")
        self.canvas_detalhamento.create_text(x4_barraA, y3_barraA - self.gancho_vert / 2,anchor="n", angle=270, text=f"{self.gancho_vert}")
        self.canvas_detalhamento.create_text(x2_barraA + self.gancho_incl * cos(radians(self.alfa_inca)) / 2, y2_barraA - self.gancho_incl * sin(radians(self.alfa_inca)) / 2, anchor="s",angle=self.alfa_inca, text=f"{self.gancho_incl}")
        self.canvas_detalhamento.create_text(x4_barraA - self.gancho_incl * cos(radians(self.alfa_inca)) / 2, y2_barraA - self.gancho_incl * sin(radians(self.alfa_inca)) / 2, anchor="s",angle=-self.alfa_inca, text=f"{self.gancho_incl}")
        # endregion

        # region barra B
        base_barraB = 20 + self.A + 30 + self.gancho_vert + self.gancho_incl * cos(radians(90 - self.alfa_incb))
        x1_barraB = base_barraB - self.gancho_vert - self.gancho_incl * cos(radians(90 - self.alfa_incb))
        y1_barraB = y0+ self.cobrimento+ self.gancho_incl * sin(radians(90 - self.alfa_incb))
        x2_barraB = base_barraB - self.gancho_vert
        y2_barraB = y0 + self.cobrimento
        x3_barraB = base_barraB
        y3_barraB = y0 + self.cobrimento
        x4_barraB = x3_barraB
        y4_barraB = y0 + self.B - self.cobrimento
        x5_barraB = x2_barraB
        y5_barraB = y0 + self.B - self.cobrimento
        x6_barraB = x1_barraB
        y6_barraB = (y0+ self.B- self.cobrimento- self.gancho_incl * sin(radians(90 - self.alfa_incb)))
        C_B = (self.B- self.cobrimento * 2+ (self.gancho_vert + self.gancho_incl) * 2)

        self.canvas_detalhamento.create_line((x1_barraB, y1_barraB),(x2_barraB, y2_barraB),(x3_barraB, y3_barraB),(x4_barraB, y4_barraB),(x5_barraB, y5_barraB),(x6_barraB, y6_barraB),width=espessura_barras)
        self.canvas_detalhamento.create_text(x3_barraB,y0 + self.B / 2,anchor="n",angle=90,text=(f"{self.barras_B} N2 - "f"Ø {self.bitola_sapata} "f"{self.unidades['bitola']} "f"c/{self.s_B} "f"C = {C_B}"))
        self.canvas_detalhamento.create_text(x3_barraB,y0 + self.B / 2,anchor="s",angle=90,text=f"{self.B - self.cobrimento * 2}")
        self.canvas_detalhamento.create_text(x3_barraB - self.gancho_vert / 2,y2_barraB,anchor="n",text=f"{self.gancho_vert}")
        self.canvas_detalhamento.create_text(x3_barraB - self.gancho_vert / 2,y4_barraB,anchor="n",angle=180,text=f"{self.gancho_vert}")
        self.canvas_detalhamento.create_text(x2_barraB- self.gancho_incl * cos(radians(90 - self.alfa_incb)) / 2,y2_barraB+ self.gancho_incl * sin(radians(90 - self.alfa_incb)) / 2,anchor="s",angle=90 - self.alfa_incb,text=f"{self.gancho_incl}")
        self.canvas_detalhamento.create_text(x2_barraB- self.gancho_incl * cos(radians(90 - self.alfa_incb)) / 2,y4_barraB- self.gancho_incl * sin(radians(90 - self.alfa_incb)) / 2,anchor="s",angle=90 + self.alfa_incb,text=f"{self.gancho_incl}")
        # endregion

        # region perfil sapata
        p_x1 = x0 + self.A / 2 - self.a_p / 2
        p_y1 = base_barraA + 50
        p_x2 = p_x1
        p_y2 = p_y1 + 50
        p_x3 = x0
        p_y3 = p_y2 + self.h - self.h_0
        p_x4 = p_x3
        p_y4 = p_y2 + self.h
        p_x5 = x0 + self.A
        p_y5 = p_y4
        p_x6 = p_x5
        p_y6 = p_y3
        p_x7 = x0 + self.A / 2 + self.a_p / 2
        p_y7 = p_y2
        p_x8 = p_x7
        p_y8 = p_y1
        self.canvas_detalhamento.create_line(p_x1, p_y1, p_x2, p_y2, p_x3, p_y3, p_x4, p_y4, p_x5, p_y5, p_x6, p_y6, p_x7, p_y7, p_x8, p_y8, width=espessura_estrutura)
        # notação
        p_pil_nota_x1 = p_x8
        p_pil_nota_x2 = p_x5
        p_pil_nota_med = p_pil_nota_x1 + (p_pil_nota_x2 - p_pil_nota_x1) / 2
        p_pil_nota_y = p_y1 + 30
        self.canvas_detalhamento.create_line(p_pil_nota_x1, p_pil_nota_y, p_pil_nota_x2, p_pil_nota_y, arrow="both")
        self.canvas_detalhamento.create_text(p_pil_nota_med, p_pil_nota_y, anchor="s", text=f"{self.c_a}")

        p_cota_x1 = p_x5 + 30
        p_cota_x2 = p_x5 + 60
        self.canvas_detalhamento.create_line(p_cota_x1, p_y3, p_cota_x1, p_y3 - 15, arrow="first")
        self.canvas_detalhamento.create_line(p_cota_x1, p_y4, p_cota_x1, p_y4 + 15, arrow="first")
        self.canvas_detalhamento.create_text(p_cota_x1, p_y3 + (p_y4 - p_y3) / 2, anchor="center", angle=90, text=f"{self.h_0}")

        self.canvas_detalhamento.create_line(p_cota_x2, p_y2, p_cota_x2, p_y4, arrow="both")
        self.canvas_detalhamento.create_text(p_cota_x2, p_y2 + (p_y4 - p_y2) / 2, anchor="s", angle=90, text=f"{self.h}")

        self.canvas_detalhamento.create_line(p_x5 + 5, p_y5, p_cota_x2 + 5, p_y5)
        self.canvas_detalhamento.create_line(p_x6 + 5, p_y6, p_cota_x1 + 5, p_y6)
        self.canvas_detalhamento.create_line(p_x2, p_y2, p_x7, p_y7, dash=5, dashoffset=5)
        self.canvas_detalhamento.create_line(p_x7 + 5, p_y7, p_cota_x2 + 5, p_y7)

        # seguimento tracejado baixo
        ps_x1 = x0
        ps_y1 = y1 + 5
        ps_x2 = x1
        ps_y2 = p_y3 - 5
        self.canvas_detalhamento.create_line(ps_x1, ps_y1, ps_x1, ps_y2, dash=10)
        self.canvas_detalhamento.create_line(ps_x2, ps_y1, ps_x2, ps_y2, dash=10)
        # seguimento tracejado lateral
        psl_x1 = x1 + 5
        psl_y1 = y0
        psl_x2 = base_barraB + 20
        psl_y2 = y1
        self.canvas_detalhamento.create_line(psl_x1, psl_y1, psl_x2, psl_y1, dash=10)
        self.canvas_detalhamento.create_line(psl_x1, psl_y2, psl_x2, psl_y2, dash=10)
        # endregion

        # region perfil pilar
        # corte
        corte_x1 = p_x1 - 10
        corte_y1 = p_y1
        corte_x2 = x0 + self.A / 2 - 10
        corte_y2 = p_y1
        corte_x3 = corte_x2 + 5
        corte_y3 = p_y1 + 10
        corte_x4 = corte_x2 + 15
        corte_y4 = p_y1 - 10
        corte_x5 = corte_x2 + 20
        corte_y5 = p_y1
        corte_x6 = p_x7 + 10
        corte_y6 = p_y1
        self.canvas_detalhamento.create_line(corte_x1, corte_y1, corte_x2, corte_y2, corte_x3, corte_y3, corte_x4, corte_y4, corte_x5, corte_y5, corte_x6, corte_y6, width=espessura_estrutura)
        # barras
        p_barra_x1 = p_x1 + self.cobrimento
        p_barra_y1 = p_y1
        p_barra_x2 = p_barra_x1
        p_barra_y2 = p_y1 + 50 + self.d - (espessura_barras * 2)
        p_barra_x3 = p_barra_x1 + (p_x8 - p_x1 - self.cobrimento) / 3
        p_barra_y3 = p_barra_y2
        self.canvas_detalhamento.create_line(p_barra_x1, p_barra_y1, p_barra_x2, p_barra_y2, p_barra_x3, p_barra_y3, width=espessura_barras)
        p_barra_x4 = p_x8 - self.cobrimento
        p_barra_y4 = p_y1
        p_barra_x5 = p_barra_x4
        p_barra_y5 = p_y1 + 50 + self.d - (espessura_barras * 2)
        p_barra_x6 = p_barra_x4 - (p_x8 - p_x1 - self.cobrimento) / 3
        p_barra_y6 = p_barra_y5
        self.canvas_detalhamento.create_line(p_barra_x4, p_barra_y4, p_barra_x5, p_barra_y5, p_barra_x6, p_barra_y6, width=espessura_barras)
        # notação
        p_barra_nota_x1 = p_barra_x1
        p_barra_nota_y1 = p_y1 + 30
        p_barra_nota_x2 = p_barra_x1 - 15
        p_barra_nota_y2 = p_y1 + 15
        p_barra_nota_x3 = x0 + self.cobrimento
        p_barra_nota_y3 = p_y1 + 15
        p_barra_nota_med = p_barra_nota_x3 + (p_barra_nota_x2 - p_barra_nota_x3) / 2
        self.canvas_detalhamento.create_line(p_barra_nota_x1, p_barra_nota_y1, p_barra_nota_x2, p_barra_nota_y2, p_barra_nota_x3, p_barra_nota_y3, arrow="first")
        self.canvas_detalhamento.create_text(p_barra_nota_med, p_barra_nota_y2, anchor="s", text="Ø_pil")
        # endregion

        # region perfil barras
        # barra A
        x1_p_barra = x0 + self.cobrimento + self.gancho_incl * cos(radians(self.alfa_inca))
        y1_p_barra = p_y4 - self.cobrimento - self.gancho_vert - self.gancho_incl * sin(radians(self.alfa_inca))
        x2_p_barra = x0 + self.cobrimento
        y2_p_barra = p_y4 - self.cobrimento - self.gancho_vert
        x3_p_barra = x0 + self.cobrimento
        y3_p_barra = p_y4 - self.cobrimento
        x4_p_barra = x0 + self.A - self.cobrimento
        y4_p_barra = y3_p_barra
        x5_p_barra = x0 + self.A - self.cobrimento
        y5_p_barra = y2_p_barra
        x6_p_barra = x0 + self.A - self.cobrimento - self.gancho_incl * cos(radians(self.alfa_inca))
        y6_p_barra = y1_p_barra
        C_A = self.A - self.cobrimento * 2 + (self.gancho_vert + self.gancho_incl) * 2
        self.canvas_detalhamento.create_line(x1_p_barra, y1_p_barra, x2_p_barra, y2_p_barra, x3_p_barra, y3_p_barra, x4_p_barra, y4_p_barra, x5_p_barra, y5_p_barra, x6_p_barra, y6_p_barra, width=espessura_barras)
        # notação
        nba_x1 = x0 + (4 * self.A / 5)
        nba_y1 = y3_p_barra
        nba_x2 = nba_x1 + 15
        nba_y2 = nba_y1 + 30
        self.canvas_detalhamento.create_line(nba_x1, nba_y1, nba_x2, nba_y2, arrow="first")
        self.canvas_detalhamento.create_text(nba_x2, nba_y2, anchor="n", text=(f"{self.barras_A} N1"))

        # barra B
        p_circ_y = p_y4 - self.cobrimento - espessura_barras
        nbb_x = x0 + (self.A / 5) - 15
        nbb_y = nba_y1 + 30
        for i in range(self.barras_B):
            p_circ_x = x0 + self.cobrimento + espessura_barras + self.s_B * i
            self.canvas_detalhamento.create_oval(p_circ_x, p_circ_y, p_circ_x, p_circ_y, width=espessura_barras)
            #notação
            if i != 0 and i < self.barras_B / 5 + 1:
                self.canvas_detalhamento.create_line(p_circ_x, p_circ_y, nbb_x, nbb_y, arrow="first")
        self.canvas_detalhamento.create_text(nbb_x, nbb_y, anchor="n", text=(f"{self.barras_B} N2"))

        # endregion


    def diagonal_comprimida(self):
        # define a tela diagonal comprimida
        if self.tela_diagonal_comprimida:
            self.tela_diagonal_comprimida.destroy()
        self.tela_diagonal_comprimida = ttk.Labelframe(self.tela_lateral_scroll.inner,padding=5)
        self.tela_diagonal_comprimida.pack(expand=True,fill="both",anchor="n")
        # configurações
        padx, pady = 5, 3

        # region superfície crítica C'
        self.tela_C_linha = ttk.Labelframe(self.tela_diagonal_comprimida,padding=5)
        self.tela_C_linha.pack(expand=True,fill="both",anchor="n")
        self.tela_C_linha.columnconfigure(0, weight=1)
        self.tela_C_linha.columnconfigure(1, weight=1)

        # region distância a'
        a_ast = 2 * self.d
        if a_ast > self.c_a:
            a_ast = self.c_a
        if a_ast > self.c_b:
            a_ast = self.c_b

        self.quadro_distancia_a = ttk.Frame(self.tela_C_linha, padding=5)
        self.quadro_distancia_a.pack(expand=True,fill="both",anchor="n")
        self.quadro_distancia_a.columnconfigure(0, weight=1)
        self.quadro_distancia_a.columnconfigure(1, weight=1)
        self.texto_titulo_distancia_a = ttk.Label(self.quadro_distancia_a)
        self.texto_titulo_distancia_a.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        latex_distancia_a_ca: list = [
            r"a' = c_a \leq 2 \cdot d",
            rf"a' = {self.c_a} \leq 2 \cdot {self.d}"
        ]
        latex_distancia_a_cb: list = [
            r"a' = c_b \leq 2 \cdot d",
            rf"a' = {self.c_b} \leq 2 \cdot {self.d}"
        ]
        latex_distancia_a: list = [
            rf"a' = {a_ast} \ \mathrm{{{self.unidades["comprimento"]}}}"
        ]
        imagem_distancia_a_ca = Imagem_Latex.criar_imagem(latex_distancia_a_ca)
        self.texto_distancia_a_ca = ttk.Label(self.quadro_distancia_a,image=imagem_distancia_a_ca)
        self.texto_distancia_a_ca.image = imagem_distancia_a_ca
        self.texto_distancia_a_ca.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        imagem_distancia_a_cb = Imagem_Latex.criar_imagem(latex_distancia_a_cb)
        self.texto_distancia_a_cb = ttk.Label(self.quadro_distancia_a,image=imagem_distancia_a_cb)
        self.texto_distancia_a_cb.image = imagem_distancia_a_cb
        self.texto_distancia_a_cb.grid(column=1,row=1,sticky="w",padx=padx,pady=pady)
        imagem_distancia_a = Imagem_Latex.criar_imagem(latex_distancia_a)
        self.texto_distancia_a = ttk.Label(self.quadro_distancia_a,image=imagem_distancia_a)
        self.texto_distancia_a.image = imagem_distancia_a
        self.texto_distancia_a.grid(column=0,row=2,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_C_linha_1 = ttk.Separator(self.tela_C_linha,orient="horizontal")
        self.separador_C_linha_1.pack(fill="x")

        # region área limitada pelo contorno C'
        A_Clinha = aprox_valor(self.a_p * self.b_p+ 2 * self.a_p * a_ast+ 2 * self.b_p * a_ast+ pi * a_ast ** 2)

        self.quadro_area_C_linha = ttk.Frame(self.tela_C_linha, padding=5)
        self.quadro_area_C_linha.pack(expand=True,fill="both",anchor="n")
        self.texto_titulo_area_C_linha = ttk.Label(self.quadro_area_C_linha)
        self.texto_titulo_area_C_linha.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        latex_area_C_linha: list = [
            r"A_{cont} = a_p \cdot b_p + 2 \cdot a_p \cdot a' + 2 \cdot b_p \cdot a' + \pi \cdot (a')^2",
            rf"A_{{cont}} = {self.a_p} \cdot {self.b_p} + 2 \cdot {self.a_p} \cdot {a_ast} + 2 \cdot {self.b_p} \cdot {a_ast} + \pi \cdot ({a_ast})^2",
            rf"A_{{cont}} = {A_Clinha} \ \mathrm{{{self.unidades["área"]}}}"
        ]
        imagem_area_C_linha = Imagem_Latex.criar_imagem(latex_area_C_linha)
        self.texto_area_C_linha = ttk.Label(self.quadro_area_C_linha,image=imagem_area_C_linha)
        self.texto_area_C_linha.image = imagem_area_C_linha
        self.texto_area_C_linha.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_C_linha_2 = ttk.Separator(self.tela_C_linha,orient="horizontal")
        self.separador_C_linha_2.pack(fill="x")

        # region força reduzida
        delta_F_Sd = aprox_valor(self.p_d * A_Clinha)
        self.F_Sd = aprox_valor(self.gama_f * self.N_k)
        F_Sd_red = aprox_valor(self.F_Sd - delta_F_Sd)

        self.quadro_forca_reduzida = ttk.Frame(self.tela_C_linha, padding=5)
        self.quadro_forca_reduzida.pack(expand=True,fill="both",anchor="n")
        self.texto_titulo_forca_reduzida = ttk.Label(self.quadro_forca_reduzida)
        self.texto_titulo_forca_reduzida.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        latex_forca_reduzida: list = [
            r"F_{Sd,red} = \gamma_f \cdot N_k - p_d \cdot A_{cont}",
            rf"F_{{Sd,red}} = {self.gama_f} \cdot {self.N_k} - {self.p_d} \cdot {A_Clinha}",
            rf"F_{{Sd,red}} = {F_Sd_red} \ \mathrm{{{self.unidades["carga"]}}}"
        ]
        imagem_forca_reduzida = Imagem_Latex.criar_imagem(latex_forca_reduzida)
        self.texto_forca_reduzida = ttk.Label(self.quadro_forca_reduzida,image=imagem_forca_reduzida)
        self.texto_forca_reduzida.image = imagem_forca_reduzida
        self.texto_forca_reduzida.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_C_linha_3 = ttk.Separator(self.tela_C_linha,orient="horizontal")
        self.separador_C_linha_3.pack(fill="x")

        # region perímetro do contorno C'
        self.u = aprox_valor(2 * (self.a_p + self.b_p)+ 2 * pi * a_ast)

        self.quadro_perimetro_C_linha = ttk.Frame(self.tela_C_linha, padding=5)
        self.quadro_perimetro_C_linha.pack(expand=True,fill="both",anchor="n")
        self.texto_titulo_perimetro_C_linha = ttk.Label(self.quadro_perimetro_C_linha)
        self.texto_titulo_perimetro_C_linha.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        latex_perimetro_C_linha: list = [
            r"u' = 2 \cdot a_p + 2 \cdot b_p + 2 \cdot \pi \cdot a'",
            rf"u' = 2 \cdot {self.a_p} + 2 \cdot {self.b_p} + 2 \cdot \pi \cdot {a_ast}",
            rf"u' = {self.u} \ \mathrm{{{self.unidades["comprimento"]}}}"
        ]
        imagem_perimetro_C_linha = Imagem_Latex.criar_imagem(latex_perimetro_C_linha)
        self.texto_perimetro_C_linha = ttk.Label(self.quadro_perimetro_C_linha,image=imagem_perimetro_C_linha)
        self.texto_perimetro_C_linha.image = imagem_perimetro_C_linha
        self.texto_perimetro_C_linha.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_C_linha_4 = ttk.Separator(self.tela_C_linha,orient="horizontal")
        self.separador_C_linha_4.pack(fill="x")

        # region altura útil
        d_C = aprox_valor(((self.d- (self.h - self.h_0) * a_ast / self.c_a)+ (self.d- (self.h - self.h_0) * a_ast / self.c_b)) / 2)

        self.quadro_altura_util_C_linha = ttk.Frame(self.tela_C_linha,padding=5)
        self.quadro_altura_util_C_linha.pack(expand=True,fill="both",anchor="n")
        self.texto_titulo_altura_util_C_linha = ttk.Label(self.quadro_altura_util_C_linha)
        self.texto_titulo_altura_util_C_linha.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        latex_altura_util_C_linha: list = [
            r"d' = \dfrac{d_a + d_b}{2}",
            r"d' = \dfrac{(d - (h - h_0)\cdot \dfrac{a'}{c_a}) + (d - (h - h_0)\cdot \dfrac{a'}{c_b})}{2}",
            rf"d' = \dfrac{{({self.d} - ({self.h} - {self.h_0}) \cdot \dfrac{{{a_ast}}}{{{self.c_a}}}) + ({self.d} - ({self.h} - {self.h_0}) \cdot \dfrac{{{a_ast}}}{{{self.c_b}}})}}{{2}}",
            rf"d' = {d_C} \ \mathrm{{{self.unidades["comprimento"]}}}"
        ]
        imagem_altura_util_C_linha = Imagem_Latex.criar_imagem(latex_altura_util_C_linha)
        self.texto_altura_util_C_linha = ttk.Label(self.quadro_altura_util_C_linha,image=imagem_altura_util_C_linha)
        self.texto_altura_util_C_linha.image = imagem_altura_util_C_linha
        self.texto_altura_util_C_linha.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_C_linha_5 = ttk.Separator(self.tela_C_linha,orient="horizontal")
        self.separador_C_linha_5.pack(fill="x")

        # region tensão de cisalhamento atuante
        self.quadro_tensao_atuante_C_linha = ttk.Frame(self.tela_C_linha,padding=5)
        self.quadro_tensao_atuante_C_linha.pack(expand=True,fill="both",anchor="n")
        self.quadro_tensao_atuante_C_linha.columnconfigure(0, weight=1)
        self.quadro_tensao_atuante_C_linha.columnconfigure(1, weight=1)

        if self.M_a == 0 and self.M_b == 0:
            self.tau_Sd1 = aprox_valor(F_Sd_red / (self.u * d_C))
            self.texto_titulo_tensao_atuante_C_linha = ttk.Label(self.quadro_tensao_atuante_C_linha)
            self.texto_titulo_tensao_atuante_C_linha.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
            latex_tensao_atuante: list = [
                r"\tau_{Sd} = \dfrac{F_{Sd,red}}{u' \cdot d'}",
                rf"\tau_{{Sd}} = \dfrac{{{F_Sd_red}}}{{{self.u} \cdot {d_C}}}",
                rf"\tau_{{Sd}} = {self.tau_Sd1} \ \mathrm{{{self.unidades["tensão"]}}}"
            ]
            imagem_tensao_atuante = Imagem_Latex.criar_imagem(latex_tensao_atuante)
            self.texto_tensao_atuante = ttk.Label(self.quadro_tensao_atuante_C_linha,image=imagem_tensao_atuante)
            self.texto_tensao_atuante.image = imagem_tensao_atuante
            self.texto_tensao_atuante.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)

        if self.M_a != 0:
            C_1 = self.a_p
            C_2 = self.b_p
            if C_1 / C_2 <= 0.5:
                KA = 0.45
            elif C_1 / C_2 <= 1.0:
                KA = 0.6
            elif C_1 / C_2 <= 2.0:
                KA = 0.7
            else:
                KA = 0.8
            W_p = aprox_valor((C_1 ** 2) / 2+ C_1 * C_2+ 4 * C_2 * d_C+ 16 * (d_C ** 2)+ 2 * pi * d_C * C_1)
            self.tau_Sd1A = aprox_valor(F_Sd_red / (self.u * d_C)+ KA * self.gama_f * self.M_a / (W_p * d_C))

            self.texto_titulo_tensao_atuante_A = ttk.Label(self.quadro_tensao_atuante_C_linha)
            self.texto_titulo_tensao_atuante_A.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
            latex_C1_A: list = [
                r"C_1 = a_p",
                rf"C_1 = {self.a_p} \ \mathrm{{{self.unidades["comprimento"]}}}"
            ]
            latex_C2_A: list = [
                r"C_2 = b_p",
                rf"C_2 = {self.b_p} \ \mathrm{{{self.unidades["comprimento"]}}}"
            ]
            latex_KA: list = [
                rf"\dfrac{{C_1}}{{C_2}} = \dfrac{{{C_1}}}{{{C_2}}}",
                rf"\dfrac{{C_1}}{{C_2}} = {aprox_valor(C_1 / C_2)} \rightarrow K = {KA}"
            ]
            latex_Wp_A: list = [
                r"W_p = \dfrac{(C_1)^2}{2} + C_1 \cdot C_2 + 4 \cdot C_2 \cdot d' + 16 \cdot (d')^2 + 2 \cdot \pi \cdot d' \cdot C_1",
                rf"W_p = \dfrac{{({C_1})^2}}{{2}} + {C_1} \cdot {C_2} + 4 \cdot {C_2} \cdot {d_C} + 16 \cdot ({d_C})^2 + 2 \cdot \pi \cdot {d_C} \cdot {C_1}",
                rf"W_p = {W_p} \ \mathrm{{{self.unidades["área"]}}}"
            ]
            latex_tau_SdA: list = [
                r"\tau_{SdA} = \dfrac{F_{Sd,red}}{u' \cdot d'} + \dfrac{K \cdot \gamma_f \cdot M_a}{W_p \cdot d'}",
                rf"\tau_{{SdA}} = \dfrac{{{F_Sd_red}}}{{{self.u} \cdot {d_C}}} + \dfrac{{{KA} \cdot {self.gama_f} \cdot {self.M_a}}}{{{W_p} \cdot {d_C}}}",
                rf"\tau_{{SdA}} = {self.tau_Sd1A} \ \mathrm{{{self.unidades["tensão"]}}}"
            ]
            imagem_C1_A = Imagem_Latex.criar_imagem(latex_C1_A)
            self.texto_C1_A = ttk.Label(self.quadro_tensao_atuante_C_linha,image=imagem_C1_A)
            self.texto_C1_A.image = imagem_C1_A
            self.texto_C1_A.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
            imagem_C2_A = Imagem_Latex.criar_imagem(latex_C2_A)
            self.texto_C2_A = ttk.Label(self.quadro_tensao_atuante_C_linha,image=imagem_C2_A)
            self.texto_C2_A.image = imagem_C2_A
            self.texto_C2_A.grid(column=1,row=1,sticky="w",padx=padx,pady=pady)
            imagem_KA = Imagem_Latex.criar_imagem(latex_KA)
            self.texto_KA = ttk.Label(self.quadro_tensao_atuante_C_linha,image=imagem_KA)
            self.texto_KA.image = imagem_KA
            self.texto_KA.grid(column=0,row=2,sticky="w",padx=padx,pady=pady)
            imagem_Wp_A = Imagem_Latex.criar_imagem(latex_Wp_A)
            self.texto_Wp_A = ttk.Label(self.quadro_tensao_atuante_C_linha,image=imagem_Wp_A)
            self.texto_Wp_A.image = imagem_Wp_A
            self.texto_Wp_A.grid(column=0,row=3,columnspan=2,sticky="w",padx=padx,pady=pady)
            imagem_tau_SdA = Imagem_Latex.criar_imagem(latex_tau_SdA)
            self.texto_tau_SdA = ttk.Label(self.quadro_tensao_atuante_C_linha,image=imagem_tau_SdA)
            self.texto_tau_SdA.image = imagem_tau_SdA
            self.texto_tau_SdA.grid(column=0,row=4,columnspan=2,sticky="w",padx=padx,pady=pady)

        if self.M_b != 0:
            C_1 = self.b_p
            C_2 = self.a_p
            if C_1 / C_2 <= 0.5:
                KB = 0.45
            elif C_1 / C_2 <= 1.0:
                KB = 0.6
            elif C_1 / C_2 <= 2.0:
                KB = 0.7
            else:
                KB = 0.8
            W_p = aprox_valor((C_1 ** 2) / 2+ C_1 * C_2+ 4 * C_2 * d_C+ 16 * (d_C ** 2)+ 2 * pi * d_C * C_1)
            self.tau_Sd1B = aprox_valor(F_Sd_red / (self.u * d_C)+ KB * self.gama_f * self.M_b / (W_p * d_C))

            self.texto_titulo_tensao_atuante_B = ttk.Label(self.quadro_tensao_atuante_C_linha)
            self.texto_titulo_tensao_atuante_B.grid(column=0,row=5,sticky="w",padx=padx,pady=pady)
            latex_C1_B: list = [
                r"C_1 = b_p",
                rf"C_1 = {self.b_p} \ \mathrm{{{self.unidades["comprimento"]}}}"
            ]
            latex_C2_B: list = [
                r"C_2 = a_p",
                rf"C_2 = {self.a_p} \ \mathrm{{{self.unidades["comprimento"]}}}"
            ]
            latex_KB: list = [
                r"\dfrac{C_1}{C_2}",
                rf"\dfrac{{C_1}}{{C_2}} = \dfrac{{{C_1}}}{{{C_2}}}",
                rf"\dfrac{{C_1}}{{C_2}} = {aprox_valor(C_1 / C_2)} \rightarrow K = {KB}"
            ]
            latex_Wp_B: list = [
                r"W_p = \dfrac{(C_1)^2}{2} + C_1 \cdot C_2 + 4 \cdot C_2 \cdot d' + 16 \cdot (d')^2 + 2 \cdot \pi \cdot d' \cdot C_1",
                rf"W_p = \dfrac{{({C_1})^2}}{{2}} + {C_1} \cdot {C_2} + 4 \cdot {C_2} \cdot {d_C} + 16 \cdot ({d_C})^2 + 2 \cdot \pi \cdot {d_C} \cdot {C_1}",
                rf"W_p = {W_p} \ \mathrm{{{self.unidades["área"]}}}"
            ]
            latex_tau_SdB: list = [
                r"\tau_{SdB} = \dfrac{F_{Sd,red}}{u' \cdot d'} + \dfrac{K \cdot \gamma_f \cdot M_b}{W_p \cdot d'}",
                rf"\tau_{{SdB}} = \dfrac{{{F_Sd_red}}}{{{self.u} \cdot {d_C}}} + \dfrac{{{KB} \cdot {self.gama_f} \cdot {self.M_b}}}{{{W_p} \cdot {d_C}}}",
                rf"\tau_{{SdB}} = {self.tau_Sd1B} \ \mathrm{{{self.unidades["tensão"]}}}"
            ]
            imagem_C1_B = Imagem_Latex.criar_imagem(latex_C1_B)
            self.texto_C1_B = ttk.Label(self.quadro_tensao_atuante_C_linha,image=imagem_C1_B)
            self.texto_C1_B.image = imagem_C1_B
            self.texto_C1_B.grid(column=0,row=6,sticky="w",padx=padx,pady=pady)
            imagem_C2_B = Imagem_Latex.criar_imagem(latex_C2_B)
            self.texto_C2_B = ttk.Label(self.quadro_tensao_atuante_C_linha,image=imagem_C2_B)
            self.texto_C2_B.image = imagem_C2_B
            self.texto_C2_B.grid(column=1,row=6,sticky="w",padx=padx,pady=pady)
            imagem_KB = Imagem_Latex.criar_imagem(latex_KB)
            self.texto_KB = ttk.Label(self.quadro_tensao_atuante_C_linha,image=imagem_KB)
            self.texto_KB.image = imagem_KB
            self.texto_KB.grid(column=0,row=7,sticky="w",padx=padx,pady=pady)
            imagem_Wp_B = Imagem_Latex.criar_imagem(latex_Wp_B)
            self.texto_Wp_B = ttk.Label(self.quadro_tensao_atuante_C_linha,image=imagem_Wp_B)
            self.texto_Wp_B.image = imagem_Wp_B
            self.texto_Wp_B.grid(column=0,row=8,columnspan=2,sticky="w",padx=padx,pady=pady)
            imagem_tau_SdB = Imagem_Latex.criar_imagem(latex_tau_SdB)
            self.texto_tau_SdB = ttk.Label(self.quadro_tensao_atuante_C_linha,image=imagem_tau_SdB)
            self.texto_tau_SdB.image = imagem_tau_SdB
            self.texto_tau_SdB.grid(column=0,row=9,columnspan=2,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_C_linha_6 = ttk.Separator(self.tela_C_linha,orient="horizontal")
        self.separador_C_linha_6.pack(fill="x")

        # region taxa geométrica
        rho = min(aprox_valor((self.rho_A * self.rho_B) ** 0.5),0.02)

        self.quadro_taxa_geometrica = ttk.Frame(self.tela_C_linha,padding=5)
        self.quadro_taxa_geometrica.pack(expand=True,fill="both",anchor="n")
        self.texto_titulo_taxa_geometrica = ttk.Label(self.quadro_taxa_geometrica)
        self.texto_titulo_taxa_geometrica.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        latex_taxa_geometrica: list = [
            r"\rho = \sqrt{\rho_A \cdot \rho_B} \leq 0.02",
            rf"\rho = \sqrt{{{self.rho_A} \cdot {self.rho_B}}} \leq 0.02",
            rf"\rho = {rho}"
        ]
        imagem_taxa_geometrica = Imagem_Latex.criar_imagem(latex_taxa_geometrica)
        self.texto_taxa_geometrica = ttk.Label(self.quadro_taxa_geometrica,image=imagem_taxa_geometrica)
        self.texto_taxa_geometrica.image = imagem_taxa_geometrica
        self.texto_taxa_geometrica.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_C_linha_7 = ttk.Separator(self.tela_C_linha,orient="horizontal")
        self.separador_C_linha_7.pack(fill="x")

        # region coeficiente de escala
        k_e = min(aprox_valor(1 + (20 / d_C) ** 0.5),2)

        self.quadro_coeficiente_escala = ttk.Frame(self.tela_C_linha,padding=5)
        self.quadro_coeficiente_escala.pack(expand=True,fill="both",anchor="n")
        self.texto_titulo_coeficiente_escala = ttk.Label(self.quadro_coeficiente_escala)
        self.texto_titulo_coeficiente_escala.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        latex_coeficiente_escala: list = [
            r"k_e = 1 + \sqrt{\dfrac{20}{d'}} \leq 2",
            rf"k_e = 1 + \sqrt{{\dfrac{{20}}{{{d_C}}}}} \leq 2",
            rf"k_e = {k_e}"
        ]
        imagem_coeficiente_escala = Imagem_Latex.criar_imagem(latex_coeficiente_escala)
        self.texto_coeficiente_escala = ttk.Label(self.quadro_coeficiente_escala,image=imagem_coeficiente_escala)
        self.texto_coeficiente_escala.image = imagem_coeficiente_escala
        self.texto_coeficiente_escala.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_C_linha_8 = ttk.Separator(self.tela_C_linha,orient="horizontal")
        self.separador_C_linha_8.pack(fill="x")

        # region resistência do concreto
        f_cd2 = aprox_valor(0.6* (1 - self.concreto / 250)* self.concreto/ (10 * self.gama_c))

        self.quadro_resistencia_concreto = ttk.Frame(self.tela_C_linha,padding=5)
        self.quadro_resistencia_concreto.pack(expand=True,fill="both",anchor="n")
        self.texto_titulo_resistencia_concreto = ttk.Label(self.quadro_resistencia_concreto)
        self.texto_titulo_resistencia_concreto.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        latex_resistencia_concreto: list = [
            r"f_{cd2} = 0.6 \cdot \left(1 - \dfrac{f_{ck}}{250}\right) \cdot \dfrac{f_{ck}}{10 \cdot \gamma_c}",
            rf"f_{{cd2}} = 0.6 \cdot \left(1 - \dfrac{{{self.concreto}}}{{250}}\right) \cdot \dfrac{{{self.concreto}}}{{10 \cdot {self.gama_c}}}",
            rf"f_{{cd2}} = {f_cd2} \ \mathrm{{{self.unidades["tensão"]}}}"
        ]
        imagem_resistencia_concreto = Imagem_Latex.criar_imagem(latex_resistencia_concreto)
        self.texto_resistencia_concreto = ttk.Label(self.quadro_resistencia_concreto,image=imagem_resistencia_concreto)
        self.texto_resistencia_concreto.image = imagem_resistencia_concreto
        self.texto_resistencia_concreto.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_C_linha_9 = ttk.Separator(self.tela_C_linha,orient="horizontal")
        self.separador_C_linha_9.pack(fill="x")

        # region tensão resistente
        self.tau_Rd1 = 0.13 * k_e * ((100 * rho * self.concreto) ** (1 / 3)) * 2 * d_C / a_ast
        self.tau_Rd1 = aprox_valor(min(self.tau_Rd1, 0.5 * f_cd2))

        self.quadro_tensao_resistente = ttk.Frame(self.tela_C_linha,padding=5)
        self.quadro_tensao_resistente.pack(expand=True,fill="both",anchor="n")
        self.texto_titulo_tensao_resistente = ttk.Label(self.quadro_tensao_resistente)
        self.texto_titulo_tensao_resistente.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        latex_tensao_resistente: list = [
            r"\tau_{Rd1} = 0.13 \cdot k_e \cdot (100 \cdot \rho \cdot f_{ck})^{1/3} \cdot \dfrac{2 \cdot d'}{a'} \leq 0.5 \cdot f_{cd2}",
            rf"\tau_{{Rd1}} = 0.13 \cdot {k_e} \cdot (100 \cdot {rho} \cdot {self.concreto})^{{1/3}} \cdot \dfrac{{2 \cdot {d_C}}}{{{a_ast}}} \leq {aprox_valor(0.5 * f_cd2)}",
            rf"\tau_{{Rd1}} = {self.tau_Rd1} \ \mathrm{{{self.unidades["tensão"]}}}"
        ]
        imagem_tensao_resistente = Imagem_Latex.criar_imagem(latex_tensao_resistente)
        self.texto_tensao_resistente = ttk.Label(self.quadro_tensao_resistente,image=imagem_tensao_resistente)
        self.texto_tensao_resistente.image = imagem_tensao_resistente
        self.texto_tensao_resistente.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_C_linha_10 = ttk.Separator(self.tela_C_linha,orient="horizontal")
        self.separador_C_linha_10.pack(fill="x")

        # region verificação superfície C'
        self.quadro_verificacao_C_linha = ttk.Frame(self.tela_C_linha,padding=5)
        self.quadro_verificacao_C_linha.pack(expand=True,fill="both",anchor="n")
        self.quadro_verificacao_C_linha.columnconfigure(0, weight=1)
        self.quadro_verificacao_C_linha.columnconfigure(1, weight=1)
        self.texto_titulo_verificacao_C_linha = ttk.Label(self.quadro_verificacao_C_linha)
        self.texto_titulo_verificacao_C_linha.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)

        if self.M_a == 0 and self.M_b == 0:
            latex_verificacao_sem_momento: list = [
                r"\tau_{Sd} \leq \tau_{Rd1}",
                rf"{self.tau_Sd1} \ \mathrm{{{self.unidades["tensão"]}}} \leq {self.tau_Rd1} \ \mathrm{{{self.unidades["tensão"]}}}"
            ]
            imagem_verificacao_sem_momento = Imagem_Latex.criar_imagem(latex_verificacao_sem_momento)
            self.texto_verificacao_sem_momento = ttk.Label(self.quadro_verificacao_C_linha,image=imagem_verificacao_sem_momento)
            self.texto_verificacao_sem_momento.image = imagem_verificacao_sem_momento
            self.texto_verificacao_sem_momento.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
            self.texto_resultado_verificacao_sem_momento = ttk.Label(self.quadro_verificacao_C_linha)
            self.texto_resultado_verificacao_sem_momento.grid(column=0,row=2,sticky="w",padx=padx,pady=pady)
        if self.M_a != 0:
            latex_verificacao_Ma: list = [
                r"\tau_{SdA} \leq \tau_{Rd1}",
                rf"{self.tau_Sd1A} \ \mathrm{{{self.unidades["tensão"]}}} \leq {self.tau_Rd1} \ \mathrm{{{self.unidades["tensão"]}}}"
            ]
            imagem_verificacao_Ma = Imagem_Latex.criar_imagem(latex_verificacao_Ma)
            self.texto_verificacao_Ma = ttk.Label(self.quadro_verificacao_C_linha,image=imagem_verificacao_Ma)
            self.texto_verificacao_Ma.image = imagem_verificacao_Ma
            self.texto_verificacao_Ma.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
            self.texto_resultado_verificacao_Ma = ttk.Label(self.quadro_verificacao_C_linha)
            self.texto_resultado_verificacao_Ma.grid(column=0,row=2,sticky="w",padx=padx,pady=pady)
        if self.M_b != 0:
            latex_verificacao_Mb: list = [
                r"\tau_{SdB} \leq \tau_{Rd1}",
                rf"{self.tau_Sd1B} \ \mathrm{{{self.unidades["tensão"]}}} \leq {self.tau_Rd1} \ \mathrm{{{self.unidades["tensão"]}}}"
            ]
            imagem_verificacao_Mb = Imagem_Latex.criar_imagem(latex_verificacao_Mb)
            self.texto_verificacao_Mb = ttk.Label(self.quadro_verificacao_C_linha,image=imagem_verificacao_Mb)
            self.texto_verificacao_Mb.image = imagem_verificacao_Mb
            coluna_Mb = 1 if self.M_a != 0 else 0
            self.texto_verificacao_Mb.grid(column=coluna_Mb,row=1,sticky="w",padx=padx,pady=pady)
            self.texto_resultado_verificacao_Mb = ttk.Label(self.quadro_verificacao_C_linha)
            self.texto_resultado_verificacao_Mb.grid(column=coluna_Mb,row=2,sticky="w",padx=padx,pady=pady)
        # endregion
        # endregion superfície crítica C'

        #####################################################################################################################################################################################################################
        # region superfície crítica C
        self.tela_superficie_C = ttk.Labelframe(self.tela_diagonal_comprimida,padding=5)
        self.tela_superficie_C.pack(expand=True,fill="both",anchor="n")
        self.tela_superficie_C.columnconfigure(0, weight=1)

        # region perímetro da superfície crítica
        self.u_0 = aprox_valor(2 * (self.a_p + self.b_p))
        self.F_Sd = self.gama_f * self.N_k

        self.quadro_perimetro_C = ttk.Frame(self.tela_superficie_C,padding=5)
        self.quadro_perimetro_C.pack(expand=True,fill="both",anchor="n")
        self.texto_titulo_perimetro_C = ttk.Label(self.quadro_perimetro_C)
        self.texto_titulo_perimetro_C.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        latex_perimetro_C: list = [
            r"u_0 = 2 \cdot (a_p + b_p)",
            rf"u_0 = 2 \cdot ({self.a_p} + {self.b_p})",
            rf"u_0 = {self.u_0} \ \mathrm{{{self.unidades["comprimento"]}}}"
        ]
        imagem_perimetro_C = Imagem_Latex.criar_imagem(latex_perimetro_C)
        self.texto_perimetro_C = ttk.Label(self.quadro_perimetro_C,image=imagem_perimetro_C)
        self.texto_perimetro_C.image = imagem_perimetro_C
        self.texto_perimetro_C.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_superficie_C_1 = ttk.Separator(self.tela_superficie_C,orient="horizontal")
        self.separador_superficie_C_1.pack(fill="x")

        # region tensão atuante
        self.tau_Sd = aprox_valor(self.F_Sd / (self.u_0 * self.d))

        self.quadro_tensao_atuante_C = ttk.Frame(self.tela_superficie_C,padding=5)
        self.quadro_tensao_atuante_C.pack(expand=True,fill="both",anchor="n")
        self.texto_titulo_tensao_atuante_C = ttk.Label(self.quadro_tensao_atuante_C)
        self.texto_titulo_tensao_atuante_C.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        latex_tensao_atuante_C: list = [
            r"\tau_{Sd} = \dfrac{\gamma_f \cdot N_k}{u_0 \cdot d}",
            rf"\tau_{{Sd}} = \dfrac{{{self.gama_f} \cdot {self.N_k}}}{{{self.u_0} \cdot {self.d}}}",
            rf"\tau_{{Sd}} = {self.tau_Sd} \ \mathrm{{{self.unidades["tensão"]}}}"
        ]
        imagem_tensao_atuante_C = Imagem_Latex.criar_imagem(latex_tensao_atuante_C)
        self.texto_tensao_atuante_C = ttk.Label(self.quadro_tensao_atuante_C,image=imagem_tensao_atuante_C)
        self.texto_tensao_atuante_C.image = imagem_tensao_atuante_C
        self.texto_tensao_atuante_C.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_superficie_C_2 = ttk.Separator(self.tela_superficie_C,orient="horizontal")
        self.separador_superficie_C_2.pack(fill="x")

        # region tensão resistente
        self.tau_Rd2 = aprox_valor(0.27* (1 - self.concreto / 250)* self.concreto/ (10 * self.gama_c))

        self.quadro_tensao_resistente_C = ttk.Frame(self.tela_superficie_C,padding=5)
        self.quadro_tensao_resistente_C.pack(expand=True,fill="both",anchor="n")
        self.texto_titulo_tensao_resistente_C = ttk.Label(self.quadro_tensao_resistente_C)
        self.texto_titulo_tensao_resistente_C.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        latex_tensao_resistente_C: list = [
            r"\tau_{Rd2} = 0.27 \cdot \left(1 - \dfrac{f_{ck}}{250}\right) \cdot \dfrac{f_{ck}}{10 \cdot \gamma_c}",
            rf"\tau_{{Rd2}} = 0.27 \cdot \left(1 - \dfrac{{{self.concreto}}}{{250}}\right) \cdot \dfrac{{{self.concreto}}}{{10 \cdot {self.gama_c}}}",
            rf"\tau_{{Rd2}} = {self.tau_Rd2} \ \mathrm{{{self.unidades["tensão"]}}}"
        ]
        imagem_tensao_resistente_C = Imagem_Latex.criar_imagem(latex_tensao_resistente_C)
        self.texto_tensao_resistente_C = ttk.Label(self.quadro_tensao_resistente_C,image=imagem_tensao_resistente_C)
        self.texto_tensao_resistente_C.image = imagem_tensao_resistente_C
        self.texto_tensao_resistente_C.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_superficie_C_3 = ttk.Separator(self.tela_superficie_C,orient="horizontal")
        self.separador_superficie_C_3.pack(fill="x")

        # region verificação superfície C
        self.quadro_verificacao_superficie_C = ttk.Frame(self.tela_superficie_C,padding=5)
        self.quadro_verificacao_superficie_C.pack(expand=True,fill="both",anchor="n")
        self.texto_titulo_verificacao_superficie_C = ttk.Label(self.quadro_verificacao_superficie_C)
        self.texto_titulo_verificacao_superficie_C.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        latex_verificacao_superficie_C: list = [
            r"\tau_{Sd} \leq \tau_{Rd2}",
            rf"{self.tau_Sd} \ \mathrm{{{self.unidades["tensão"]}}} \leq {self.tau_Rd2} \ \mathrm{{{self.unidades["tensão"]}}}"
        ]
        imagem_verificacao_superficie_C = Imagem_Latex.criar_imagem(latex_verificacao_superficie_C)
        self.texto_verificacao_superficie_C = ttk.Label(self.quadro_verificacao_superficie_C,image=imagem_verificacao_superficie_C)
        self.texto_verificacao_superficie_C.image = imagem_verificacao_superficie_C
        self.texto_verificacao_superficie_C.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        self.texto_resultado_superficie_C = ttk.Label(self.quadro_verificacao_superficie_C)
        self.texto_resultado_superficie_C.grid(column=0,row=2,sticky="w",padx=padx,pady=pady)
        # endregion

        # endregion superfície crítica C

    def forca_cortante(self):
        if self.A < 5 * self.d and self.B < 5 * self.d or self.rigidez:
            return

        # tela força cortante
        if self.tela_forca_cortante:
            self.tela_forca_cortante.destroy()
        self.tela_forca_cortante = ttk.Labelframe(self.tela_lateral_scroll.inner,padding=5)
        self.tela_forca_cortante.pack(expand=True, fill="both", anchor="n")
        # configurações
        padx, pady = 5, 3

        # valores
        V_SdA = aprox_valor(self.gama_f * self.V_Ad)
        V_SdB = aprox_valor(self.gama_f * self.V_Bd)
        tau_Rd = aprox_valor(0.25 * self.f_ctd)

        if self.unidades["comprimento"] == "m":
            altura = self.d
            k = 1.6 - self.d
        elif self.unidades["comprimento"] == "cm":
            altura = self.d / 100
            k = 1.6 - self.d / 100
        else:
            altura = self.d / 1000
            k = 1.6 - self.d / 1000
        k = abs(k)
        k = max(k, 1)

        area_bitola = ((self.bitola_sapata / 10 / 2) ** 2) * pi
        rho_1A = max(aprox_valor(self.barras_A * area_bitola / (100 * self.d)), 0.02)
        rho_1B = max(aprox_valor(self.barras_B * area_bitola / (100 * self.d)), 0.02)
        V_rd1A = aprox_valor((tau_Rd * k * (1.2 + 40 * rho_1A)) * 100 * self.d)
        V_rd1B = aprox_valor((tau_Rd * k * (1.2 + 40 * rho_1B)) * 100 * self.d)

        # region força cortante
        self.quadro_forca_cortante = ttk.Frame(self.tela_forca_cortante,padding=5)
        self.quadro_forca_cortante.pack(expand=True,fill="both",anchor="n")
        self.quadro_forca_cortante.columnconfigure(0, weight=1)
        self.quadro_forca_cortante.columnconfigure(1, weight=1)

        self.texto_titulo_forca_cortante = ttk.Label(self.quadro_forca_cortante)
        self.texto_titulo_forca_cortante.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        if self.A >= 5 * self.d:
            latex_forca_cortante_A: list = [
                r"V_{SdA} = \gamma_f \cdot V_{Ad}",
                rf"V_{{SdA}} = {self.gama_f} \cdot {self.V_Ad}",
                rf"V_{{SdA}} = {V_SdA} \ \mathrm{{{self.unidades["carga"]}}}"
            ]
            imagem_forca_cortante_A = Imagem_Latex.criar_imagem(latex_forca_cortante_A)
            self.texto_forca_cortante_A = ttk.Label(self.quadro_forca_cortante,image=imagem_forca_cortante_A)
            self.texto_forca_cortante_A.image = imagem_forca_cortante_A
            self.texto_forca_cortante_A.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        if self.B >= 5 * self.d:
            coluna_B = 1 if self.A >= 5 * self.d else 0
            latex_forca_cortante_B: list = [
                r"V_{SdB} = \gamma_f \cdot V_{Bd}",
                rf"V_{{SdB}} = {self.gama_f} \cdot {self.V_Bd}",
                rf"V_{{SdB}} = {V_SdB} \ \mathrm{{{self.unidades["carga"]}}}"
            ]
            imagem_forca_cortante_B = Imagem_Latex.criar_imagem(latex_forca_cortante_B)
            self.texto_forca_cortante_B = ttk.Label(self.quadro_forca_cortante,image=imagem_forca_cortante_B)
            self.texto_forca_cortante_B.image = imagem_forca_cortante_B
            self.texto_forca_cortante_B.grid(column=coluna_B,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_forca_cortante_1 = ttk.Separator(self.tela_forca_cortante,orient="horizontal")
        self.separador_forca_cortante_1.pack(fill="x")

        # region tensão resistente
        self.quadro_tensao_resistente = ttk.Frame(self.tela_forca_cortante,padding=5)
        self.quadro_tensao_resistente.pack(expand=True,fill="both",anchor="n")
        self.texto_titulo_tensao_resistente = ttk.Label(self.quadro_tensao_resistente)
        self.texto_titulo_tensao_resistente.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        latex_tau_rd: list = [
            r"\tau_{Rd} = 0.25 \cdot f_{ctd}",
            rf"\tau_{{Rd}} = 0.25 \cdot {self.f_ctd}",
            rf"\tau_{{Rd}} = {tau_Rd} \ \mathrm{{{self.unidades["tensão"]}}}"
        ]
        imagem_tau_rd = Imagem_Latex.criar_imagem(latex_tau_rd)
        self.texto_tau_rd = ttk.Label(self.quadro_tensao_resistente,image=imagem_tau_rd)
        self.texto_tau_rd.image = imagem_tau_rd
        self.texto_tau_rd.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_forca_cortante_2 = ttk.Separator(self.tela_forca_cortante,orient="horizontal")
        self.separador_forca_cortante_2.pack(fill="x")

        # region coeficiente k
        self.quadro_coeficiente_k = ttk.Frame(self.tela_forca_cortante,padding=5)
        self.quadro_coeficiente_k.pack(expand=True,fill="both",anchor="n")
        self.texto_titulo_coeficiente_k = ttk.Label(self.quadro_coeficiente_k)
        self.texto_titulo_coeficiente_k.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        latex_coeficiente_k: list = [
            r"k = \left| 1.6 - d \right|",
            rf"k = \left| 1.6 - {altura} \right|",
            rf"k = {k}"
        ]
        imagem_coeficiente_k = Imagem_Latex.criar_imagem(latex_coeficiente_k)
        self.texto_coeficiente_k = ttk.Label(self.quadro_coeficiente_k,image=imagem_coeficiente_k)
        self.texto_coeficiente_k.image = imagem_coeficiente_k
        self.texto_coeficiente_k.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_forca_cortante_3 = ttk.Separator(self.tela_forca_cortante,orient="horizontal")
        self.separador_forca_cortante_3.pack(fill="x")

        # region taxa de armadura
        self.quadro_taxa_armadura = ttk.Frame(self.tela_forca_cortante,padding=5)
        self.quadro_taxa_armadura.pack(expand=True,fill="both",anchor="n")
        self.quadro_taxa_armadura.columnconfigure(0, weight=1)
        self.quadro_taxa_armadura.columnconfigure(1, weight=1)

        self.texto_titulo_taxa_armadura = ttk.Label(self.quadro_taxa_armadura)
        self.texto_titulo_taxa_armadura.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        if self.A >= 5 * self.d:
            latex_taxa_armadura_A: list = [
                r"\rho_{1A} = \dfrac{n_A \cdot \pi \cdot \left(\dfrac{\phi}{2}\right)^2}{100 \cdot d} \leq 0.02",
                rf"\rho_{{1A}} = \dfrac{{{self.barras_A} \cdot \pi \cdot \left(\dfrac{{{self.bitola_sapata / 10}}}{{2}}\right)^2}}{{100 \cdot {self.d}}} \leq 0.02",
                rf"\rho_{{1A}} = {rho_1A}"
            ]
            imagem_taxa_armadura_A = Imagem_Latex.criar_imagem(latex_taxa_armadura_A)
            self.texto_taxa_armadura_A = ttk.Label(self.quadro_taxa_armadura,image=imagem_taxa_armadura_A)
            self.texto_taxa_armadura_A.image = imagem_taxa_armadura_A
            self.texto_taxa_armadura_A.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)

        if self.B >= 5 * self.d:
            coluna_B = 1 if self.A >= 5 * self.d else 0
            latex_taxa_armadura_B: list = [
                r"\rho_{1B} = \dfrac{n_B \cdot \pi \cdot \left(\dfrac{\phi}{2}\right)^2}{100 \cdot d} \leq 0.02",
                rf"\rho_{{1B}} = \dfrac{{{self.barras_B} \cdot \pi \cdot \left(\dfrac{{{self.bitola_sapata / 10}}}{{2}}\right)^2}}{{100 \cdot {self.d}}} \leq 0.02",
                rf"\rho_{{1B}} = {rho_1B}"
            ]
            imagem_taxa_armadura_B = Imagem_Latex.criar_imagem(latex_taxa_armadura_B)
            self.texto_taxa_armadura_B = ttk.Label(self.quadro_taxa_armadura,image=imagem_taxa_armadura_B)
            self.texto_taxa_armadura_B.image = imagem_taxa_armadura_B
            self.texto_taxa_armadura_B.grid(column=coluna_B,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_forca_cortante_4 = ttk.Separator(self.tela_forca_cortante,orient="horizontal")
        self.separador_forca_cortante_4.pack(fill="x")

        # region tensão inicial no concreto
        self.quadro_tensao_inicial = ttk.Frame(self.tela_forca_cortante,padding=5)
        self.quadro_tensao_inicial.pack(expand=True,fill="both",anchor="n")
        self.texto_titulo_tensao_inicial = ttk.Label(self.quadro_tensao_inicial)
        self.texto_titulo_tensao_inicial.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        latex_tensao_inicial: list = [
            r"N_{Sd} = 0 \Rightarrow \sigma_{cp} = 0"
        ]
        imagem_tensao_inicial = Imagem_Latex.criar_imagem(latex_tensao_inicial)
        self.texto_tensao_inicial = ttk.Label(self.quadro_tensao_inicial,image=imagem_tensao_inicial)
        self.texto_tensao_inicial.image = imagem_tensao_inicial
        self.texto_tensao_inicial.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_forca_cortante_5 = ttk.Separator(self.tela_forca_cortante,orient="horizontal")
        self.separador_forca_cortante_5.pack(fill="x")

        # region resistência ao cisalhamento
        self.quadro_resistencia_cisalhamento = ttk.Frame(self.tela_forca_cortante,padding=5)
        self.quadro_resistencia_cisalhamento.pack(expand=True,fill="both",anchor="n")
        self.quadro_resistencia_cisalhamento.columnconfigure(0, weight=1)
        self.quadro_resistencia_cisalhamento.columnconfigure(1, weight=1)
        self.texto_titulo_resistencia_cisalhamento = ttk.Label(self.quadro_resistencia_cisalhamento)
        self.texto_titulo_resistencia_cisalhamento.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        if self.A >= 5 * self.d:
            latex_resistencia_A: list = [
                r"V_{Rd1A} = [\tau_{Rd} \cdot k \cdot (1.2 + 40 \cdot \rho_{1A}) + 0.15 \cdot \sigma_{cp}] \cdot b_w \cdot d",
                rf"V_{{Rd1A}} = [{tau_Rd} \cdot {k} \cdot (1.2 + 40 \cdot {rho_1A}) + 0.15 \cdot 0] \cdot 100 \cdot {self.d}",
                rf"V_{{Rd1A}} = {V_rd1A} \ \mathrm{{{self.unidades["carga"]}}}"
            ]
            imagem_resistencia_A = Imagem_Latex.criar_imagem(latex_resistencia_A)
            self.texto_resistencia_A = ttk.Label(self.quadro_resistencia_cisalhamento,image=imagem_resistencia_A)
            self.texto_resistencia_A.image = imagem_resistencia_A
            self.texto_resistencia_A.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
        if self.B >= 5 * self.d:
            coluna_B = 1 if self.A >= 5 * self.d else 0
            latex_resistencia_B: list = [
                r"V_{Rd1B} = [\tau_{Rd} \cdot k \cdot (1.2 + 40 \cdot \rho_{1B}) + 0.15 \cdot \sigma_{cp}] \cdot b_w \cdot d",
                rf"V_{{Rd1B}} = [{tau_Rd} \cdot {k} \cdot (1.2 + 40 \cdot {rho_1B}) + 0.15 \cdot 0] \cdot 100 \cdot {self.d}",
                rf"V_{{Rd1B}} = {V_rd1B} \ \mathrm{{{self.unidades["carga"]}}}"
            ]
            imagem_resistencia_B = Imagem_Latex.criar_imagem(latex_resistencia_B)
            self.texto_resistencia_B = ttk.Label(self.quadro_resistencia_cisalhamento,image=imagem_resistencia_B)
            self.texto_resistencia_B.image = imagem_resistencia_B
            self.texto_resistencia_B.grid(column=coluna_B,row=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_forca_cortante_6 = ttk.Separator(self.tela_forca_cortante,orient="horizontal")
        self.separador_forca_cortante_6.pack(fill="x")

        # region verificação
        self.quadro_verificacao_cisalhamento = ttk.Frame(self.tela_forca_cortante,padding=5)
        self.quadro_verificacao_cisalhamento.pack(expand=True,fill="both",anchor="n")
        self.quadro_verificacao_cisalhamento.columnconfigure(0, weight=1)
        self.quadro_verificacao_cisalhamento.columnconfigure(1, weight=1)
        self.texto_titulo_verificacao_cisalhamento = ttk.Label(self.quadro_verificacao_cisalhamento)
        self.texto_titulo_verificacao_cisalhamento.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)
        if self.A >= 5 * self.d:
            latex_verificacao_A: list = [
                r"V_{Ad} \leq V_{Rd1A}",
                rf"{self.V_Ad} \ \mathrm{{{self.unidades["carga"]}}} \leq {V_rd1A} \ \mathrm{{{self.unidades["carga"]}}}"
            ]
            imagem_verificacao_A = Imagem_Latex.criar_imagem(latex_verificacao_A)
            self.texto_verificacao_A = ttk.Label(self.quadro_verificacao_cisalhamento,image=imagem_verificacao_A)
            self.texto_verificacao_A.image = imagem_verificacao_A
            self.texto_verificacao_A.grid(column=0,row=1,sticky="w",padx=padx,pady=pady)
            self.texto_resultado_verificacao_A = ttk.Label(self.quadro_verificacao_cisalhamento)
            self.texto_resultado_verificacao_A.grid(column=0,row=2,sticky="w",padx=padx,pady=pady)

        if self.B >= 5 * self.d:
            coluna_B = 1 if self.A >= 5 * self.d else 0
            latex_verificacao_B: list = [
                r"V_{Bd} \leq V_{Rd1B}",
                rf"{self.V_Bd} \ \mathrm{{{self.unidades["carga"]}}} \leq {V_rd1B} \ \mathrm{{{self.unidades["carga"]}}}"
            ]
            imagem_verificacao_B = Imagem_Latex.criar_imagem(latex_verificacao_B)
            self.texto_verificacao_B = ttk.Label(self.quadro_verificacao_cisalhamento,image=imagem_verificacao_B)
            self.texto_verificacao_B.image = imagem_verificacao_B
            self.texto_verificacao_B.grid(column=coluna_B,row=1,sticky="w",padx=padx,pady=pady)
            self.texto_resultado_verificacao_B = ttk.Label(self.quadro_verificacao_cisalhamento)
            self.texto_resultado_verificacao_B.grid(column=coluna_B,row=2,sticky="w",padx=padx,pady=pady)
        # endregion

    def ancoragem(self, bitola):
        # tipo de aco
        if self.aco == 25:
            n_1 = 1
        elif self.aco == 60:
            n_1 = 1.4
        else:                   # self.aco == 50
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
        if self.tela_fendilhamento:
            self.tela_fendilhamento.destroy()
        self.tela_fendilhamento = ttk.Labelframe(self.tela_lateral_scroll.inner,padding=5)
        self.tela_fendilhamento.pack(expand=True,fill="both",anchor="n")
        # configurações
        padx, pady = 5, 3

        # tensão máxima
        if self.M_a == 0 and self.M_b == 0:
            tensao_max = self.p_d
        else:
            tensao_max = self.sigma1
        # region força de fendilhamento
        N_sd = aprox_valor(self.gama_f * self.S_sap * tensao_max)

        self.quadro_fendilhamento_forca = ttk.Frame(self.tela_fendilhamento,padding=5)
        self.quadro_fendilhamento_forca.pack(expand=True,fill="both",anchor="n")
        self.quadro_fendilhamento_forca.columnconfigure(0, weight=1)
        self.texto_titulo_fendilhamento_forca = ttk.Label(self.quadro_fendilhamento_forca)
        self.texto_titulo_fendilhamento_forca.grid(row=0,column=0,sticky="w",padx=padx,pady=pady)
        latex_fendilhamento_forca: list = [
            r"N_{sd} = \gamma_f \cdot S_{sap} \cdot \sigma_{max}",
            rf"N_{{sd}} = {self.gama_f} \cdot {self.S_sap} \cdot {tensao_max}",
            rf"N_{{sd}} = {N_sd} \ \mathrm{{{self.unidades['carga']}}}"
        ]
        imagem_fendilhamento_forca = Imagem_Latex.criar_imagem(latex_fendilhamento_forca)
        self.texto_fendilhamento_forca = ttk.Label(self.quadro_fendilhamento_forca,image=imagem_fendilhamento_forca)
        self.texto_fendilhamento_forca.image = imagem_fendilhamento_forca
        self.texto_fendilhamento_forca.grid(row=1,column=0,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_fendilhamento_1 = ttk.Separator(self.tela_fendilhamento,orient="horizontal")
        self.separador_fendilhamento_1.pack(fill="x")

        # region força resistente
        F_rd_teorico = self.a_p * self.b_p * self.f_cd * (self.S_sap / (self.a_p * self.b_p)) ** 0.5
        F_rd_limite = 3.3 * self.f_cd * self.a_p * self.b_p
        F_rd = F_rd_teorico if F_rd_teorico <= F_rd_limite else F_rd_limite
        F_rd = aprox_valor(F_rd)

        self.quadro_fendilhamento_resistencia = ttk.Frame(self.tela_fendilhamento,padding=5)
        self.quadro_fendilhamento_resistencia.pack(expand=True,fill="both",anchor="n")
        self.quadro_fendilhamento_resistencia.columnconfigure(0, weight=1)
        self.texto_titulo_fendilhamento_resistencia = ttk.Label(self.quadro_fendilhamento_resistencia)
        self.texto_titulo_fendilhamento_resistencia.grid(row=0,column=0,sticky="w",padx=padx,pady=pady)
        latex_fendilhamento_resistencia: list = [
            r"F_{rd} = a_p \cdot b_p \cdot f_{cd} \cdot \sqrt{\dfrac{S_{sap}}{a_p \cdot b_p}} \leq 3.3 \cdot f_{cd} \cdot a_p \cdot b_p",
            rf"F_{{rd}} = {self.a_p} \cdot {self.b_p} \cdot {self.f_cd} \cdot \sqrt{{\dfrac{{{self.S_sap}}}{{{self.a_p} \cdot {self.b_p}}}}} \leq 3.3 \cdot {self.f_cd} \cdot {self.a_p} \cdot {self.b_p}",
            rf"F_{{rd}} = {aprox_valor(F_rd_teorico)} \leq {aprox_valor(F_rd_limite)}",
            rf"F_{{rd}} = {F_rd} \ \mathrm{{{self.unidades['carga']}}}"
        ]
        imagem_fendilhamento_resistencia = Imagem_Latex.criar_imagem(latex_fendilhamento_resistencia)
        self.texto_fendilhamento_resistencia = ttk.Label(self.quadro_fendilhamento_resistencia,image=imagem_fendilhamento_resistencia)
        self.texto_fendilhamento_resistencia.image = imagem_fendilhamento_resistencia
        self.texto_fendilhamento_resistencia.grid(row=1,column=0,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_fendilhamento_2 = ttk.Separator(self.tela_fendilhamento,orient="horizontal")
        self.separador_fendilhamento_2.pack(fill="x")

        # region verificação
        self.quadro_fendilhamento_verificacao = ttk.Frame(self.tela_fendilhamento,padding=5)
        self.quadro_fendilhamento_verificacao.pack(expand=True,fill="both",anchor="n")
        self.quadro_fendilhamento_verificacao.columnconfigure(0, weight=1)
        self.texto_titulo_fendilhamento_verificacao = ttk.Label(self.quadro_fendilhamento_verificacao)
        self.texto_titulo_fendilhamento_verificacao.grid(row=0,column=0,sticky="w",padx=padx,pady=pady)
        latex_fendilhamento_verificacao: list = [
            r"N_{sd} \leq F_{rd}",
            rf"{N_sd} \leq {F_rd}"
        ]
        imagem_fendilhamento_verificacao = Imagem_Latex.criar_imagem(latex_fendilhamento_verificacao)
        self.texto_fendilhamento_verificacao = ttk.Label(self.quadro_fendilhamento_verificacao,image=imagem_fendilhamento_verificacao)
        self.texto_fendilhamento_verificacao.image = imagem_fendilhamento_verificacao
        self.texto_fendilhamento_verificacao.grid(row=1,column=0,sticky="w",padx=padx,pady=pady)
        verificacao_fendilhamento = N_sd <= F_rd
        self.texto_resultado_fendilhamento = ttk.Label(self.quadro_fendilhamento_verificacao)
        self.texto_resultado_fendilhamento.grid(row=2,column=0,sticky="w",padx=padx,pady=pady)
        # endregion

    def tombamento(self):
        # tela tombamento
        if self.tela_tombamento:
            self.tela_tombamento.destroy()
        self.tela_tombamento = ttk.Labelframe(self.tela_lateral_scroll.inner,padding=5)
        self.tela_tombamento.pack(expand=True,fill="both",anchor="n")
        # configurações
        padx, pady = 5, 3

        # region momento de tombamento
        self.M_tomb1 = self.M_a
        self.M_tomb2 = self.M_b
        self.quadro_tombamento_momento = ttk.Frame(self.tela_tombamento,padding=5)
        self.quadro_tombamento_momento.pack(expand=True,fill="both",anchor="n")
        self.quadro_tombamento_momento.columnconfigure(0, weight=1)
        self.quadro_tombamento_momento.columnconfigure(1, weight=1)

        self.texto_titulo_tombamento_momento = ttk.Label(self.quadro_tombamento_momento)
        self.texto_titulo_tombamento_momento.grid(row=0,column=0,columnspan=2,sticky="w",padx=padx,pady=pady)
        latex_tombamento_A: list = [
            rf"M_{{tombA}} = {self.M_tomb1} \ \mathrm{{{self.unidades['momento']}}}"
        ]
        latex_tombamento_B: list = [
            rf"M_{{tombB}} = {self.M_tomb2} \ \mathrm{{{self.unidades['momento']}}}"
        ]
        imagem_tombamento_A = Imagem_Latex.criar_imagem(latex_tombamento_A)
        self.texto_tombamento_A = ttk.Label(self.quadro_tombamento_momento,image=imagem_tombamento_A)
        self.texto_tombamento_A.image = imagem_tombamento_A
        self.texto_tombamento_A.grid(row=1,column=0,sticky="w",padx=padx,pady=pady)
        imagem_tombamento_B = Imagem_Latex.criar_imagem(latex_tombamento_B)
        self.texto_tombamento_B = ttk.Label(self.quadro_tombamento_momento,image=imagem_tombamento_B)
        self.texto_tombamento_B.image = imagem_tombamento_B
        self.texto_tombamento_B.grid(row=1,column=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_tombamento_1 = ttk.Separator(self.tela_tombamento,orient="horizontal")
        self.separador_tombamento_1.pack(fill="x")

        # region momento estabilizador
        self.M_estab1 = aprox_valor((self.N_k * self.k_maj) * self.A / 2)
        self.M_estab2 = aprox_valor((self.N_k * self.k_maj) * self.B / 2)
        self.quadro_tombamento_estabilizador = ttk.Frame(self.tela_tombamento,padding=5)
        self.quadro_tombamento_estabilizador.pack(expand=True,fill="both",anchor="n")
        self.quadro_tombamento_estabilizador.columnconfigure(0, weight=1)
        self.quadro_tombamento_estabilizador.columnconfigure(1, weight=1)

        self.texto_titulo_tombamento_estabilizador = ttk.Label(self.quadro_tombamento_estabilizador)
        self.texto_titulo_tombamento_estabilizador.grid(row=0,column=0,columnspan=2,sticky="w",padx=padx,pady=pady)
        latex_estabilizador_A: list = [
            r"M_{estabA} = (N_k \cdot k_{maj}) \cdot \dfrac{A}{2}",
            rf"M_{{estabA}} = ({self.N_k} \cdot {self.k_maj}) \cdot \dfrac{{{self.A}}}{{2}}",
            rf"M_{{estabA}} = {self.M_estab1} \ \mathrm{{{self.unidades['momento']}}}"
        ]
        latex_estabilizador_B: list = [
            r"M_{estabB} = (N_k \cdot k_{maj}) \cdot \dfrac{B}{2}",
            rf"M_{{estabB}} = ({self.N_k} \cdot {self.k_maj}) \cdot \dfrac{{{self.B}}}{{2}}",
            rf"M_{{estabB}} = {self.M_estab2} \ \mathrm{{{self.unidades['momento']}}}"
        ]
        imagem_estabilizador_A = Imagem_Latex.criar_imagem(latex_estabilizador_A)
        self.texto_estabilizador_A = ttk.Label(self.quadro_tombamento_estabilizador,image=imagem_estabilizador_A)
        self.texto_estabilizador_A.image = imagem_estabilizador_A
        self.texto_estabilizador_A.grid(row=1,column=0,sticky="w",padx=padx,pady=pady)
        imagem_estabilizador_B = Imagem_Latex.criar_imagem(latex_estabilizador_B)
        self.texto_estabilizador_B = ttk.Label(self.quadro_tombamento_estabilizador,image=imagem_estabilizador_B)
        self.texto_estabilizador_B.image = imagem_estabilizador_B
        self.texto_estabilizador_B.grid(row=1,column=1,sticky="w",padx=padx,pady=pady)
        # endregion

        self.separador_tombamento_2 = ttk.Separator(self.tela_tombamento,orient="horizontal")
        self.separador_tombamento_2.pack(fill="x")

        # region verificação
        self.quadro_tombamento_verificacao = ttk.Frame(self.tela_tombamento,padding=5)
        self.quadro_tombamento_verificacao.pack(expand=True,fill="both",anchor="n")
        self.quadro_tombamento_verificacao.columnconfigure(0, weight=1)
        self.quadro_tombamento_verificacao.columnconfigure(1, weight=1)

        self.texto_titulo_tombamento_verificacao = ttk.Label(self.quadro_tombamento_verificacao)
        self.texto_titulo_tombamento_verificacao.grid(row=0,column=0,columnspan=2,sticky="w",padx=padx,pady=pady)
        latex_verificacao_A: list = [
            r"1.5 \cdot M_{tombA} \leq M_{estabA}",
            rf"1.5 \cdot {self.M_tomb1} \leq {self.M_estab1}"
        ]
        latex_verificacao_B: list = [
            r"1.5 \cdot M_{tombB} \leq M_{estabB}",
            rf"1.5 \cdot {self.M_tomb2} \leq {self.M_estab2}"
        ]
        imagem_verificacao_A = Imagem_Latex.criar_imagem(latex_verificacao_A)
        self.texto_verificacao_A = ttk.Label(self.quadro_tombamento_verificacao,image=imagem_verificacao_A)
        self.texto_verificacao_A.image = imagem_verificacao_A
        self.texto_verificacao_A.grid(row=1,column=0,sticky="w",padx=padx,pady=pady)
        imagem_verificacao_B = Imagem_Latex.criar_imagem(latex_verificacao_B)
        self.texto_verificacao_B = ttk.Label(self.quadro_tombamento_verificacao,image=imagem_verificacao_B)
        self.texto_verificacao_B.image = imagem_verificacao_B
        self.texto_verificacao_B.grid(row=1,column=1,sticky="w",padx=padx,pady=pady)

        verificacao_A = self.M_tomb1 * 1.5 <= self.M_estab1
        verificacao_B = self.M_tomb2 * 1.5 <= self.M_estab2

        self.texto_tombamento_resultado_verificacao_A = ttk.Label(self.quadro_tombamento_verificacao)
        self.texto_tombamento_resultado_verificacao_A.grid(row=2,column=0,sticky="w",padx=padx,pady=pady)
        self.texto_tombamento_resultado_verificacao_B = ttk.Label(self.quadro_tombamento_verificacao)
        self.texto_tombamento_resultado_verificacao_B.grid(row=2,column=1,sticky="w",padx=padx,pady=pady)
        if not verificacao_A or not verificacao_B:
            self.texto_recomendacao_tombamento = ttk.Label(self.quadro_tombamento_verificacao)
            self.texto_recomendacao_tombamento.grid(row=3,column=0,columnspan=2,sticky="w",padx=padx,pady=pady)
        # endregion

    def escorregamento(self):
        # tela escorregamento
        if self.tela_escorregamento:
            self.tela_escorregamento.destroy()
        self.tela_escorregamento = ttk.Labelframe(self.tela_lateral_scroll.inner,text="Verificação do escorregamento",padding=5)
        self.tela_escorregamento.pack(expand=True,fill="both",anchor="n")
        # configurações
        padx, pady = 5, 3

        self.quadro_escorregamento = ttk.Frame(self.tela_escorregamento,padding=5)
        self.quadro_escorregamento.pack(expand=True,fill="both",anchor="n")
        self.quadro_escorregamento.columnconfigure(0, weight=1)
        self.texto_escorregamento = ttk.Label(self.quadro_escorregamento)
        self.texto_escorregamento.grid(row=0,column=0,sticky="w",padx=padx,pady=pady)


figura_imagem = None
# classe que cria imagens de equações
class Imagem_Latex:
    @staticmethod
    def tem_fracao(texto: str) -> int:
        quantidade = texto.count(r"\frac{") + texto.count(r"\dfrac{")
        return 4  if quantidade >= 1 else 3

    def criar_imagem(latex: list, tamanho=10):
        global figura_imagem
        """ Cria imagens a partir de equações em Latex."""
        if not latex:
            return None

        espacamento = [Imagem_Latex.tem_fracao(i) for i in latex]
        qt = sum(espacamento)
        div = 1 / qt if qt > 0 else 1.0

        largura = max(1.0, len(latex) * 0.12)
        altura = qt * 0.16

        if figura_imagem is None:
            figura_imagem = plt.figure()

        fig = figura_imagem
        fig.clear()  # Limpa o conteúdo anterior
        fig.set_size_inches(largura, altura)  # Redimensiona a existente

        ax = fig.add_subplot(111)
        ax.axis('off')

        y = 1.0
        for cont, linha in enumerate(latex):
            ax.text(
                0.0,
                y,
                f"${linha}$",
                fontsize=tamanho,
                ha='left',
                va='top'
            )
            y -= espacamento[cont] * div

        buffer = BytesIO()
        fig.savefig(
            buffer,
            format="png",
            transparent=True,
            bbox_inches='tight',
            pad_inches=0.0,
            dpi=100
        )
        ax.clear()
        buffer.seek(0)
        imagem = Image.open(buffer)
        imagem.load()
        buffer.close()

        return ImageTk.PhotoImage(imagem)

