#sapatas
import tkinter as tk
from tkinter import ttk
from math import pi, atan, degrees, radians, sin, cos, tan, isclose
import copy

#Arquivos do programa
import Estilo
import Informacoes

#variaveis
container = None
unidades = None
decimal = 4
dados = None
dados_convertidos = None
contador = 0
# coeficientes
gama_c = None
gama_f = None
gama_s = None
k_maj = None
bitola_sapata = None
aumentar_altura = None
aumentar_base = None


#fontes
fonte_padrao = None
fonte_padrao_negrito = None
fonte_titulo = None

def abrir_novo():
    global contador
    contador = 0

def arredondar(valor):
    global decimal
    if isinstance(valor, float):
        valor_arredondado = round(valor, decimal)
        tolerancia = float("1e-"+str(decimal))
        if isclose(valor, valor_arredondado, abs_tol=tolerancia):
            return valor_arredondado
    return valor

def atualizar_unidades(unidades_novas):
    global unidades, decimal
    if unidades is None:
        from SapCalc import unidades_atuais
        unidades = unidades_atuais
    else:
        unidades = unidades_novas
        decimal = int(unidades["casas decimais"])

def definir_dados(root, dados_recebidos):
    global dados, dados_convertidos, contador
    global gama_c, gama_f, gama_s, k_maj, R, bitola_sapata, aumentar_altura, aumentar_base

    dados = dados_recebidos
    #converter números em float
    convertidos = {}
    for chave, valor in dados.items():
        try:
            convertidos[chave] = float(valor)
        except ValueError:
            pass
    dados.update(convertidos)

    # Listas de unidades
    atualizar_unidades(unidades)
    unidade_comprimento = ('m', 'cm', 'mm')
    unidade_forca = ('N', 'kN')
    unidade_momento = ('N.m', 'kN.m', 'kN.cm')
    unidade_tensao = ('MPa', 'kN/cm²', 'kgf/cm²')
    unidade_bitola = ('cm', 'mm')
    #ajustar unidades
    convertidos = dados.copy()
    for posicao in range(len(convertidos)):
        chave = list(convertidos.keys())
        valor = list(convertidos.values())
        if valor[posicao] in unidade_comprimento and valor[posicao] != unidades["comprimento"] and chave[posicao] != "pilar_bitola_unidade":
            if valor[posicao] == "m" and unidades["comprimento"] == "cm":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 100
            if valor[posicao] == "m" and unidades["comprimento"] == "mm":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 1000

            if valor[posicao] == "cm" and unidades["comprimento"] == "m":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] / 100
            if valor[posicao] == "cm" and unidades["comprimento"] == "mm":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 10

            if valor[posicao] == "mm" and unidades["comprimento"] == "m":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] / 1000
            if valor[posicao] == "mm" and unidades["comprimento"] == "cm":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] / 10
            unidade_nova = unidades["comprimento"]
            unidade_posicao = chave[posicao]

        if valor[posicao] in unidade_forca and valor[posicao] != unidades["força"]:
            if valor[posicao] == "N" and unidades["força"] == "kN":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] / 1000
            if valor[posicao] == "kN" and unidades["força"] == "N":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 1000
            unidade_nova = unidades["força"]
            unidade_posicao = chave[posicao]

        if valor[posicao] in unidade_momento and valor[posicao] != unidades["momento"]:
            if valor[posicao] == "N.m" and unidades["momento"] == "N.cm":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 100
            if valor[posicao] == "N.m" and unidades["momento"] == "N.mm":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 1000
            if valor[posicao] == "N.m" and unidades["momento"] == "kN.m":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] / 1000
            if valor[posicao] == "N.m" and unidades["momento"] == "kN.cm":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] / 10
            if valor[posicao] == "N.m" and unidades["momento"] == "kN.mm":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1]

            if valor[posicao] == "kN.m" and unidades["momento"] == "N.m":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 1000
            if valor[posicao] == "kN.m" and unidades["momento"] == "N.cm":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 100000
            if valor[posicao] == "kN.m" and unidades["momento"] == "N.mm":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 1000000
            if valor[posicao] == "kN.m" and unidades["momento"] == "kN.cm":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 100
            if valor[posicao] == "kN.m" and unidades["momento"] == "kN.mm":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 1000

            if valor[posicao] == "kN.cm" and unidades["momento"] == "N.m":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 10
            if valor[posicao] == "kN.cm" and unidades["momento"] == "N.cm":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 1000
            if valor[posicao] == "kN.cm" and unidades["momento"] == "N.mm":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 10000
            if valor[posicao] == "kN.cm" and unidades["momento"] == "kN.m":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] / 100
            if valor[posicao] == "kN.cm" and unidades["momento"] == "kN.mm":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 10
            unidade_nova = unidades["momento"]
            unidade_posicao = chave[posicao]

        if valor[posicao] in unidade_tensao and valor[posicao] != unidades["tensão"]:
            if valor[posicao] == "MPa" and unidades["tensão"] == "N/m²":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 1000000
            if valor[posicao] == "MPa" and unidades["tensão"] == "N/cm²":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 100
            if valor[posicao] == "MPa" and unidades["tensão"] == "N/mm²":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1]
            if valor[posicao] == "MPa" and unidades["tensão"] == "kN/m²":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 1000
            if valor[posicao] == "MPa" and unidades["tensão"] == "kN/cm²":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 0.1
            if valor[posicao] == "MPa" and unidades["tensão"] == "kN/mm²":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 0.001

            if valor[posicao] == "kN/cm²" and unidades["tensão"] == "N/m²":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 10000000
            if valor[posicao] == "kN/cm²" and unidades["tensão"] == "N/cm²":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 1000
            if valor[posicao] == "kN/cm²" and unidades["tensão"] == "N/mm²":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 10
            if valor[posicao] == "kN/cm²" and unidades["tensão"] == "kN/m²":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 10000
            if valor[posicao] == "kN/cm²" and unidades["tensão"] == "kN/mm²":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 0.01

            if valor[posicao] == "kgf/cm²" and unidades["tensão"] == "N/m²":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 98066.5
            if valor[posicao] == "kgf/cm²" and unidades["tensão"] == "N/cm²":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 9.80665
            if valor[posicao] == "kgf/cm²" and unidades["tensão"] == "N/mm²":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 0.0980665
            if valor[posicao] == "kgf/cm²" and unidades["tensão"] == "kN/m²":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 98.0665
            if valor[posicao] == "kgf/cm²" and unidades["tensão"] == "kN/cm²":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 0.00980665
            if valor[posicao] == "kgf/cm²" and unidades["tensão"] == "kN/mm²":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 0.0000980665
            unidade_nova = unidades["tensão"]
            unidade_posicao = chave[posicao]

        if valor[posicao] in unidade_bitola and valor[posicao] != unidades["bitola"] and chave[posicao] == "pilar_bitola_unidade":
            if valor[posicao] == "cm" and unidades["bitola"] == "mm":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] * 10
            if valor[posicao] == "mm" and unidades["bitola"] == "cm":
                chave_nova = chave[posicao - 1]
                valor_novo = valor[posicao - 1] / 10
            unidade_nova = unidades["bitola"]
            unidade_posicao = chave[posicao]

        try:
            valor_novo = arredondar(valor_novo)
            convertidos[chave_nova] = valor_novo
            convertidos[unidade_posicao] = unidade_nova
        except:
            pass
    dados_convertidos = convertidos

    # coeficientes
    if contador == 0:
        gama_c = tk.DoubleVar(value=1.4)
        gama_f = tk.DoubleVar(value=1.4)
        gama_s = tk.DoubleVar(value=1.15)
        k_maj = tk.DoubleVar(value=1.1)
        bitola_sapata = tk.DoubleVar(value=10)
        aumentar_altura = tk.DoubleVar(value=0)
        aumentar_base = tk.DoubleVar(value=0)

    programa = Sapata_isolada(root)
    programa.definir_fontes()
    programa.interface(contador)
    contador += 1



class Sapata_isolada:
    def __init__(self, root):
        global container, dados
        global gama_c, gama_f, gama_s, k_maj, bitola_sapata, aumentar_altura, aumentar_base

        self.root = root

        #coeficientes
        self.gama_c = gama_c.get()
        self.gama_f = gama_f.get()
        self.gama_s = gama_s.get()
        self.k_maj = k_maj.get()
        self.bitola_sapata = bitola_sapata.get()
        self.aumentar_altura = aumentar_altura.get()
        self.aumentar_base = aumentar_base.get()

        #informações dadas
        self.dados = dados_convertidos
        #pilar
        self.a_p = self.dados['pilar_x'] if self.dados['pilar_y'] < self.dados['pilar_x'] else self.dados['pilar_y'] #em cm
        self.b_p = self.dados['pilar_y'] if self.dados['pilar_y'] < self.dados['pilar_x'] else self.dados['pilar_x'] #em cm
        self.bitola_pilar = self.dados['pilar_bitola'] #em mm
        #cargas
        self.N_k = self.dados['carga_normal'] #em kN
        self.M_a = self.dados['carga_momento_x'] if self.a_p == self.dados['pilar_x'] else self.dados['carga_momento_y'] #em kN.cm
        self.M_b = self.dados['carga_momento_y'] if self.b_p == self.dados['pilar_y'] else self.dados['carga_momento_x'] #em kN.cm
        #materiais
        self.concreto = int(self.dados['material_concreto'][1:]) #apenas número
        self.f_ctd = arredondar((0.21 / self.gama_c) * (self.concreto ** (2 / 3))/10)
        self.f_cd = arredondar(self.concreto / self.gama_c)
        self.aco = int(self.dados['material_aco'][3:]) #apenas número
        self.f_yd = arredondar(self.aco / self.gama_s)
        self.P_adm = self.dados['material_solo'] #em kN/cm²
        #outros
        self.cobrimento = self.dados['outros_cobrimento'] #em cm
        if self.dados['outros_balanco'] == 'Iguais':
            self.balancos_iguais = True #True p/ igual e False p/ não igual
        else:
            self.balancos_iguais = False
        if self.dados['tipo_rigidez'] == 'Rígida':
            self.tipo_sapata = 'rigida' #rigidez 'rigida' ou 'flexivel'
        else:
            self.tipo_sapata = 'flexivel'
        self.R = self.dados['outros_R']

        #base
        self.tela_base = None
        self.S_est = 0
        self.S_sap = 0
        self.B = 0
        self.tentativa_area = 0
        self.A = 0
        self.c_a = 0
        self.c_b = 0

        #altura
        self.tela_altura = None
        self.H = None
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


    def base(self):
        #estimativa da área
        self.S_est = arredondar(self.k_maj * self.N_k / self.P_adm)

        while True:
            #lado menor
            if self.balancos_iguais is True:
                self.B = arredondar(0.5 * (self.b_p - self.a_p) + (0.25 * (self.b_p - self.a_p) ** 2 + self.S_est) ** 0.5)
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

            #área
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

        #balanços
        self.c_a = (self.A - self.a_p) / 2
        self.c_b = (self.B - self.b_p) / 2


    def altura(self):
        # tela altura
        if self.tela_altura:
            self.tela_altura.destroy()
        self.tela_altura = ttk.Labelframe(self.tela_calculo, text="Altura da sapata", padding=5)
        self.tela_altura.pack(expand=True, fill="both")

        #limite de rigidez
        H1 = arredondar((self.A - self.a_p) / 3)
        H2 = arredondar((self.B - self.b_p) / 3)
        self.H = max(H1, H2)

        tela_limite_rigidez = ttk.Frame(self.tela_altura)
        tela_limite_rigidez.pack(expand=True, fill="both")
        texto_limite_rigidez_1 = ttk.Label(tela_limite_rigidez, text="Limite de rigidez", font=fonte_padrao_negrito)
        texto_limite_rigidez_1.grid(column=0, row=0, sticky="w")
        texto_limite_rigidez_2 = ttk.Label(tela_limite_rigidez, text="H_1 = (A - a_p) / 3")
        texto_limite_rigidez_2.grid(column=0, row=1, sticky="w")
        texto_limite_rigidez_3 = ttk.Label(tela_limite_rigidez, text=f"H_1 = ({self.A} - {self.a_p}) / 3")
        texto_limite_rigidez_3.grid(column=0, row=2, sticky="w")
        texto_limite_rigidez_4 = ttk.Label(tela_limite_rigidez, text=f"H_1 = {H1} {unidades["comprimento"]}")
        texto_limite_rigidez_4.grid(column=0, row=3, sticky="w")

        texto_limite_rigidez_5 = ttk.Label(tela_limite_rigidez, text="H_2 = (B - b_p) / 3")
        texto_limite_rigidez_5.grid(column=1, row=1, sticky="w")
        texto_limite_rigidez_6 = ttk.Label(tela_limite_rigidez, text=f"H_2 = ({self.B} - {self.b_p}) / 3")
        texto_limite_rigidez_6.grid(column=1, row=2, sticky="w")
        texto_limite_rigidez_7 = ttk.Label(tela_limite_rigidez, text=f"H_2 = {H2} {unidades["comprimento"]}")
        texto_limite_rigidez_7.grid(column=1, row=3, sticky="w")
        texto_limite_rigidez_8 = ttk.Label(tela_limite_rigidez, text=f"H = {self.H} {unidades["comprimento"]}")
        texto_limite_rigidez_8.grid(column=0, row=4, sticky="w")

        separador_1 = ttk.Separator(self.tela_altura, orient="horizontal")
        separador_1.pack(fill="x")

        #ancoragem
        self.l_b =arredondar(0.7 * self.ancoragem(self.bitola_pilar)/10)

        tela_tipo_sapata = ttk.Frame(self.tela_altura)
        tela_tipo_sapata.pack(expand=True, fill="both")

        separador_2 = ttk.Separator(self.tela_altura, orient="horizontal")
        separador_2.pack(fill="x")

        tela_ancoragem = ttk.Frame(self.tela_altura)
        tela_ancoragem.pack(expand=True, fill="both")
        texto_comprimento_ancoragem_1 = ttk.Label(tela_ancoragem, text="Comprimento de ancoragem", font=fonte_padrao_negrito)
        texto_comprimento_ancoragem_1.grid(column=0, row=0, sticky="w")
        texto_comprimento_ancoragem_2 = ttk.Label(tela_ancoragem, text=f"l_b,nec = {self.l_b} {unidades["comprimento"]}")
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
        if self.tipo_sapata == "flexivel":
            while True:
                sair_break = False
                self.h = arredondar((self.l_b // 5 + self.tentativa_altura) * 5)
                self.d = arredondar(self.h - (self.cobrimento + self.bitola_pilar/2/10))
                if self.d >= self.l_b and self.h < self.H:
                    self.h += self.aumentar_altura
                    self.d += self.aumentar_altura
                    sair_break = True
                if self.h > self.H:
                    self.tipo_sapata = "rigida"
                    mudanca_tipo = 1
                    self.tentativa_altura = 0
                    texto_para_tipo_sapata_1 = ttk.Label(tela_tipo_sapata, text="Tipo de sapata", font=fonte_padrao_negrito)
                    texto_para_tipo_sapata_1.grid(column=0, row=0, sticky="w")
                    texto_para_tipo_sapata_2 = ttk.Label(tela_tipo_sapata, text="Não é possível ser flexível. Seguintes cálculos adotam a sapata como Rígida.")
                    texto_para_tipo_sapata_2.grid(column=0, row=1, columnspan=2, sticky="w")
                    sair_break = True
                else:
                    self.tentativa_altura += 1
                if sair_break:
                    break

        if self.tipo_sapata == "flexivel":
            texto_para_tipo_sapata_1 = ttk.Label(tela_tipo_sapata, text="Tipo de sapata", font=fonte_padrao_negrito)
            texto_para_tipo_sapata_1.grid(column=0, row=0, sticky="w")
            texto_para_tipo_sapata_2 = ttk.Label(tela_tipo_sapata, text="Flexível")
            texto_para_tipo_sapata_2.grid(column=0, row=1, sticky="w")

            texto_altura_1 = ttk.Label(tela_altura_def, text="Altura da sapata", font=fonte_padrao_negrito)
            texto_altura_1.grid(column=0, row=0, sticky="w")
            texto_altura_2 = ttk.Label(tela_altura_def, text=f"h < H")
            texto_altura_2.grid(column=0, row=1, sticky="w")
            texto_altura_3 = ttk.Label(tela_altura_def, text=f"h = {self.h} {unidades["comprimento"]} < H = {self.H} {unidades["comprimento"]}")
            texto_altura_3.grid(column=0, row=2, sticky="w")

            texto_altura_util_1 = ttk.Label(tela_altura_util, text="Altura útil da sapata", font=fonte_padrao_negrito)
            texto_altura_util_1.grid(column=0, row=0, sticky="w")
            texto_altura_util_2 = ttk.Label(tela_altura_util, text="d = h - (c + ⌀_pil / 2) ≥ l_b")
            texto_altura_util_2.grid(column=0, row=1, sticky="w")
            texto_altura_util_3 = ttk.Label(tela_altura_util, text=f"d = {self.h} - ({self.cobrimento} + {self.bitola_pilar/ 10} / 2) ≥ {self.l_b} {unidades["bitola"]}")
            texto_altura_util_3.grid(column=0, row=2, sticky="w")
            texto_altura_util_4 = ttk.Label(tela_altura_util, text=f"d = {self.h - (self.cobrimento + self.bitola_pilar/ 10 / 2)} {unidades["comprimento"]} ≥ {self.l_b} {unidades["bitola"]}")
            texto_altura_util_4.grid(column=0, row=3, sticky="w")
            if self.aumentar_altura != 0 and self.aumentar_altura is not None:
                texto_altura_util_5 = ttk.Label(tela_altura_util, text=f"d = {self.d} {unidades["comprimento"]} ≥ {self.l_b} {unidades["bitola"]}")
                texto_altura_util_5.grid(column=0, row=4, sticky="w")

        if self.tipo_sapata == "rigida":
            while True:
                self.h = arredondar((self.H // 5 + self.tentativa_altura) * 5)
                self.d = arredondar(self.h - (self.cobrimento + self.bitola_pilar/2/10))
                if self.d >= self.l_b and self.h >= self.H:
                    self.h += self.aumentar_altura
                    self.d += self.aumentar_altura
                    break
                else:
                    self.tentativa_altura += 1
            try:
                if mudanca_tipo == 0:
                    texto_para_tipo_sapata_1 = ttk.Label(tela_tipo_sapata, text="Tipo de sapata", font=fonte_padrao_negrito)
                    texto_para_tipo_sapata_1.grid(column=0, row=0, sticky="w")
                    texto_para_tipo_sapata_2 = ttk.Label(tela_tipo_sapata, text="Rígida")
                    texto_para_tipo_sapata_2.grid(column=0, row=1, sticky="w")
            except:
                pass

            texto_altura_1 = ttk.Label(tela_altura_def, text="Altura da sapata", font=fonte_padrao_negrito)
            texto_altura_1.grid(column=0, row=0, sticky="w")
            texto_altura_2 = ttk.Label(tela_altura_def, text=f"h ≥ H")
            texto_altura_2.grid(column=0, row=1, sticky="w")
            texto_altura_3 = ttk.Label(tela_altura_def, text=f"h = {self.h} {unidades["comprimento"]} ≥ H = {self.H} {unidades["comprimento"]}")
            texto_altura_3.grid(column=0, row=2, sticky="w")

            texto_altura_util_1 = ttk.Label(tela_altura_util, text="Altura útil da sapata", font=fonte_padrao_negrito)
            texto_altura_util_1.grid(column=0, row=0, sticky="w")
            texto_altura_util_2 = ttk.Label(tela_altura_util, text="d = h - (cobrimento + ⌀_pil / 2) ≥ l_b")
            texto_altura_util_2.grid(column=0, row=1, sticky="w")
            texto_altura_util_3 = ttk.Label(tela_altura_util, text=f"d = {self.h} - ({self.cobrimento} + {self.bitola_pilar/10} / 2) ≥ {self.l_b} {unidades["bitola"]}")
            texto_altura_util_3.grid(column=0, row=2, sticky="w")
            texto_altura_util_4 = ttk.Label(tela_altura_util, text=f"d = {self.h - (self.cobrimento + self.bitola_pilar/10 / 2)} {unidades["comprimento"]} ≥ {self.l_b} {unidades["bitola"]}")
            texto_altura_util_4.grid(column=0, row=3, sticky="w")
            if self.aumentar_altura != 0 and self.aumentar_altura is not None:
                texto_altura_util_5 = ttk.Label(tela_altura_util, text=f"d = {self.d} {unidades["comprimento"]} ≥ {self.l_b} {unidades["bitola"]}")
                texto_altura_util_5.grid(column=0, row=4, sticky="w")


        # altura da face vertical
        self.h_0 = arredondar(max(self.h / 3, 15))

        separador_5 = ttk.Separator(self.tela_altura, orient="horizontal")
        separador_5.pack(fill="x")

        tela_face_vertical = ttk.Frame(self.tela_altura)
        tela_face_vertical.pack(expand=True, fill="both")

        texto_altura_face_1 = ttk.Label(tela_face_vertical, text="Altura das faces verticais nas extremidades da sapata", font=fonte_padrao_negrito)
        texto_altura_face_1.grid(column=0, row=0, sticky="w")
        if unidades["comprimento"] == "m":
            texto_altura_face_2 = ttk.Label(tela_face_vertical, text="h_0 = h / 3 ≥ 0.15 m")
            texto_altura_face_2.grid(column=0, row=1, sticky="w")
            texto_altura_face_3 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h} / 3 ≥ 0.15 m")
            texto_altura_face_3.grid(column=0, row=2, sticky="w")
            texto_altura_face_4 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h_0} m ≥ 0.15 m")
            texto_altura_face_4.grid(column=0, row=3, sticky="w")
        elif unidades["comprimento"] == "cm":
            texto_altura_face_2 = ttk.Label(tela_face_vertical, text="h_0 = h / 3 ≥ 15 cm")
            texto_altura_face_2.grid(column=0, row=1, sticky="w")
            texto_altura_face_3 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h} / 3 ≥ 15 cm")
            texto_altura_face_3.grid(column=0, row=2, sticky="w")
            texto_altura_face_4 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h_0} cm ≥ 15 cm")
            texto_altura_face_4.grid(column=0, row=3, sticky="w")
        elif unidades["comprimento"] == "mm":
            texto_altura_face_2 = ttk.Label(tela_face_vertical, text="h_0 = h / 3 ≥ 150 mm")
            texto_altura_face_2.grid(column=0, row=1, sticky="w")
            texto_altura_face_3 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h} / 3 ≥ 150 mm")
            texto_altura_face_3.grid(column=0, row=2, sticky="w")
            texto_altura_face_4 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h_0} mm ≥ 150 mm")
            texto_altura_face_4.grid(column=0, row=3, sticky="w")

        if self.h_0 % 5 > 0:
            self.h_0 = (self.h_0 // 5) * 5 + 5

        if unidades["comprimento"] == "m":
            texto_altura_face_5 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h_0} m")
            texto_altura_face_5.grid(column=0, row=4, sticky="w")
        if unidades["comprimento"] == "cm":
            texto_altura_face_5 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h_0} cm")
            texto_altura_face_5.grid(column=0, row=4, sticky="w")
        if unidades["comprimento"] == "mm":
            texto_altura_face_5 = ttk.Label(tela_face_vertical, text=f"h_0 = {self.h_0} mm")
            texto_altura_face_5.grid(column=0, row=4, sticky="w")

        # ângulo da superfície inclinada
        tg_alfa_a = (self.h - self.h_0) / self.c_a
        tg_alfa_b = (self.h - self.h_0) / self.c_b
        self.alfa_inca = arredondar(degrees(atan(tg_alfa_a)))  # maior que 30 tem que botar forma
        self.alfa_incb = arredondar(degrees(atan(tg_alfa_b)))  # maior que 30 tem que botar forma

        separador_6 = ttk.Separator(self.tela_altura, orient="horizontal")
        separador_6.pack(fill="x")

        tela_angulo_alfa = ttk.Frame(self.tela_altura)
        tela_angulo_alfa.pack(expand=True, fill="both")

        texto_angulo_alfa_1 = ttk.Label(tela_angulo_alfa, text="Ângulo da superfície inclinada da sapata", font=fonte_padrao_negrito)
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
            texto_angulo_alfa_8 = tk.Label(tela_angulo_alfa, text=f"Necessário colocar forma na direção A")
            texto_angulo_alfa_8.grid(row=4, column=0, sticky="w")
        else:
            texto_angulo_alfa_8 = tk.Label(tela_angulo_alfa, text=f"Desnecessário colocar forma na direção A")
            texto_angulo_alfa_8.grid(row=4, column=0, sticky="w")
        if self.alfa_incb > 30:
            texto_angulo_alfa_9 = tk.Label(tela_angulo_alfa, text=f"Necessário colocar forma na direção B")
            texto_angulo_alfa_9.grid(row=4, column=1, sticky="w")
        else:
            texto_angulo_alfa_9 = tk.Label(tela_angulo_alfa, text=f"Desnecessário colocar forma na direção B")
            texto_angulo_alfa_9.grid(row=4, column=1, sticky="w")

    def momentos_internos(self):
        # tela momentos internos
        if self.tela_momento_interno:
            self.tela_momento_interno.destroy()
        self.tela_momento_interno = ttk.Labelframe(self.tela_calculo, text="Momentos fletores internos solicitantes", padding=5)
        self.tela_momento_interno.pack(expand=True, fill="both")

        # pelo CEB-70
        tela_cab = ttk.Frame(self.tela_momento_interno)
        tela_cab.pack(expand=True, fill="both")
        texto_ceb_1 = ttk.Label(tela_cab, text="Limites para aplicação do processo CEB-70", font=fonte_padrao_negrito)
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

            if self.tipo_sapata == "rigida":
                #pressão no solo
                self.p_d = arredondar(self.gama_f * self.N_k / self.S_sap)

                tela_pressao = ttk.Frame(self.tela_momento_interno)
                tela_pressao.pack(expand=True, fill="both")
                texto_pressao_solo_1 = ttk.Label(tela_pressao, text="Pressão no solo", font=fonte_padrao_negrito)
                texto_pressao_solo_1.grid(row=0, column=0, sticky="w")
                texto_pressao_solo_2 = ttk.Label(tela_pressao, text=f"p_d = γf * N_k / S_sap")
                texto_pressao_solo_2.grid(row=1, column=0, sticky="w")
                texto_pressao_solo_3 = ttk.Label(tela_pressao, text=f"p_d = {self.gama_f} * {self.N_k} / {self.S_sap}")
                texto_pressao_solo_3.grid(row=2, column=0, sticky="w")
                texto_pressao_solo_4 = ttk.Label(tela_pressao, text=f"p_d = {self.p_d} {unidades["tensão"]}")
                texto_pressao_solo_4.grid(row=3, column=0, sticky="w")

                separador_2 = ttk.Separator(self.tela_momento_interno, orient="horizontal")
                separador_2.pack(fill="x")

                #distâncias das seções de referência S1
                self.x_A = arredondar(self.c_a + 0.15 * self.a_p)
                self.x_B = arredondar(self.c_b + 0.15 * self.b_p)

                tela_distancia = ttk.Frame(self.tela_momento_interno)
                tela_distancia.pack(expand=True, fill="both")
                texto_distancia_1 = ttk.Label(tela_distancia, text="Distâncias das seções de referência S1 às extremidades da sapata", font=fonte_padrao_negrito)
                texto_distancia_1.grid(row=0, column=0, columnspan=3, sticky="w")
                texto_distancia_2 = ttk.Label(tela_distancia, text=f"x_A = c_a + 0.15 * a_p")
                texto_distancia_2.grid(row=1, column=0, sticky="w")
                texto_distancia_3 = ttk.Label(tela_distancia, text=f"x_A = {self.c_a} + 0.15 * {self.a_p}")
                texto_distancia_3.grid(row=2, column=0, sticky="w")
                texto_distancia_4 = ttk.Label(tela_distancia, text=f"x_A = {self.x_A} {unidades["comprimento"]}")
                texto_distancia_4.grid(row=3, column=0, sticky="w")
                texto_distancia_5 = ttk.Label(tela_distancia, text=f"x_B = c_b + 0.15 * b_p")
                texto_distancia_5.grid(row=1, column=1, sticky="w")
                texto_distancia_6 = ttk.Label(tela_distancia, text=f"x_B = {self.c_b} + 0.15 * {self.b_p}")
                texto_distancia_6.grid(row=2, column=1, sticky="w")
                texto_distancia_7 = ttk.Label(tela_distancia, text=f"x_B = {self.x_B} {unidades["comprimento"]}")
                texto_distancia_7.grid(row=3, column=1, sticky="w")

                separador_3 = ttk.Separator(self.tela_momento_interno, orient="horizontal")
                separador_3.pack(fill="x")


                #momento fletores nas seções de referência S1
                self.M_1Ad = arredondar(self.p_d * (self.x_A ** 2) * self.B / 2)
                self.M_1Bd = arredondar(self.p_d * (self.x_B ** 2) * self.A / 2)

                tela_momento_fletor = ttk.Frame(self.tela_momento_interno)
                tela_momento_fletor.pack(expand=True, fill="both")
                texto_momento_fletor_1 = tk.Label(tela_momento_fletor, text="Cálculo dos momentos fletores nas seções de referência S1A e S1B", font=fonte_padrao_negrito)
                texto_momento_fletor_1.grid(row=0, column=0, columnspan=3, sticky="w")
                texto_momento_fletor_2 = tk.Label(tela_momento_fletor, text=f"M_1Ad = p_dA * (x_A)^ 2 * B / 2")
                texto_momento_fletor_2.grid(row=1, column=0, sticky="w")
                texto_momento_fletor_3 = tk.Label(tela_momento_fletor, text=f"M_1Ad = {self.p_dA} * ({self.x_A})^ 2 * {self.B} / 2")
                texto_momento_fletor_3.grid(row=2, column=0, sticky="w")
                texto_momento_fletor_4 = tk.Label(tela_momento_fletor, text=f"M_1Ad = {self.M_1Ad} {unidades["momento"]}")
                texto_momento_fletor_4.grid(row=3, column=0, sticky="w")
                texto_momento_fletor_5 = tk.Label(tela_momento_fletor, text=f"M_1Bd = p_dB * (x_B)^ 2 * B / 2")
                texto_momento_fletor_5.grid(row=1, column=1, sticky="w")
                texto_momento_fletor_6 = tk.Label(tela_momento_fletor, text=f"M_1Bd = {self.p_dB} * ({self.x_B})^ 2 * {self.A} / 2")
                texto_momento_fletor_6.grid(row=2, column=1, sticky="w")
                texto_momento_fletor_7 = tk.Label(tela_momento_fletor, text=f"M_1Bd = {self.M_1Bd} {unidades["momento"]}")
                texto_momento_fletor_7.grid(row=3, column=1, sticky="w")

            elif self.tipo_sapata == "flexivel":

                self.p_d = arredondar(self.gama_f * self.N_k / self.S_sap)
                self.N_d = arredondar(self.gama_f * self.N_k)
                lado = self.A
                lado_pilar = self.a_p
                outro_lado = self.B
                outro_pilar = self.b_p
                #área por trapézios
                self.M_1Ad = self.N_d / 4 * (((lado - lado_pilar)/6) * ((2 * outro_lado + outro_pilar)/(outro_lado + outro_pilar)) + lado_pilar/6)
                self.M_1Bd = self.N_d / 4 * (((outro_lado - outro_pilar)/6) * ((2 * lado + lado_pilar)/(lado + lado_pilar)) + outro_pilar/6)

                self.M_1Bd = arredondar(self.M_1Bd)
                self.M_1Ad = arredondar(self.M_1Ad)
                self.V_Ad = arredondar(self.N_d / 4 * (1 - self.b_p / self.B) * (1 - self.a_p / self.A))
                self.V_Bd = arredondar(self.N_d / 4 * (1 - self.b_p / self.B) * (1 - self.a_p / self.A))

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


                texto_forca_1 = ttk.Label(tela_forca, text="Força normal de cálculo", font=fonte_padrao_negrito)
                texto_forca_1.grid(row=0, column=0, sticky="w")
                texto_forca_2 = ttk.Label(tela_forca, text="N_d = γf * N_k")
                texto_forca_2.grid(row=1, column=0, sticky="w")
                texto_forca_3 = ttk.Label(tela_forca, text=f"N_d = {self.gama_f} * {self.N_k}")
                texto_forca_3.grid(row=2, column=0, sticky="w")
                texto_forca_4 = ttk.Label(tela_forca, text=f"N_d = {self.N_d} {unidades["força"]}")
                texto_forca_4.grid(row=3, column=0, sticky="w")


                texto_momento_1 = ttk.Label(tela_momento, text="Cálculo dos momentos fletores máximos", font=fonte_padrao_negrito)
                texto_momento_1.grid(row=0, column=0, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = N_d / 4 * (((A - a_p) / 6) * ((2 * B + b_p) / (B + b_p)) + a_p / 6)")
                texto_momento_1.grid(row=1, column=0, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = {self.N_d} / 4 * ((({lado} - {lado_pilar}) / 6) * ((2 * {outro_lado} + {outro_pilar}) / ({outro_lado} + {outro_pilar})) + {lado_pilar} / 6)")
                texto_momento_1.grid(row=2, column=0, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = {self.M_1Ad} {unidades["momento"]}")
                texto_momento_1.grid(row=3, column=0, sticky="w")

                texto_momento_1 = ttk.Label(tela_momento, text="M_1Bd = N_d / 4 * (((B - b_p) / 6) * ((2 * A + a_p) / (A + a_p)) + b_p / 6)")
                texto_momento_1.grid(row=1, column=1, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Bd = {self.N_d} / 4 * ((({outro_lado} - {outro_pilar}) / 6) * ((2 * {lado} + {lado_pilar}) / ({lado} + {lado_pilar})) + {outro_pilar} / 6)")
                texto_momento_1.grid(row=2, column=1, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Bd = {self.M_1Bd} {unidades["momento"]}")
                texto_momento_1.grid(row=3, column=1, sticky="w")


                texto_cortante_1 = ttk.Label(tela_cortante, text="Cálculo dos momentos fletores máximos", font=fonte_padrao_negrito)
                texto_cortante_1.grid(row=0, column=0, sticky="w")
                texto_cortante_2 = ttk.Label(tela_cortante, text=f"V_Ad = V_Bd = N_d / 4 * (1 - b_p / B) * (1 - a_p / A)")
                texto_cortante_2.grid(row=1, column=0, sticky="w")
                texto_cortante_2 = ttk.Label(tela_cortante, text=f"V_Ad = V_Bd = {self.N_d} / 4 * (1 - {self.b_p} / {self.B}) * (1 - {self.a_p} / {self.A})")
                texto_cortante_2.grid(row=2, column=0, sticky="w")
                texto_cortante_2 = ttk.Label(tela_cortante, text=f"V_Ad = V_Bd = {self.V_Ad} {unidades["força"]}")
                texto_cortante_2.grid(row=3, column=0, sticky="w")


        elif 0.5 > self.c_a / self.h:
            texto_ceb_5 = ttk.Label(tela_cab, text=f"Não OK!")
            texto_ceb_5.grid(row=4, column=0, sticky="w")

            self.tentativa_area += 1
            self.base()
            self.altura()
            self.momentos_internos()

        elif self.c_a / self.h > 2:
            texto_ceb_5 = tk.Label(tela_cab, text=f"Não OK!")
            texto_ceb_5.grid(row=4, column=0, sticky="w")

            self.tentativa_altura += 1
            self.base()
            self.altura()
            self.momentos_internos()

    def momentos_internos_1_excentricidade(self):
        # tela momentos internos 1 excentricidade
        if self.tela_momento_uma_excentricidade:
            self.tela_momento_uma_excentricidade.destroy()
        self.tela_momento_uma_excentricidade = ttk.Labelframe(self.tela_calculo, text="Momentos fletores internos solicitantes", padding=5)
        self.tela_momento_uma_excentricidade.pack(expand=True, fill="both")

        # pelo CEB-70
        tela_ceb = ttk.Frame(self.tela_momento_uma_excentricidade)
        tela_ceb.pack(expand=True, fill="both")
        texto_ceb_1 = ttk.Label(tela_ceb, text="Limites para aplicação do processo CEB-70", font=fonte_padrao_negrito)
        texto_ceb_1.grid(row=0, column=0, sticky="w")
        texto_ceb_2 = ttk.Label(tela_ceb, text="h / 2 ≤ c_a ≤ 2 * h")
        texto_ceb_2.grid(row=1, column=0, sticky="w")
        texto_ceb_3 = ttk.Label(tela_ceb, text=f"{self.h} / 2 ≤ {self.c_a} ≤ 2 * {self.h}")
        texto_ceb_3.grid(row=2, column=0, sticky="w")
        texto_ceb_4 = ttk.Label(tela_ceb, text=f"{self.h / 2} {unidades["comprimento"]} ≤ {self.c_a} {unidades["comprimento"]} ≤ {2 * self.h} {unidades["comprimento"]}")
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
                lim_nucleo_inercia = arredondar(self.A / 6)
                lado = self.A
                outro_lado = self.B
                lado_balanco = self.c_a
                outro_lado_balanco = self.c_b
                lado_pilar = self.a_p
                outro_pilar = self.b_p

                texto_lim_exc_1 = ttk.Label(tela_lim_exc, text="Limite para núcleo de inércia", font=fonte_padrao_negrito)
                texto_lim_exc_1.grid(row=0, column=0, sticky="w")
                texto_lim_exc_2 = ttk.Label(tela_lim_exc, text=f"A / 6 = {self.A} / 6")
                texto_lim_exc_2.grid(row=1, column=0, sticky="w")
                texto_lim_exc_3 = ttk.Label(tela_lim_exc, text=f"{lim_nucleo_inercia} {unidades["comprimento"]}")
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

                texto_lim_exc_1 = ttk.Label(tela_lim_exc, text="Limite para núcleo de inércia", font=fonte_padrao_negrito)
                texto_lim_exc_1.grid(row=0, column=0, rowspan=2, sticky="w")
                texto_lim_exc_2 = ttk.Label(tela_lim_exc, text=f"B / 6 = {self.B} / 6")
                texto_lim_exc_2.grid(row=1, column=0, sticky="w")
                texto_lim_exc_4 = ttk.Label(tela_lim_exc, text=f"{lim_nucleo_inercia} {unidades["comprimento"]}")
                texto_lim_exc_4.grid(row=2, column=0, sticky="w")

            separador_2 = ttk.Separator(self.tela_momento_uma_excentricidade, orient="horizontal")
            separador_2.pack(expand=True, fill="x")

            self.e_d = arredondar(self.gama_f * self.M_d / (self.gama_f * self.N_k))

            tela_excentricidade = ttk.Frame(self.tela_momento_uma_excentricidade)
            tela_excentricidade.pack(expand=True, fill="both")
            texto_excentricidade_1 = ttk.Label(tela_excentricidade, text="Excentricidade", font=fonte_padrao_negrito)
            texto_excentricidade_1.grid(row=0, column=0, sticky="w")
            texto_excentricidade_2 = ttk.Label(tela_excentricidade, text="e_d = γf * M_d / (γf * N_k)")
            texto_excentricidade_2.grid(row=1, column=0, sticky="w")
            texto_excentricidade_3 = ttk.Label(tela_excentricidade, text=f"e_d = {self.gama_f} * {self.M_d} / ({self.gama_f} * {self.N_k})")
            texto_excentricidade_3.grid(row=2, column=0, sticky="w")
            texto_excentricidade_4 = ttk.Label(tela_excentricidade, text=f"e_d = {self.e_d} {unidades["comprimento"]}")
            texto_excentricidade_4.grid(row=3, column=0, sticky="w")

            separador_3 = ttk.Separator(self.tela_momento_uma_excentricidade, orient="horizontal")
            separador_3.pack(expand=True, fill="x")

            tela_ver_exc = ttk.Frame(self.tela_momento_uma_excentricidade)
            tela_ver_exc.pack(expand=True, fill="both")

            separador_4 = ttk.Separator(self.tela_momento_uma_excentricidade, orient="horizontal")
            separador_4.pack(expand=True, fill="x")

            tela_tensoes = ttk.Frame(self.tela_momento_uma_excentricidade)
            tela_tensoes.pack(expand=True, fill="both")

            texto_ver_exc_1 = ttk.Label(tela_ver_exc, text=f"Verificação", font=fonte_padrao_negrito)
            texto_ver_exc_1.grid(row=0, column=0, sticky="w")

            if self.e_d < lim_nucleo_inercia:
                if self.M_a != 0:
                    texto_ver_exc_2 = ttk.Label(tela_ver_exc, text="e_d < A / 6")
                    texto_ver_exc_2.grid(row=1, column=0, sticky="w")
                elif self.M_b != 0:
                    texto_ver_exc_2 = ttk.Label(tela_ver_exc, text="e_d < B / 6")
                    texto_ver_exc_2.grid(row=1, column=0, sticky="w")
                texto_ver_exc_3 = ttk.Label(tela_ver_exc, text=f"{self.e_d} {unidades["comprimento"]} < {lim_nucleo_inercia} {unidades["comprimento"]}")
                texto_ver_exc_3.grid(row=2, column=0, sticky="w")


                sigma_max = arredondar(self.gama_f * self.N_k / self.S_sap * (1 + 6 * self.e_d / lado))
                sigma_min = arredondar(self.gama_f * self.N_k / self.S_sap * (1 - 6 * self.e_d / lado))

                texto_tensoes_1 = ttk.Label(tela_tensoes, text="Tensões aplicadas no solo", font=fonte_padrao_negrito)
                texto_tensoes_1.grid(row=0, column=0, sticky="w")
                if self.M_a != 0:
                    texto_tensoes_2 = ttk.Label(tela_tensoes, text="σ = γf * N_k / S_sap * (1 ± 6 * e_d / A)")
                    texto_tensoes_2.grid(row=1, column=0, sticky="w")
                elif self.M_b != 0:
                    texto_tensoes_2 = ttk.Label(tela_tensoes, text="σ = γf * N_k / S_sap * (1 ± 6 * e_d / B)")
                    texto_tensoes_2.grid(row=1, column=0, sticky="w")

                texto_tensoes_3 = ttk.Label(tela_tensoes,text=f"σ_max = {self.gama_f} * {self.N_k} / {self.S_sap} * (1 + 6 * {self.e_d} / {lado})")
                texto_tensoes_3.grid(row=2, column=0, sticky="w")
                texto_tensoes_4 = ttk.Label(tela_tensoes,text=f"σ_max = {sigma_max} {unidades["tensão"]}")
                texto_tensoes_4.grid(row=3, column=0, sticky="w")
                texto_tensoes_5 = ttk.Label(tela_tensoes,text=f"σ_min = {self.gama_f} * {self.N_k} / {self.S_sap} * (1 - 6 * {self.e_d} / {lado})")
                texto_tensoes_5.grid(row=2, column=1, sticky="w")
                texto_tensoes_6 = ttk.Label(tela_tensoes,text=f"σ_min = {sigma_min} {unidades["tensão"]}")
                texto_tensoes_6.grid(row=3, column=1, sticky="w")

            elif self.e_d == lim_nucleo_inercia:
                if self.M_a != 0:
                    texto_ver_exc_2 = ttk.Label(tela_ver_exc, text="e_d = A / 6")
                    texto_ver_exc_2.grid(row=1, column=0, sticky="w")
                elif self.M_b != 0:
                    texto_ver_exc_2 = ttk.Label(tela_ver_exc, text="e_d = B / 6")
                    texto_ver_exc_2.grid(row=1, column=0, sticky="w")
                texto_ver_exc_3 = ttk.Label(tela_ver_exc, text=f"{self.e_d} {unidades["comprimento"]} = {lim_nucleo_inercia} {unidades["comprimento"]}")
                texto_ver_exc_3.grid(row=2, column=0, sticky="w")

                sigma_max = arredondar(2 * self.gama_f * self.N_k / self.S_sap)
                sigma_min = 0

                texto_tensoes_1 = ttk.Label(tela_tensoes, text="Tensões aplicadas no solo", font=fonte_padrao_negrito)
                texto_tensoes_1.grid(row=0, column=0, sticky="w")
                texto_tensoes_2 = ttk.Label(tela_tensoes, text="σ_max = 2 * γf * N_k / S_sap")
                texto_tensoes_2.grid(row=1, column=0, sticky="w")
                texto_tensoes_3 = ttk.Label(tela_tensoes,text=f"σ_max = 2 * {self.gama_f} * {self.N_k} / {self.S_sap}")
                texto_tensoes_3.grid(row=2, column=0, sticky="w")
                texto_tensoes_4 = ttk.Label(tela_tensoes,text=f"σ_max = {sigma_max} {unidades["tensão"]}")
                texto_tensoes_4.grid(row=3, column=0, sticky="w")
                texto_tensoes_6 = ttk.Label(tela_tensoes,text=f"σ_min = {sigma_min} {unidades["tensão"]}")
                texto_tensoes_6.grid(row=3, column=1, sticky="w")

            elif self.e_d > lim_nucleo_inercia:
                if self.M_a != 0:
                    texto_ver_exc_2 = ttk.Label(tela_ver_exc, text="e_d > A / 6")
                    texto_ver_exc_2.grid(row=1, column=0, sticky="w")
                elif self.M_b != 0:
                    texto_ver_exc_2 = ttk.Label(tela_ver_exc, text="e_d > B / 6")
                    texto_ver_exc_2.grid(row=1, column=0, sticky="w")
                texto_ver_exc_3 = ttk.Label(tela_ver_exc, text=f"{self.e_d} {unidades["comprimento"]} > {lim_nucleo_inercia} {unidades["comprimento"]}")
                texto_ver_exc_3.grid(row=2, column=0, sticky="w")

                sigma_max = arredondar(2 * self.gama_f * self.N_k / (3 * outro_lado * (lado / 2 - self.e_d)))
                sigma_min = 0

                texto_tensoes_1 = ttk.Label(tela_tensoes, text="Tensões aplicadas no solo", font=fonte_padrao_negrito)
                texto_tensoes_1.grid(row=0, column=0, sticky="w")
                if self.M_a != 0:
                    texto_tensoes_2 = ttk.Label(tela_tensoes, text="σ_max = 2 * γf * N_k / (3 * B * (A / 2 - e_d))")
                    texto_tensoes_2.grid(row=1, column=0, sticky="w")
                elif self.M_b != 0:
                    texto_tensoes_2 = ttk.Label(tela_tensoes, text="σ_max = 2 * γf * N_k / (3 * A * (B / 2 - e_d))")
                    texto_tensoes_2.grid(row=1, column=0, sticky="w")

                texto_tensoes_3 = ttk.Label(tela_tensoes,text=f"σ_max = 2 * {self.gama_f} * {self.N_k} / (3 * {outro_lado} * ({lado} / 2 - {self.e_d})")
                texto_tensoes_3.grid(row=2, column=0, sticky="w")
                texto_tensoes_4 = ttk.Label(tela_tensoes,text=f"σ_max = {sigma_max} {unidades["tensão"]}")
                texto_tensoes_4.grid(row=3, column=0, sticky="w")
                texto_tensoes_6 = ttk.Label(tela_tensoes,text=f"σ_min = {sigma_min} {unidades["tensão"]}")
                texto_tensoes_6.grid(row=3, column=1, sticky="w")


            separador_5 = ttk.Separator(self.tela_momento_uma_excentricidade, orient="horizontal")
            separador_5.pack(expand=True, fill="x")


            if self.tipo_sapata == "rigida":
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
                x_lado = arredondar(lado_balanco + 0.15 * lado_pilar)
                x_outro = arredondar(outro_lado_balanco + 0.15 * outro_pilar)
                if self.e_d <= lim_nucleo_inercia:
                    dist = lado
                else:
                    dist = 3 * (lado / 2 - self.e_d)
                p_1lado = arredondar(sigma_max - (sigma_max - sigma_min) * x_lado / dist)
                p_1 = arredondar(p_1lado * x_lado)
                p_2 = arredondar((sigma_max - p_1lado) * x_lado / 2)
                p_med = arredondar((sigma_max + sigma_min) / 2)
                self.p_d = max(p_1lado, p_med)
                if self.M_d == self.M_a:
                    self.M_1Ad = arredondar((p_1 * x_lado / 2 + p_2 * x_lado * 2 / 3) * outro_lado)
                    self.M_1Bd = arredondar(p_med * (x_outro ** 2) / 2 * lado)
                else:
                    self.M_1Bd = arredondar((p_1 * x_lado / 2 + p_2 * x_lado * 2 / 3) * outro_lado)
                    self.M_1Ad = arredondar(p_med * (x_outro ** 2) / 2 * lado)

                #pressão no solo
                texto_pressao_solo_1 = ttk.Label(tela_pressao, text="Pressão no solo", font=fonte_padrao_negrito)
                texto_pressao_solo_1.grid(row=0, column=0, sticky="w")
                if self.M_a != 0:
                    texto_distancia_1 = ttk.Label(tela_distancia, text="Distâncias das seções de referência S1 às extremidades da sapata", font=fonte_padrao_negrito)
                    texto_distancia_1.grid(row=0, column=0, columnspan=3, sticky="w")
                    texto_distancia_2 = ttk.Label(tela_distancia, text=f"x_A = c_a + 0.15 * a_p")
                    texto_distancia_2.grid(row=1, column=0, sticky="w")
                    texto_distancia_3 = ttk.Label(tela_distancia, text=f"x_A = {self.c_a} + 0.15 * {self.a_p}")
                    texto_distancia_3.grid(row=2, column=0, sticky="w")
                    texto_distancia_4 = ttk.Label(tela_distancia, text=f"x_A = {x_lado} {unidades["comprimento"]}")
                    texto_distancia_4.grid(row=3, column=0, sticky="w")
                    texto_distancia_5 = ttk.Label(tela_distancia, text=f"x_B = c_b + 0.15 * b_p")
                    texto_distancia_5.grid(row=1, column=1, sticky="w")
                    texto_distancia_6 = ttk.Label(tela_distancia, text=f"x_B = {self.c_b} + 0.15 * {self.b_p}")
                    texto_distancia_6.grid(row=2, column=1, sticky="w")
                    texto_distancia_7 = ttk.Label(tela_distancia, text=f"x_B = {x_outro} {unidades["comprimento"]}")
                    texto_distancia_7.grid(row=3, column=1, sticky="w")
                    if self.e_d <= lim_nucleo_inercia:
                        texto_pressao_solo_2 = ttk.Label(tela_pressao, text="p_1A = σ_max - (σ_max - σ_min) * x_A / A")
                        texto_pressao_solo_2.grid(row=1, column=0, sticky="w")
                        texto_pressao_solo_3 = ttk.Label(tela_pressao, text=f"p_1A = {sigma_max} - ({sigma_max} - {sigma_min}) * {x_lado} / {lado}")
                        texto_pressao_solo_3.grid(row=2, column=0, sticky="w")
                        texto_pressao_solo_4 = ttk.Label(tela_pressao, text=f"p_1A = {p_1lado} {unidades["tensão"]}")
                        texto_pressao_solo_4.grid(row=3, column=0, sticky="w")
                    else:
                        texto_pressao_solo_2 = ttk.Label(tela_pressao, text="p_1A = σ_max - (σ_max - σ_min) * x_A / (3 * (A / 2 - e_d))")
                        texto_pressao_solo_2.grid(row=1, column=0, sticky="w")
                        texto_pressao_solo_3 = ttk.Label(tela_pressao, text=f"p_1A = {sigma_max} - ({sigma_max} - {sigma_min}) * {x_lado} / (3 * ({lado} / 2 - {self.e_d}))")
                        texto_pressao_solo_3.grid(row=2, column=0, sticky="w")
                        texto_pressao_solo_4 = ttk.Label(tela_pressao, text=f"p_1A = {p_1lado} {unidades["tensão"]}")
                        texto_pressao_solo_4.grid(row=3, column=0, sticky="w")

                    texto_pressao_solo_5 = ttk.Label(tela_pressao, text="p_1 = p_1A * x_A")
                    texto_pressao_solo_5.grid(row=4, column=0, sticky="w")
                    texto_pressao_solo_6 = ttk.Label(tela_pressao, text=f"p_1 = {p_1lado} * {x_lado}")
                    texto_pressao_solo_6.grid(row=5, column=0, sticky="w")
                    texto_pressao_solo_7 = ttk.Label(tela_pressao, text=f"p_1 = {p_1} {unidades["força"]}/{unidades["comprimento"]}")
                    texto_pressao_solo_7.grid(row=6, column=0, sticky="w")

                    texto_pressao_solo_8 = ttk.Label(tela_pressao, text="p_2 = (σ_max - p_1A) * x_A / 2")
                    texto_pressao_solo_8.grid(row=4, column=1, sticky="w")
                    texto_pressao_solo_9 = ttk.Label(tela_pressao, text=f"p_2 = ({sigma_max} - {p_1lado}) * {x_lado} / 2")
                    texto_pressao_solo_9.grid(row=5, column=1, sticky="w")
                    texto_pressao_solo_10 = ttk.Label(tela_pressao, text=f"p_2 = {p_2} {unidades["força"]}/{unidades["comprimento"]}")
                    texto_pressao_solo_10.grid(row=6, column=1, sticky="w")
                    ###########################
                    texto_pressao_solo_11 = ttk.Label(tela_momento, text="Cálculo dos momentos fletores nas seções de referência S1A e S1B", font=fonte_padrao_negrito)
                    texto_pressao_solo_11.grid(row=0, column=0, sticky="w")
                    texto_pressao_solo_11 = ttk.Label(tela_momento, text="M_1Ad = (p_1 * x_A / 2 + p_2 * x_A * 2 / 3) * B")
                    texto_pressao_solo_11.grid(row=1, column=0, sticky="w")
                    texto_pressao_solo_12 = ttk.Label(tela_momento, text=f"M_1Ad = ({p_1} * {x_lado} / 2 + {p_2} * {x_lado} * 2 / 3) * {outro_lado}")
                    texto_pressao_solo_12.grid(row=2, column=0, sticky="w")
                    texto_pressao_solo_13 = ttk.Label(tela_momento, text=f"M_1Ad = {self.M_1Ad} {unidades["momento"]}")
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
                    texto_pressao_solo_19 = ttk.Label(tela_momento, text=f"M_1Bd = {self.M_1Bd} {unidades["momento"]}")
                    texto_pressao_solo_19.grid(row=3, column=1, sticky="w")

                elif self.M_b != 0:
                    texto_distancia_1 = ttk.Label(tela_distancia, text="Distâncias das seções de referência S1 às extremidades da sapata", font=fonte_padrao_negrito)
                    texto_distancia_1.grid(row=0, column=0, columnspan=3, sticky="w")
                    texto_distancia_2 = ttk.Label(tela_distancia, text=f"x_A = c_a + 0.15 * a_p")
                    texto_distancia_2.grid(row=1, column=0, sticky="w")
                    texto_distancia_3 = ttk.Label(tela_distancia, text=f"x_A = {self.c_a} + 0.15 * {self.a_p}")
                    texto_distancia_3.grid(row=2, column=0, sticky="w")
                    texto_distancia_4 = ttk.Label(tela_distancia, text=f"x_A = {x_outro} {unidades["comprimento"]}")
                    texto_distancia_4.grid(row=3, column=0, sticky="w")
                    texto_distancia_5 = ttk.Label(tela_distancia, text=f"x_B = c_b + 0.15 * b_p")
                    texto_distancia_5.grid(row=1, column=1, sticky="w")
                    texto_distancia_6 = ttk.Label(tela_distancia, text=f"x_B = {self.c_b} + 0.15 * {self.b_p}")
                    texto_distancia_6.grid(row=2, column=1, sticky="w")
                    texto_distancia_7 = ttk.Label(tela_distancia, text=f"x_B = {x_lado} {unidades["comprimento"]}")
                    texto_distancia_7.grid(row=3, column=1, sticky="w")
                    if self.e_d <= lim_nucleo_inercia:
                        texto_pressao_solo_2 = ttk.Label(tela_pressao, text="p_1B = σ_max - (σ_max - σ_min) * x_B / B")
                        texto_pressao_solo_2.grid(row=1, column=0, sticky="w")
                        texto_pressao_solo_3 = ttk.Label(tela_pressao, text=f"p_1B = {sigma_max} - ({sigma_max} - {sigma_min}) * {x_lado} / {lado}")
                        texto_pressao_solo_3.grid(row=2, column=0, sticky="w")
                        texto_pressao_solo_4 = ttk.Label(tela_pressao, text=f"p_1B = {p_1lado} {unidades["tensão"]}")
                        texto_pressao_solo_4.grid(row=3, column=0, sticky="w")
                    else:
                        texto_pressao_solo_2 = ttk.Label(tela_pressao, text="p_1B = σ_max - (σ_max - σ_min) * x_B / (3 * (B / 2 - e_d))")
                        texto_pressao_solo_2.grid(row=1, column=0, sticky="w")
                        texto_pressao_solo_3 = ttk.Label(tela_pressao, text=f"p_1B = {sigma_max} - ({sigma_max} - {sigma_min}) * {x_lado} / (3 * ({lado} / 2 - {self.e_d}))")
                        texto_pressao_solo_3.grid(row=2, column=0, sticky="w")
                        texto_pressao_solo_4 = ttk.Label(tela_pressao, text=f"p_1B = {p_1lado} {unidades["tensão"]}")
                        texto_pressao_solo_4.grid(row=3, column=0, sticky="w")

                    texto_pressao_solo_5 = ttk.Label(tela_pressao, text="p_1 = p_1B * x_B")
                    texto_pressao_solo_5.grid(row=4, column=0, sticky="w")
                    texto_pressao_solo_6 = ttk.Label(tela_pressao, text=f"p_1 = {p_1lado} * {x_lado}")
                    texto_pressao_solo_6.grid(row=5, column=0, sticky="w")
                    texto_pressao_solo_7 = ttk.Label(tela_pressao, text=f"p_1 = {p_1} {unidades["força"]}/{unidades["comprimento"]}")
                    texto_pressao_solo_7.grid(row=6, column=0, sticky="w")

                    texto_pressao_solo_8 = ttk.Label(tela_pressao, text="p_2 = (σ_max - p_1B) * x_B / 2")
                    texto_pressao_solo_8.grid(row=4, column=1, sticky="w")
                    texto_pressao_solo_9 = ttk.Label(tela_pressao, text=f"p_2 = ({sigma_max} - {p_1lado}) * {x_lado} / 2")
                    texto_pressao_solo_9.grid(row=5, column=1, sticky="w")
                    texto_pressao_solo_10 = ttk.Label(tela_pressao, text=f"p_2 = {p_2} {unidades["força"]}/{unidades["comprimento"]}")
                    texto_pressao_solo_10.grid(row=6, column=1, sticky="w")
                    #####################################
                    texto_pressao_solo_11 = ttk.Label(tela_momento, text="Cálculo dos momentos fletores nas seções de referência S1A e S1B", font=fonte_padrao_negrito)
                    texto_pressao_solo_11.grid(row=0, column=0, sticky="w")
                    texto_pressao_solo_11 = ttk.Label(tela_momento, text="M_1Bd = (p_1 * x_B / 2 + p_2 * x_B * 2 / 3) * A")
                    texto_pressao_solo_11.grid(row=1, column=0, sticky="w")
                    texto_pressao_solo_12 = ttk.Label(tela_momento, text=f"M_1Bd = ({p_1} * {x_lado} / 2 + {p_2} * {x_lado} * 2 / 3) * {outro_lado}")
                    texto_pressao_solo_12.grid(row=2, column=0, sticky="w")
                    texto_pressao_solo_13 = ttk.Label(tela_momento, text=f"M_1Bd = {self.M_1Bd} {unidades["momento"]}")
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
                    texto_pressao_solo_19 = ttk.Label(tela_momento, text=f"M_1Ad = {self.M_1Ad} {unidades["momento"]}")
                    texto_pressao_solo_19.grid(row=3, column=1, sticky="w")


            elif self.tipo_sapata == "flexivel":
                self.sigma1 = sigma_max
                self.sigma4 = sigma_min

                self.p_d = arredondar(max(0.8 * self.sigma1, (self.sigma1 + self.sigma4) / 2))
                self.N_d = arredondar(self.p_d * self.S_sap)
                #área por trapézios
                if self.M_d == self.M_a:
                    self.M_1Ad = self.N_d / 4 * (((lado - lado_pilar)/6) * ((2 * outro_lado + outro_pilar)/(outro_lado + outro_pilar)) + lado_pilar/6)
                    self.M_1Bd = self.N_d / 4 * (((outro_lado - outro_pilar)/6) * ((2 * lado + lado_pilar)/(lado + lado_pilar)) + outro_pilar/6)
                else:
                    self.M_1Bd = self.N_d / 4 * (((lado - lado_pilar)/6) * ((2 * outro_lado + outro_pilar)/(outro_lado + outro_pilar)) + lado_pilar/6)
                    self.M_1Ad = self.N_d / 4 * (((outro_lado - outro_pilar)/6) * ((2 * lado + lado_pilar)/(lado + lado_pilar)) + outro_pilar/6)
                self.M_1Bd = arredondar(self.M_1Bd)
                self.M_1Ad = arredondar(self.M_1Ad)
                self.V_Ad = arredondar(self.N_d / 4 * (1 - self.b_p / self.B) * (1 - self.a_p / self.A))
                self.V_Bd = arredondar(self.N_d / 4 * (1 - self.b_p / self.B) * (1 - self.a_p / self.A))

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


                texto_pressao_solo_1 = ttk.Label(tela_pressao, text="Pressão no solo", font=fonte_padrao_negrito)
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
                texto_pressao_solo_8 = ttk.Label(tela_pressao, text=f"p_d = {self.p_d} {unidades["tensão"]}")
                texto_pressao_solo_8.grid(row=7, column=0, columnspan=2, sticky="w")

                texto_forca_1 = ttk.Label(tela_forca, text="Força normal de cálculo", font=fonte_padrao_negrito)
                texto_forca_1.grid(row=0, column=0, sticky="w")
                texto_forca_2 = ttk.Label(tela_forca, text="N_d = p_d * S_sap")
                texto_forca_2.grid(row=1, column=0, sticky="w")
                texto_forca_3 = ttk.Label(tela_forca, text=f"N_d = {self.p_d} * {self.S_sap}")
                texto_forca_3.grid(row=2, column=0, sticky="w")
                texto_forca_4 = ttk.Label(tela_forca, text=f"N_d = {self.N_d} {unidades["força"]}")
                texto_forca_4.grid(row=3, column=0, sticky="w")

                if self.M_d == self.M_a:
                    texto_momento_1 = ttk.Label(tela_momento, text="Cálculo dos momentos fletores máximos", font=fonte_padrao_negrito)
                    texto_momento_1.grid(row=0, column=0, sticky="w")
                    texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = N_d / 4 * (((A - a_p) / 6) * ((2 * B + b_p) / (B + b_p)) + a_p / 6)")
                    texto_momento_1.grid(row=1, column=0, sticky="w")
                    texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = {self.N_d} / 4 * ((({lado} - {lado_pilar}) / 6) * ((2 * {outro_lado} + {outro_pilar}) / ({outro_lado} + {outro_pilar})) + {lado_pilar} / 6)")
                    texto_momento_1.grid(row=2, column=0, sticky="w")
                    texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = {self.M_1Ad} {unidades["momento"]}")
                    texto_momento_1.grid(row=3, column=0, sticky="w")

                    texto_momento_1 = ttk.Label(tela_momento, text="M_1Bd = N_d / 4 * (((B - b_p) / 6) * ((2 * A + a_p) / (A + a_p)) + b_p / 6)")
                    texto_momento_1.grid(row=1, column=1, sticky="w")
                    texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Bd = {self.N_d} / 4 * ((({outro_lado} - {outro_pilar}) / 6) * ((2 * {lado} + {lado_pilar}) / ({lado} + {lado_pilar})) + {outro_pilar} / 6)")
                    texto_momento_1.grid(row=2, column=1, sticky="w")
                    texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Bd = {self.M_1Bd} {unidades["momento"]}")
                    texto_momento_1.grid(row=3, column=1, sticky="w")

                else:
                    texto_momento_1 = ttk.Label(tela_momento, text="Cálculo dos momentos fletores máximos", font=fonte_padrao_negrito)
                    texto_momento_1.grid(row=0, column=0, sticky="w")
                    texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = N_d / 4 * (((A - a_p) / 6) * ((2 * B + b_p) / (B + b_p)) + a_p / 6)")
                    texto_momento_1.grid(row=1, column=0, sticky="w")
                    texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = {self.N_d} / 4 * ((({outro_lado} - {outro_pilar}) / 6) * ((2 * {lado} + {lado_pilar}) / ({lado} + {lado_pilar})) + {outro_pilar} / 6)")
                    texto_momento_1.grid(row=2, column=0, sticky="w")
                    texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = {self.M_1Ad} {unidades["momento"]}")
                    texto_momento_1.grid(row=3, column=0, sticky="w")

                    texto_momento_1 = ttk.Label(tela_momento, text="M_1Bd = N_d / 4 * (((B - b_p) / 6) * ((2 * A + a_p) / (A + a_p)) + b_p / 6)")
                    texto_momento_1.grid(row=1, column=1, sticky="w")
                    texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Bd = {self.N_d} / 4 * ((({lado} - {lado_pilar}) / 6) * ((2 * {outro_lado} + {outro_pilar}) / ({outro_lado} + {outro_pilar})) + {lado_pilar} / 6)")
                    texto_momento_1.grid(row=2, column=1, sticky="w")
                    texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Bd = {self.M_1Bd} {unidades["momento"]}")
                    texto_momento_1.grid(row=3, column=1, sticky="w")

                texto_cortante_1 = ttk.Label(tela_cortante, text="Cálculo dos momentos fletores máximos", font=fonte_padrao_negrito)
                texto_cortante_1.grid(row=0, column=0, sticky="w")
                texto_cortante_2 = ttk.Label(tela_cortante, text=f"V_Ad = V_Bd = N_d / 4 * (1 - b_p / B) * (1 - a_p / A)")
                texto_cortante_2.grid(row=1, column=0, sticky="w")
                texto_cortante_2 = ttk.Label(tela_cortante, text=f"V_Ad = V_Bd = {self.N_d} / 4 * (1 - {self.b_p} / {self.B}) * (1 - {self.a_p} / {self.A})")
                texto_cortante_2.grid(row=2, column=0, sticky="w")
                texto_cortante_2 = ttk.Label(tela_cortante, text=f"V_Ad = V_Bd = {self.V_Ad} {unidades["força"]}")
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
        self.e_a = arredondar(self.M_a / self.N_k)
        self.e_b = arredondar(self.M_b / self.N_k)
        self.n_a = arredondar(self.e_a / self.A)
        self.n_b = arredondar(self.e_b / self.B)
        """
        self.verificacao_tensao = self.e_a / self.A + self.e_b / self.B
        if self.verificacao_tensao <= 1/6:
            self.sigma1 = arredondar(self.k_maj * self.N_k / self.S_sap * (1 + 6 * self.e_a / self.A + 6 * self.e_b / self.B))
            self.sigma4 = arredondar(self.k_maj * self.N_k / self.S_sap * (1 - 6 * self.e_a / self.A - 6 * self.e_b / self.B))
        else:"""
        from Abacos import abaco1    # ABACO 1.81 (BASTOS)
        abaco_dados = abaco1[round(self.n_a,2)][round(self.n_b,2)]
        self.lambda1 = abaco_dados[0]
        self.lambda4 = abaco_dados[1]
        self.lambda5 = abaco_dados[2]
        self.angulo = abaco_dados[3]
        self.zona = abaco_dados[4]
        self.alpha_tensao = arredondar(radians(self.angulo))
        self.sigma1 = arredondar(self.k_maj * self.N_k / (self.lambda1 * self.S_sap))
        self.sigma1_lim = arredondar(4/3 * self.P_adm)
        #aumentar as dimensões da sapata
        while self.sigma1 > self.sigma1_lim:
            self.tentativa_area += 1
            self.base()

            self.e_a = arredondar(self.M_a / self.N_k)
            self.e_b = arredondar(self.M_b / self.N_k)
            self.n_a = arredondar(self.e_a / self.A)
            self.n_b = arredondar(self.e_b / self.B)
            abaco_dados = abaco1[round(self.n_a, 2)][round(self.n_b, 2)]
            self.lambda1 = abaco_dados[0]
            self.lambda4 = abaco_dados[1]
            self.lambda5 = abaco_dados[2]
            self.angulo = abaco_dados[3]
            self.zona = abaco_dados[4]
            self.alpha_tensao = arredondar(radians(self.angulo))
            self.sigma1 = arredondar(self.k_maj * self.N_k / (self.lambda1 * self.S_sap))
            self.sigma1_lim = arredondar(4/3 * self.P_adm)
        self.sigma4 = arredondar(- self.lambda4 * self.sigma1)
        self.sigma2 = arredondar(self.sigma1 - (self.sigma1 - self.sigma4) * sin(self.alpha_tensao) / (sin(self.alpha_tensao) + cos(self.alpha_tensao)))
        self.sigma3 = arredondar(self.sigma1 - (self.sigma1 - self.sigma4) * cos(self.alpha_tensao) / (sin(self.alpha_tensao) + cos(self.alpha_tensao)))

        # tela tensões na base
        if self.tela_tensoes_base:
            self.tela_tensoes_base.destroy()
        self.tela_tensoes_base = ttk.Labelframe(self.tela_calculo, text="Tensões na base", padding=5)
        self.tela_tensoes_base.pack(fill="both", expand=True)

        tela_excentricidades = ttk.Frame(self.tela_tensoes_base)
        tela_excentricidades.pack(fill="both", expand=True)
        texto_excentricidade_1 = ttk.Label(tela_excentricidades, text="Excentricidades da força vertical", font=fonte_padrao_negrito)
        texto_excentricidade_1.grid(row=0, column=0, sticky="w")
        texto_excentricidade_2 = ttk.Label(tela_excentricidades, text=f"e_a = M_a / N_k")
        texto_excentricidade_2.grid(row=1, column=0, sticky="w")
        texto_excentricidade_3 = ttk.Label(tela_excentricidades, text=f"e_a = {self.M_a} / {self.N_k}")
        texto_excentricidade_3.grid(row=2, column=0, sticky="w")
        texto_excentricidade_4 = ttk.Label(tela_excentricidades, text=f"e_a = {self.e_a} {unidades["comprimento"]}")
        texto_excentricidade_4.grid(row=3, column=0, sticky="w")
        texto_excentricidade_5 = ttk.Label(tela_excentricidades, text=f"e_b = M_b / N_k")
        texto_excentricidade_5.grid(row=1, column=1, sticky="w")
        texto_excentricidade_6 = ttk.Label(tela_excentricidades, text=f"e_b = {self.M_b} / {self.N_k}")
        texto_excentricidade_6.grid(row=2, column=1, sticky="w")
        texto_excentricidade_7 = ttk.Label(tela_excentricidades, text=f"e_b = {self.e_b} {unidades["comprimento"]}")
        texto_excentricidade_7.grid(row=3, column=1, sticky="w")


        separador_1 = ttk.Separator(self.tela_tensoes_base, orient="horizontal")
        separador_1.pack(fill="x")

        tela_abaco = ttk.Frame(self.tela_tensoes_base)
        tela_abaco.pack(fill="both", expand=True)
        texto_abaco_1 = ttk.Label(tela_abaco, text="Dados do ábaco", font=fonte_padrao_negrito)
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
        texto_abaco_8 = ttk.Label(tela_abaco, text=f"Ábaco", font=fonte_padrao_negrito)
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
        texto_tensoes_vertices_1 = ttk.Label(tela_tensoes_vertices, text="Tensões nos vértices da sapata", font=fonte_padrao_negrito)
        texto_tensoes_vertices_1.grid(row=0, column=0, sticky="w")
        texto_tensoes_vertices_2 = ttk.Label(tela_tensoes_vertices, text=f"σ1 = k_maj * N_k / (λ1 * S_sap) ≤ 4 / 3 * P_adm")
        texto_tensoes_vertices_2.grid(row=1, column=0, sticky="w")
        texto_tensoes_vertices_3 = ttk.Label(tela_tensoes_vertices, text=f"σ1 = {self.k_maj} * {self.N_k} / ({self.lambda1} * {self.S_sap}) ≤ 4 / 3 * {self.P_adm}")
        texto_tensoes_vertices_3.grid(row=2, column=0, sticky="w")
        texto_tensoes_vertices_4 = ttk.Label(tela_tensoes_vertices, text=f"σ1 = {self.sigma1} {unidades["tensão"]} ≤ {self.sigma1_lim} {unidades["tensão"]}")
        texto_tensoes_vertices_4.grid(row=3, column=0, sticky="w")

        texto_tensoes_vertices_5 = ttk.Label(tela_tensoes_vertices, text=f"σ4 = λ4 * σ1")
        texto_tensoes_vertices_5.grid(row=1, column=1, sticky="w")
        texto_tensoes_vertices_6 = ttk.Label(tela_tensoes_vertices, text=f"σ4 = {self.lambda4} * {self.sigma1}")
        texto_tensoes_vertices_6.grid(row=2, column=1, sticky="w")
        texto_tensoes_vertices_7 = ttk.Label(tela_tensoes_vertices, text=f"σ4 = {self.sigma4} {unidades["tensão"]}")
        texto_tensoes_vertices_7.grid(row=3, column=1, sticky="w")

        if self.tipo_sapata == "rigida":
            texto_tensoes_vertices_8 = ttk.Label(tela_tensoes_vertices, text=f"σ2 = σ1 - (σ1 - σ4) * sen() / (sen() + cos())")
            texto_tensoes_vertices_8.grid(row=4, column=0, sticky="w")
            texto_tensoes_vertices_9 = ttk.Label(tela_tensoes_vertices, text=f"σ2 = {self.sigma1} - ({self.sigma1} - {self.sigma4}) * sen({self.alpha_tensao}) / (sen({self.alpha_tensao}) + cos({self.alpha_tensao}))")
            texto_tensoes_vertices_9.grid(row=5, column=0, sticky="w")
            texto_tensoes_vertices_10 = ttk.Label(tela_tensoes_vertices, text=f"σ2 = {self.sigma2} {unidades["tensão"]}")
            texto_tensoes_vertices_10.grid(row=6, column=0, sticky="w")

            texto_tensoes_vertices_11 = ttk.Label(tela_tensoes_vertices, text=f"σ3 = σ1 - (σ1 - σ4) * cos() / (sen() + cos())")
            texto_tensoes_vertices_11.grid(row=4, column=1, sticky="w")
            texto_tensoes_vertices_12 = ttk.Label(tela_tensoes_vertices, text=f"σ3 = {self.sigma1} - ({self.sigma1} - {self.sigma4}) * cos({self.alpha_tensao}) / (sen({self.alpha_tensao}) + cos({self.alpha_tensao}))")
            texto_tensoes_vertices_12.grid(row=5, column=1, sticky="w")
            texto_tensoes_vertices_13 = ttk.Label(tela_tensoes_vertices, text=f"σ3 = {self.sigma3} {unidades["tensão"]}")
            texto_tensoes_vertices_13.grid(row=6, column=1, sticky="w")
        elif self.tipo_sapata == "flexivel":
            if self.sigma4 < 0:
                self.sigma4 = 0
                texto_tensoes_vertices_8 = ttk.Label(tela_tensoes_vertices, text=f"σ4 = {self.sigma4} {unidades["tensão"]}")
                texto_tensoes_vertices_8.grid(row=4, column=1, sticky="w")

    def momentos_internos_2_excentricidade(self):
        #tela de momentos internos 2 excentricidades
        if self.tela_momentos_internos_2_excentricidade:
            self.tela_momentos_internos_2_excentricidade.destroy()
        self.tela_momentos_internos_2_excentricidade = ttk.Labelframe(self.tela_calculo, text="Momentos fletores internos solicitantes", padding=5)
        self.tela_momentos_internos_2_excentricidade.pack(expand=True, fill="both")

        # pelo CEB-70
        tela_ceb = ttk.Frame(self.tela_momentos_internos_2_excentricidade)
        tela_ceb.pack(expand=True, fill="both")
        texto_ceb_1 = ttk.Label(tela_ceb, text="Limites para aplicação do processo CEB-70", font=fonte_padrao_negrito)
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

            if self.tipo_sapata == "rigida":
                #pressão no solo
                self.p_dA = arredondar(max(2/3 * self.sigma1, (self.sigma1 + self.sigma2) / 2))
                self.p_dB = arredondar(max(2/3 *self.sigma1, (self.sigma1 + self.sigma3) / 2))
                self.p_d = arredondar(max(self.p_dA, self.p_dB))

                tela_pressao = ttk.Frame(self.tela_momentos_internos_2_excentricidade)
                tela_pressao.pack(expand=True, fill="both")
                texto_pressao_1 = ttk.Label(tela_pressao, text=f"Pressão no solo", font=fonte_padrao_negrito)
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
                texto_pressao_9 = ttk.Label(tela_pressao, text=f"| {arredondar(2 / 3 * self.sigma1)}")
                texto_pressao_9.grid(row=5, column=1, sticky="w")
                texto_pressao_10 = ttk.Label(tela_pressao, text=f"| {arredondar((self.sigma1 + self.sigma2) / 2)}")
                texto_pressao_10.grid(row=6, column=1, sticky="w")

                texto_pressao_11 = ttk.Label(tela_pressao, text=f"p_dA = {self.p_dA} {unidades["tensão"]}")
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
                texto_pressao_19 = ttk.Label(tela_pressao, text=f"| {arredondar(2 / 3 * self.sigma1)}")
                texto_pressao_19.grid(row=5, column=3, sticky="w")
                texto_pressao_20 = ttk.Label(tela_pressao, text=f"| {arredondar((self.sigma1 + self.sigma3) / 2)}")
                texto_pressao_20.grid(row=6, column=3, sticky="w")

                texto_pressao_21 = ttk.Label(tela_pressao, text=f"p_dB = {self.p_dB} {unidades["tensão"]}")
                texto_pressao_21.grid(row=7, column=2, columnspan=2, sticky="w")

                separador_2 = ttk.Separator(self.tela_momentos_internos_2_excentricidade, orient="horizontal")
                separador_2.pack(fill="x")

                #distância da seção de referência S1
                self.x_A = arredondar(self.c_a + 0.15 * self.a_p)
                self.x_B = arredondar(self.c_b + 0.15 * self.b_p)

                tela_distancia = ttk.Frame(self.tela_momentos_internos_2_excentricidade)
                tela_distancia.pack(expand=True, fill="both")

                texto_distancia_1 = ttk.Label(tela_distancia, text="Distâncias das seções de referência S1 às extremidades da sapata", font=fonte_padrao_negrito)
                texto_distancia_1.grid(row=0, column=0, columnspan=3, sticky="w")
                texto_distancia_2 = ttk.Label(tela_distancia, text=f"x_A = c_a + 0.15 * a_p")
                texto_distancia_2.grid(row=1, column=0, sticky="w")
                texto_distancia_3 = ttk.Label(tela_distancia, text=f"x_A = {self.c_a} + 0.15 * {self.a_p}")
                texto_distancia_3.grid(row=2, column=0, sticky="w")
                texto_distancia_4 = ttk.Label(tela_distancia, text=f"x_A = {self.x_A} {unidades["comprimento"]}")
                texto_distancia_4.grid(row=3, column=0, sticky="w")
                texto_distancia_5 = ttk.Label(tela_distancia, text=f"x_B = c_b + 0.15 * b_p")
                texto_distancia_5.grid(row=1, column=1, sticky="w")
                texto_distancia_6 = ttk.Label(tela_distancia, text=f"x_B = {self.c_b} + 0.15 * {self.b_p}")
                texto_distancia_6.grid(row=2, column=1, sticky="w")
                texto_distancia_7 = ttk.Label(tela_distancia, text=f"x_B = {self.x_B} {unidades["comprimento"]}")
                texto_distancia_7.grid(row=3, column=1, sticky="w")

                separador_3 = ttk.Separator(self.tela_momentos_internos_2_excentricidade, orient="horizontal")
                separador_3.pack(fill="x")


                #momento fletor na seção de referência S1
                self.M_1Ad = arredondar(self.gama_f * self.p_dA * (self.x_A ** 2) * self.B / 2)
                self.M_1Bd = arredondar(self.gama_f * self.p_dB * (self.x_B ** 2) * self.A / 2)

                tela_momento_fletor = ttk.Frame(self.tela_momentos_internos_2_excentricidade)
                tela_momento_fletor.pack(expand=True, fill="both")

                texto_momento_fletor_1 = tk.Label(tela_momento_fletor, text="Cálculo dos momentos fletores nas seções de referência S1A e S1B", font=fonte_padrao_negrito)
                texto_momento_fletor_1.grid(row=0, column=0, columnspan=3, sticky="w")
                texto_momento_fletor_2 = tk.Label(tela_momento_fletor, text=f"M_1Ad = γf * p_dA * (x_A)^ 2 * B / 2")
                texto_momento_fletor_2.grid(row=1, column=0, sticky="w")
                texto_momento_fletor_3 = tk.Label(tela_momento_fletor, text=f"M_1Ad = {self.gama_f} * {self.p_dA} * ({self.x_A})^ 2 * {self.B} / 2")
                texto_momento_fletor_3.grid(row=2, column=0, sticky="w")
                texto_momento_fletor_4 = tk.Label(tela_momento_fletor, text=f"M_1Ad = {self.M_1Ad} {unidades["momento"]}")
                texto_momento_fletor_4.grid(row=3, column=0, sticky="w")
                texto_momento_fletor_5 = tk.Label(tela_momento_fletor, text=f"M_1Bd = γf * p_dB * (x_B)^ 2 * B / 2")
                texto_momento_fletor_5.grid(row=1, column=1, sticky="w")
                texto_momento_fletor_6 = tk.Label(tela_momento_fletor, text=f"M_1Bd = {self.gama_f} * {self.p_dB} * ({self.x_B})^ 2 * {self.A} / 2")
                texto_momento_fletor_6.grid(row=2, column=1, sticky="w")
                texto_momento_fletor_7 = tk.Label(tela_momento_fletor, text=f"M_1Bd = {self.M_1Bd} {unidades["momento"]}")
                texto_momento_fletor_7.grid(row=3, column=1, sticky="w")

            elif self.tipo_sapata == "flexivel":
                self.p_d = arredondar(max(0.8 * self.sigma1, (self.sigma1 + self.sigma4) / 2))
                self.N_d = arredondar(self.p_d * self.S_sap)
                lado = self.A
                lado_pilar = self.a_p
                outro_lado = self.B
                outro_pilar = self.b_p

                #área por trapézios
                self.M_1Ad = self.N_d / 4 * (((lado - lado_pilar)/6) * ((2 * outro_lado + outro_pilar)/(outro_lado + outro_pilar)) + lado_pilar/6)
                self.M_1Bd = self.N_d / 4 * (((outro_lado - outro_pilar)/6) * ((2 * lado + lado_pilar)/(lado + lado_pilar)) + outro_pilar/6)
                self.M_1Bd = arredondar(self.M_1Bd)
                self.M_1Ad = arredondar(self.M_1Ad)

                self.V_Ad = arredondar(self.N_d / 4 * (1 - self.b_p / self.B) * (1 - self.a_p / self.A))
                self.V_Bd = arredondar(self.N_d / 4 * (1 - self.b_p / self.B) * (1 - self.a_p / self.A))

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


                texto_pressao_solo_1 = ttk.Label(tela_pressao, text="Pressão no solo", font=fonte_padrao_negrito)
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
                texto_pressao_solo_8 = ttk.Label(tela_pressao, text=f"p_d = {self.p_d} {unidades["tensão"]}")
                texto_pressao_solo_8.grid(row=7, column=0, columnspan=2, sticky="w")

                texto_forca_1 = ttk.Label(tela_forca, text="Força normal de cálculo", font=fonte_padrao_negrito)
                texto_forca_1.grid(row=0, column=0, sticky="w")
                texto_forca_2 = ttk.Label(tela_forca, text="N_d = p_d * S_sap")
                texto_forca_2.grid(row=1, column=0, sticky="w")
                texto_forca_3 = ttk.Label(tela_forca, text=f"N_d = {self.p_d} * {self.S_sap}")
                texto_forca_3.grid(row=2, column=0, sticky="w")
                texto_forca_4 = ttk.Label(tela_forca, text=f"N_d = {self.N_d} {unidades["força"]}")
                texto_forca_4.grid(row=3, column=0, sticky="w")

                texto_momento_1 = ttk.Label(tela_momento, text="Cálculo dos momentos fletores máximos", font=fonte_padrao_negrito)
                texto_momento_1.grid(row=0, column=0, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = N_d / 4 * (((A - a_p) / 6) * ((2 * B + b_p) / (B + b_p)) + a_p / 6)")
                texto_momento_1.grid(row=1, column=0, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = {self.N_d} / 4 * ((({lado} - {lado_pilar}) / 6) * ((2 * {outro_lado} + {outro_pilar}) / ({outro_lado} + {outro_pilar})) + {lado_pilar} / 6)")
                texto_momento_1.grid(row=2, column=0, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Ad = {self.M_1Ad} {unidades["momento"]}")
                texto_momento_1.grid(row=3, column=0, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text="M_1Bd = N_d / 4 * (((B - b_p) / 6) * ((2 * A + a_p) / (A + a_p)) + b_p / 6)")
                texto_momento_1.grid(row=1, column=1, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Bd = {self.N_d} / 4 * ((({outro_lado} - {outro_pilar}) / 6) * ((2 * {lado} + {lado_pilar}) / ({lado} + {lado_pilar})) + {outro_pilar} / 6)")
                texto_momento_1.grid(row=2, column=1, sticky="w")
                texto_momento_1 = ttk.Label(tela_momento, text=f"M_1Bd = {self.M_1Bd} {unidades["momento"]}")
                texto_momento_1.grid(row=3, column=1, sticky="w")


                texto_cortante_1 = ttk.Label(tela_cortante, text="Cálculo dos momentos fletores máximos", font=fonte_padrao_negrito)
                texto_cortante_1.grid(row=0, column=0, sticky="w")
                texto_cortante_2 = ttk.Label(tela_cortante, text=f"V_Ad = V_Bd = N_d / 4 * (1 - b_p / B) * (1 - a_p / A)")
                texto_cortante_2.grid(row=1, column=0, sticky="w")
                texto_cortante_2 = ttk.Label(tela_cortante, text=f"V_Ad = V_Bd = {self.N_d} / 4 * (1 - {self.b_p} / {self.B}) * (1 - {self.a_p} / {self.A})")
                texto_cortante_2.grid(row=2, column=0, sticky="w")
                texto_cortante_2 = ttk.Label(tela_cortante, text=f"V_Ad = V_Bd = {self.V_Ad} {unidades["força"]}")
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
        tela_armadura = ttk.Labelframe(self.tela_calculo, text="Armaduras de flexão", padding=5)
        tela_armadura.pack(expand=True, fill="both")

        # área da armadura
        self.A_sA = arredondar(self.M_1Ad / (0.85 * self.d * self.f_yd)) #distribuída ao longo de B
        self.A_sB = arredondar(self.M_1Bd / (0.85 * self.d * self.f_yd)) #distribuída ao longo de A

        tela_armadura_area = ttk.Frame(tela_armadura)
        tela_armadura_area.pack(expand=True, fill="both")
        texto_armadura_area_0 = ttk.Label(tela_armadura_area, text="Área de armadura", font=fonte_padrao_negrito)
        texto_armadura_area_0.grid(row=0, column=0, sticky="w")
        texto_armadura_area_1 = ttk.Label(tela_armadura_area, text="A_sA = M_1Ad / (0.85 * d * f_yd)")
        texto_armadura_area_1.grid(row=1, column=0, sticky="w")
        texto_armadura_area_2 = ttk.Label(tela_armadura_area, text=f"A_sA = {self.M_1Ad} / (0.85 * {self.d} * {self.f_yd})")
        texto_armadura_area_2.grid(row=2, column=0, sticky="w")
        texto_armadura_area_3 = ttk.Label(tela_armadura_area, text=f"A_sA = {self.A_sA} {unidades["área"]}")
        texto_armadura_area_3.grid(row=3, column=0, sticky="w")
        texto_armadura_area_4 = ttk.Label(tela_armadura_area, text="A_sB = M_1Bd / (0.85 * d * f_yd)")
        texto_armadura_area_4.grid(row=1, column=1, sticky="w")
        texto_armadura_area_5 = ttk.Label(tela_armadura_area, text=f"A_sB = {self.M_1Bd} / (0.85 * {self.d} * {self.f_yd})")
        texto_armadura_area_5.grid(row=2, column=1, sticky="w")
        texto_armadura_area_6 = ttk.Label(tela_armadura_area, text=f"A_sB = {self.A_sB} {unidades["área"]}")
        texto_armadura_area_6.grid(row=3, column=1, sticky="w")

        separador_1 = ttk.Separator(tela_armadura, orient="horizontal")
        separador_1.pack(fill="x")

        # área de armadura por metro de largura
        self.Tx_A = arredondar(self.A_sA / ((self.B - 2 * self.cobrimento) / 100))
        self.Tx_B = arredondar(self.A_sB / ((self.A - 2 * self.cobrimento) / 100))

        tela_armadura_largura = ttk.Frame(tela_armadura)
        tela_armadura_largura.pack(expand=True, fill="both")
        texto_armadura_barra_0 = ttk.Label(tela_armadura_largura, text="Área de armadura por metro de largura", font=fonte_padrao_negrito)
        texto_armadura_barra_0.grid(row=0, column=0, sticky="w")
        texto_armadura_barra_1 = ttk.Label(tela_armadura_largura, text="Tx_A = A_sA / (B - 2 * cobrimento)")
        texto_armadura_barra_1.grid(row=1, column=0, sticky="w")
        texto_armadura_barra_2 = ttk.Label(tela_armadura_largura, text=f"Tx_A = {self.A_sA} / ({self.B} - 2 * {self.cobrimento})")
        texto_armadura_barra_2.grid(row=2, column=0, sticky="w")
        texto_armadura_barra_3 = ttk.Label(tela_armadura_largura, text=f"Tx_A = {self.Tx_A} {unidades["área"]}/m")
        texto_armadura_barra_3.grid(row=3, column=0, sticky="w")
        texto_armadura_barra_4 = ttk.Label(tela_armadura_largura, text="Tx_B = A_sB / (A - 2 * cobrimento)")
        texto_armadura_barra_4.grid(row=1, column=1, sticky="w")
        texto_armadura_barra_5 = ttk.Label(tela_armadura_largura, text=f"Tx_B = {self.A_sB} / ({self.A} - 2 * {self.cobrimento})")
        texto_armadura_barra_5.grid(row=2, column=1, sticky="w")
        texto_armadura_barra_6 = ttk.Label(tela_armadura_largura, text=f"Tx_B = {self.Tx_B} {unidades["área"]}/m")
        texto_armadura_barra_6.grid(row=3, column=1, sticky="w")

        separador_2 = ttk.Separator(tela_armadura, orient="horizontal")
        separador_2.pack(fill="x")

        # número de barras
        area_bitola = ((self.bitola_sapata /10 / 2) ** 2) * pi
        self.barras_A = arredondar(self.A_sA / area_bitola)
        self.barras_B = arredondar(self.A_sB / area_bitola)

        tela_armadura_barra = ttk.Frame(tela_armadura)
        tela_armadura_barra.pack(expand=True, fill="both")
        texto_armadura_barra_0 = ttk.Label(tela_armadura_barra, text="Número de barras", font=fonte_padrao_negrito)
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
        self.rho_A = arredondar(self.barras_A * area_bitola / (100 * self.d))
        self.rho_B = arredondar(self.barras_B * area_bitola / (100 * self.d))

        tela_armadura_taxa = ttk.Frame(tela_armadura)
        tela_armadura_taxa.pack(expand=True, fill="both")
        texto_armadura_taxa_0 = ttk.Label(tela_armadura_taxa, text="Taxa de armadura", font=fonte_padrao_negrito)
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
        self.s_A = arredondar((self.B - 2 * self.cobrimento) / self.barras_A)
        self.s_B = arredondar((self.A - 2 * self.cobrimento) / self.barras_B)

        tela_armadura_espacamento = ttk.Frame(tela_armadura)
        tela_armadura_espacamento.pack(expand=True, fill="both")
        texto_armadura_espacamento_0 = ttk.Label(tela_armadura_espacamento, text="Espaçamento", font=fonte_padrao_negrito)
        texto_armadura_espacamento_0.grid(row=0, column=0, sticky="w")
        texto_armadura_espacamento_1 = ttk.Label(tela_armadura_espacamento, text="s_A = (B - 2 * cobrimento) / nº barras A")
        texto_armadura_espacamento_1.grid(row=1, column=0, sticky="w")
        texto_armadura_espacamento_2 = ttk.Label(tela_armadura_espacamento, text=f"s_A = ({self.B} - 2 * {self.cobrimento}) / {self.barras_A}")
        texto_armadura_espacamento_2.grid(row=2, column=0, sticky="w")
        texto_armadura_espacamento_3 = ttk.Label(tela_armadura_espacamento, text=f"s_A = {self.s_A} {unidades["comprimento"]}")
        texto_armadura_espacamento_3.grid(row=3, column=0, sticky="w")
        texto_armadura_espacamento_4 = ttk.Label(tela_armadura_espacamento, text="s_B = (A - 2 * cobrimento) / nº barras B - 1")
        texto_armadura_espacamento_4.grid(row=1, column=1, sticky="w")
        texto_armadura_espacamento_5 = ttk.Label(tela_armadura_espacamento, text=f"s_B = ({self.A} - 2 * {self.cobrimento}) / ({self.barras_B})")
        texto_armadura_espacamento_5.grid(row=2, column=1, sticky="w")
        texto_armadura_espacamento_6 = ttk.Label(tela_armadura_espacamento, text=f"s_B = {self.s_B} {unidades["comprimento"]}")
        texto_armadura_espacamento_6.grid(row=3, column=1, sticky="w")

        self.s_A = ((self.s_A // 0.5) + 1) / 2
        self.s_B = ((self.s_B // 0.5) + 1) / 2

        texto_armadura_espacamento_7 = ttk.Label(tela_armadura_espacamento, text=f"s_A = {self.s_A} {unidades["comprimento"]}")
        texto_armadura_espacamento_7.grid(row=4, column=0, sticky="w")
        texto_armadura_espacamento_8 = ttk.Label(tela_armadura_espacamento, text=f"s_B = {self.s_B} {unidades["comprimento"]}")
        texto_armadura_espacamento_8.grid(row=4, column=1, sticky="w")


        separador_5 = ttk.Separator(tela_armadura, orient="horizontal")
        separador_5.pack(fill="x")

        self.l_b_sap = arredondar(self.ancoragem(self.bitola_sapata)/10)
        self.gancho_vert = int((self.h_0 - 2 * (self.cobrimento + self.bitola_sapata/20))//1)
        self.gancho_incl = int((self.l_b_sap - self.gancho_vert)//1 + 1)
        tela_ancoragem = ttk.Frame(tela_armadura)
        tela_ancoragem.pack(expand=True, fill="both")
        texto_comprimento_ancoragem_1 = ttk.Label(tela_ancoragem, text="Comprimento de ancoragem", font=fonte_padrao_negrito)
        texto_comprimento_ancoragem_1.grid(column=0, row=0, sticky="w")
        texto_comprimento_ancoragem_2 = ttk.Label(tela_ancoragem, text=f"l_b,nec = {self.l_b_sap} {unidades["comprimento"]}")
        texto_comprimento_ancoragem_2.grid(column=0, row=1, sticky="w")

    def detalhamento(self):
        # tela momentos internos
        tela_detalhamento = ttk.Labelframe(self.tela_calculo, text="Detalhamento da sapata", padding=5)
        tela_detalhamento.pack(expand=True, fill="both")

        #tela de desenho
        desenho = tk.Canvas(tela_detalhamento, height=(self.B+100), width=(self.A+100))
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
                            text=f"{self.barras_A} N1 - Ø {self.bitola_sapata} {unidades["bitola"]} c/{self.s_A} C = {C_A}")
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
                            text=f"{self.barras_B} N2 - Ø {self.bitola_sapata} {unidades["bitola"]} c/{self.s_B} C = {C_B}")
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
        tela_diagonal_comprimida = ttk.Labelframe(self.tela_calculo, text=f"Verificação da punção", padding=5)
        tela_diagonal_comprimida.pack(expand=True, fill="both")

        # superfície crítica C'
        tela_C_linha = ttk.Labelframe(tela_diagonal_comprimida, text=f"Verificação da superfície crítica C'", padding=5)
        tela_C_linha.pack(expand=True, fill="both")
        tela_C_linha.columnconfigure(2, weight=1)

        #distância a*
        texto_dist_a_1 = ttk.Label(tela_C_linha, text=f"Distância a'", font=fonte_padrao_negrito)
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

        texto_dist_a_7 = ttk.Label(tela_C_linha, text=f"a' = {a_ast} {unidades["comprimento"]}")
        texto_dist_a_7.grid(row=4, column=0, sticky="w")

        separador_1 = ttk.Separator(tela_C_linha, orient="horizontal")
        separador_1.grid(row=5, column=0, columnspan=3, sticky="ew")


        #Área limitada pelo contorno C’
        texto_area_lim_1 = ttk.Label(tela_C_linha, text=f"Área limitada pelo contorno C'", font=fonte_padrao_negrito)
        texto_area_lim_1.grid(row=6, column=0, columnspan=3, sticky="w")

        A_Clinha = arredondar(self.a_p * self.b_p + 2 * self.a_p * a_ast + 2 * self.b_p * a_ast + pi * a_ast ** 2)

        texto_area_lim_2 = ttk.Label(tela_C_linha, text=f"A_cont = a_p * b_p + 2 * a_p * a' + 2 * b_p * a' + pi * (a')^ 2")
        texto_area_lim_2.grid(row=7, column=0, columnspan=3, sticky="w")
        texto_area_lim_3 = ttk.Label(tela_C_linha, text=f"A_cont = {self.a_p} * {self.b_p} + 2 * {self.a_p} * {a_ast} + 2 * {self.b_p} * {a_ast} + pi * ({a_ast})^ 2")
        texto_area_lim_3.grid(row=8, column=0, columnspan=3, sticky="w")
        texto_area_lim_4 = ttk.Label(tela_C_linha, text=f"A_cont = {A_Clinha} {unidades["área"]}")
        texto_area_lim_4.grid(row=9, column=0, columnspan=3, sticky="w")

        separador_2 = ttk.Separator(tela_C_linha, orient="horizontal")
        separador_2.grid(row=10, column=0, columnspan=3, sticky="ew")


        #Força sobre a sapata reduzida da reação do solo
        texto_forca_red_1 = ttk.Label(tela_C_linha, text=f"Força de punção reduzida da reação do solo", font=fonte_padrao_negrito)
        texto_forca_red_1.grid(row=11, column=0, columnspan=3, sticky="w")

        delta_F_Sd = arredondar(self.p_d * A_Clinha)
        self.F_Sd = arredondar(self.gama_f * self.N_k)
        F_Sd_red = arredondar(self.F_Sd - delta_F_Sd)

        texto_forca_red_2 = ttk.Label(tela_C_linha, text=f"F_Sd,red = γf * N_k - p_d * A_cont")
        texto_forca_red_2.grid(row=12, column=0, columnspan=3, sticky="w")
        texto_forca_red_3 = ttk.Label(tela_C_linha, text=f"F_Sd,red = {self.gama_f} * {self.N_k} - {self.p_d} * {A_Clinha}")
        texto_forca_red_3.grid(row=13, column=0, columnspan=3, sticky="w")
        texto_forca_red_4 = ttk.Label(tela_C_linha, text=f"F_Sd,red = {F_Sd_red} {unidades["força"]}")
        texto_forca_red_4.grid(row=14, column=0, columnspan=3, sticky="w")

        separador_3 = ttk.Separator(tela_C_linha, orient="horizontal")
        separador_3.grid(row=15, column=0, columnspan=3, sticky="ew")


        #perimetro e altura útil
        texto_perimetro_1 = ttk.Label(tela_C_linha, text=f"Perímetro do contorno C’", font=fonte_padrao_negrito)
        texto_perimetro_1.grid(row=16, column=0, columnspan=3, sticky="w")

        self.u = arredondar(2 * (self.a_p + self.b_p) + 2 * pi * a_ast)

        texto_perimetro_2 = ttk.Label(tela_C_linha, text=f"u' = 2 * a_p + 2 * b_p + 2 * π * a'")
        texto_perimetro_2.grid(row=17, column=0, columnspan=3, sticky="w")
        texto_perimetro_3 = ttk.Label(tela_C_linha, text=f"u' = 2 * {self.a_p} + 2 * {self.b_p} + 2 * π * {a_ast}")
        texto_perimetro_3.grid(row=18, column=0, columnspan=3, sticky="w")
        texto_perimetro_4 = ttk.Label(tela_C_linha, text=f"u' = {self.u} {unidades["comprimento"]}")
        texto_perimetro_4.grid(row=19, column=0, columnspan=3, sticky="w")

        separador_4 = ttk.Separator(tela_C_linha, orient="horizontal")
        separador_4.grid(row=20, column=0, columnspan=3, sticky="ew")

        texto_altura_util_1 = ttk.Label(tela_C_linha, text=f"Altura útil ao longo do contorno C’", font=fonte_padrao_negrito)
        texto_altura_util_1.grid(row=21, column=0, columnspan=3, sticky="w")

        d_C = arredondar(((self.d - (self.h - self.h_0) * a_ast / self.c_a) + (self.d - (self.h - self.h_0) * a_ast / self.c_b)) / 2)

        texto_altura_util_2 = ttk.Label(tela_C_linha, text=f"d' = (d_a + d_b) / 2")
        texto_altura_util_2.grid(row=22, column=0, columnspan=3, sticky="w")
        texto_altura_util_3 = ttk.Label(tela_C_linha, text=f"d' = ((d - (h - h_0) * a' / c_a) + (d - (h - h_0) * a' / c_b)) / 2")
        texto_altura_util_3.grid(row=23, column=0, columnspan=3, sticky="w")
        texto_altura_util_4 = ttk.Label(tela_C_linha, text=f"d' = (({self.d} - ({self.h} - {self.h_0}) * {a_ast} / {self.c_a}) + ({self.d} - ({self.h} - {self.h_0}) * {a_ast} / {self.c_b})) / 2")
        texto_altura_util_4.grid(row=24, column=0, columnspan=3, sticky="w")
        texto_altura_util_5 = ttk.Label(tela_C_linha, text=f"d' = {d_C} {unidades["comprimento"]}")
        texto_altura_util_5.grid(row=25, column=0, columnspan=3, sticky="w")

        separador_5 = ttk.Separator(tela_C_linha, orient="horizontal")
        separador_5.grid(row=26, column=0, columnspan=3, sticky="ew")


        #Tensão de cisalhamento atuante
        if self.M_a == 0 and self.M_b == 0:
            self.tau_Sd1 = arredondar(F_Sd_red / (self.u * d_C))
            texto_tensao_atuante_1 = ttk.Label(tela_C_linha, text=f"Tensão de cisalhamento atuante", font=fonte_padrao_negrito)
            texto_tensao_atuante_1.grid(row=27, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_2 = ttk.Label(tela_C_linha, text=f"τ_Sd = F_Sd,red / (u' * d')")
            texto_tensao_atuante_2.grid(row=28, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_3 = ttk.Label(tela_C_linha, text=f"τ_Sd = {F_Sd_red} / ({self.u} * {d_C})")
            texto_tensao_atuante_3.grid(row=29, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_4 = ttk.Label(tela_C_linha, text=f"τ_Sd = {self.tau_Sd1} {unidades["tensão"]}")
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
            W_p = arredondar((C_1**2) / 2 + C_1*C_2 + 4*C_2*d_C + 16*(d_C**2) + 2*pi*d_C*C_1)
            self.tau_Sd1A = arredondar(F_Sd_red / (self.u * d_C) + KA * self.gama_f * self.M_a / (W_p * d_C))

            texto_tensao_atuante_1 = ttk.Label(tela_C_linha, text=f"Tensão de cisalhamento atuante c/ momento fletor M_a", font=fonte_padrao_negrito)
            texto_tensao_atuante_1.grid(row=27, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_2 = ttk.Label(tela_C_linha, text=f"C1 = a_p")
            texto_tensao_atuante_2.grid(row=28, column=0, sticky="w")
            texto_tensao_atuante_3 = ttk.Label(tela_C_linha, text=f"C1 = {self.a_p} {unidades["comprimento"]}")
            texto_tensao_atuante_3.grid(row=29, column=0,  sticky="w")

            texto_tensao_atuante_4 = ttk.Label(tela_C_linha, text=f"C2 = b_p")
            texto_tensao_atuante_4.grid(row=28, column=1, sticky="w")
            texto_tensao_atuante_5 = ttk.Label(tela_C_linha, text=f"C2 = {self.b_p} {unidades["comprimento"]}")
            texto_tensao_atuante_5.grid(row=29, column=1, sticky="w")

            texto_tensao_atuante_6 = ttk.Label(tela_C_linha, text=f"C1 / C2 = {C_1} / {C_2}")
            texto_tensao_atuante_6.grid(row=30, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_7 = ttk.Label(tela_C_linha, text=f"C1 / C2 = {arredondar(C_1/C_2)} → K = {KA}")
            texto_tensao_atuante_7.grid(row=31, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_8 = ttk.Label(tela_C_linha, text=f"")
            texto_tensao_atuante_8.grid(row=32, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_9 = ttk.Label(tela_C_linha, text=f"W_p = (C1)^ 2 / 2 + C1 * C2 + 4 * C2 * d' + 16 * (d')^ 2 + 2 * π * d' * C1")
            texto_tensao_atuante_9.grid(row=33, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_10 = ttk.Label(tela_C_linha, text=f"W_p = ({C_1})^ 2) / 2 + {C_1} * {C_2} + 4 * {C_2} * {d_C} + 16 * ({d_C}^ 2) + 2 * π * {d_C} * {C_1}")
            texto_tensao_atuante_10.grid(row=34, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_11 = ttk.Label(tela_C_linha, text=f"W_p = {W_p} {unidades["área"]}")
            texto_tensao_atuante_11.grid(row=35, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_12 = ttk.Label(tela_C_linha, text=f"")
            texto_tensao_atuante_12.grid(row=36, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_13 = ttk.Label(tela_C_linha, text=f"τ_SdA = F_Sd,red / (u' * d') + K * γf * M_a / (W_p * d')")
            texto_tensao_atuante_13.grid(row=37, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_14 = ttk.Label(tela_C_linha, text=f"τ_SdA = {F_Sd_red} / ({self.u} * {d_C}) + {KA} * {self.gama_f} * {self.M_a} / ({W_p} * {d_C})")
            texto_tensao_atuante_14.grid(row=38, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_15 = ttk.Label(tela_C_linha, text=f"τ_SdA = {self.tau_Sd1A} {unidades["tensão"]}")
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
            W_p = arredondar((C_1**2) / 2 + C_1*C_2 + 4*C_2*d_C + 16*(d_C**2) + 2*pi*d_C*C_1)
            self.tau_Sd1B = arredondar(F_Sd_red / (self.u * d_C) + KB * self.gama_f * self.M_b / (W_p * d_C))

            texto_tensao_atuante_16 = ttk.Label(tela_C_linha, text=f"Tensão de cisalhamento atuante c/ momento fletor M_b", font=fonte_padrao_negrito)
            texto_tensao_atuante_16.grid(row=27, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_17 = ttk.Label(tela_C_linha, text=f"C1 = b_p")
            texto_tensao_atuante_17.grid(row=28, column=0, sticky="w")
            texto_tensao_atuante_18 = ttk.Label(tela_C_linha, text=f"C1 = {self.b_p} {unidades["comprimento"]}")
            texto_tensao_atuante_18.grid(row=29, column=0, sticky="w")

            texto_tensao_atuante_19 = ttk.Label(tela_C_linha, text=f"C2 = a_p")
            texto_tensao_atuante_19.grid(row=28, column=1, sticky="w")
            texto_tensao_atuante_20 = ttk.Label(tela_C_linha, text=f"C2 = {self.a_p} {unidades["comprimento"]}")
            texto_tensao_atuante_20.grid(row=29, column=1, sticky="w")

            texto_tensao_atuante_21 = ttk.Label(tela_C_linha, text=f"C1 / C2 = {C_1} / {C_2}")
            texto_tensao_atuante_21.grid(row=30, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_22 = ttk.Label(tela_C_linha, text=f"C1 / C2 = {arredondar(C_1/C_2)} → K = {KB}")
            texto_tensao_atuante_22.grid(row=31, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_23 = ttk.Label(tela_C_linha, text=f"")
            texto_tensao_atuante_23.grid(row=32, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_24 = ttk.Label(tela_C_linha, text=f"W_p = (C1)^ 2 / 2 + C1 * C2 + 4 * C2 * d' + 16 * (d')^ 2 + 2 * π * d' * C1")
            texto_tensao_atuante_24.grid(row=33, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_25 = ttk.Label(tela_C_linha, text=f"W_p = ({C_1})^ 2) / 2 + {C_1} * {C_2} + 4 * {C_2} * {d_C} + 16 * ({d_C}^ 2) + 2 * π * {d_C} * {C_1}")
            texto_tensao_atuante_25.grid(row=34, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_26 = ttk.Label(tela_C_linha, text=f"W_p = {W_p} {unidades["área"]}")
            texto_tensao_atuante_26.grid(row=35, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_27 = ttk.Label(tela_C_linha, text=f"")
            texto_tensao_atuante_27.grid(row=36, column=0, columnspan=3, sticky="w")

            texto_tensao_atuante_28 = ttk.Label(tela_C_linha, text=f"τ_SdA = F_Sd,red / (u' * d') + K * γf * M_b / (W_p * d')")
            texto_tensao_atuante_28.grid(row=37, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_29 = ttk.Label(tela_C_linha, text=f"τ_SdA = {F_Sd_red} / ({self.u} * {d_C}) + {KB} * {self.gama_f} * {self.M_b} / ({W_p} * {d_C})")
            texto_tensao_atuante_29.grid(row=38, column=0, columnspan=3, sticky="w")
            texto_tensao_atuante_30 = ttk.Label(tela_C_linha, text=f"τ_SdA = {self.tau_Sd1A} {unidades["tensão"]}")
            texto_tensao_atuante_30.grid(row=39, column=0, columnspan=3, sticky="w")

        separador_6 = ttk.Separator(tela_C_linha, orient="horizontal")
        separador_6.grid(row=40, column=0, columnspan=3, sticky="ew")


        #Tensão de cisalhamento resistente
        #taxa geométrica de armadura de flexão aderente
        rho = min(arredondar((self.rho_A * self.rho_B)**0.5), 0.02)

        texto_taxa_1 = ttk.Label(tela_C_linha, text=f"Taxa geométrica de armadura de flexão aderente", font=fonte_padrao_negrito)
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
        k_e = min(arredondar(1 + (20/d_C)**0.5), 2)

        texto_escala_puncao_1 = ttk.Label(tela_C_linha, text=f"Coeficiente de escala para punção", font=fonte_padrao_negrito)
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
        f_cd2 = arredondar(0.6 * (1 - self.concreto / 250) * self.concreto / (10 * self.gama_c))

        texto_tensao_compressao_1 = ttk.Label(tela_C_linha, text=f"Resistência de cálculo do concreto à compressão para regiões não fissuradas", font=fonte_padrao_negrito)
        texto_tensao_compressao_1.grid(row=51, column=0, columnspan=3, sticky="w")

        texto_tensao_compressao_2 = ttk.Label(tela_C_linha, text=f"f_cd2 = 0.6 * (1 - f_ck / 250) * f_ck / (10 * γc)")
        texto_tensao_compressao_2.grid(row=52, column=0, columnspan=3, sticky="w")
        texto_tensao_compressao_3 = ttk.Label(tela_C_linha, text=f"f_cd2 = 0.6 * (1 - {self.concreto} / 250) * {self.concreto} / (10 * {self.gama_c})")
        texto_tensao_compressao_3.grid(row=53, column=0, columnspan=3, sticky="w")
        texto_tensao_compressao_4 = ttk.Label(tela_C_linha, text=f"f_cd2 = {f_cd2} {unidades["tensão"]}")
        texto_tensao_compressao_4.grid(row=54, column=0, columnspan=3, sticky="w")

        separador_9 = ttk.Separator(tela_C_linha, orient="horizontal")
        separador_9.grid(row=55, column=0, columnspan=3, sticky="ew")

        #tensão de cisalhamento resistente (τRd1) na superfície C’
        self.tau_Rd1 = 0.13 * k_e * ((100 * rho * self.concreto)**(1/3)) * 2 * d_C / a_ast
        self.tau_Rd1 = arredondar(min(self.tau_Rd1, 0.5 * f_cd2))

        texto_tensao_resistente_1 = ttk.Label(tela_C_linha, text=f"Tensão de cisalhamento resistente", font=fonte_padrao_negrito)
        texto_tensao_resistente_1.grid(row=56, column=0, columnspan=3, sticky="w")

        texto_tensao_resistente_2 = ttk.Label(tela_C_linha, text=f"τ_Rd1 = 0.13 * k_e * (100 * ρ * f_ck)^ (1/3) * 2 * d' / a' ≤ 0.5 * f_cd2")
        texto_tensao_resistente_2.grid(row=57, column=0, columnspan=3, sticky="w")
        texto_tensao_resistente_3 = ttk.Label(tela_C_linha, text=f"τ_Rd1 = 0.13 * {k_e} * (100 * {rho} * {self.concreto})^ (1/3) * 2 * {d_C} / {a_ast} ≤ {arredondar(0.5 * f_cd2)}")
        texto_tensao_resistente_3.grid(row=58, column=0, columnspan=3, sticky="w")
        texto_tensao_resistente_4 = ttk.Label(tela_C_linha, text=f"τ_Rd1 = {self.tau_Rd1} {unidades["tensão"]}")
        texto_tensao_resistente_4.grid(row=59, column=0, columnspan=3, sticky="w")

        separador_10 = ttk.Separator(tela_C_linha, orient="horizontal")
        separador_10.grid(row=60, column=0, columnspan=3, sticky="ew")


        # verificação
        texto_verificacao_1 = ttk.Label(tela_C_linha, text=f"Verificação", font=fonte_padrao_negrito)
        texto_verificacao_1.grid(row=61, column=0, columnspan=3, sticky="w")

        if self.M_a == 0 and self.M_b == 0:
            texto_verificacao_2 = ttk.Label(tela_C_linha, text=f"τ_Sd1 ≤ τ_Rd1")
            texto_verificacao_2.grid(row=62, column=0, sticky="w")
            texto_verificacao_3 = ttk.Label(tela_C_linha, text=f"{self.tau_Sd1} {unidades["tensão"]} ≤ {self.tau_Rd1} {unidades["tensão"]}")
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
            texto_verificacao_3 = ttk.Label(tela_C_linha, text=f"{self.tau_Sd1A} {unidades["tensão"]} ≤ {self.tau_Rd1} {unidades["tensão"]}")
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
                texto_verificacao_3 = ttk.Label(tela_C_linha, text=f"{self.tau_Sd1B} {unidades["tensão"]} ≤ {self.tau_Rd1} {unidades["tensão"]}")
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
                texto_verificacao_3 = ttk.Label(tela_C_linha, text=f"{self.tau_Sd1B} {unidades["tensão"]} ≤ {self.tau_Rd1} {unidades["tensão"]}")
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
        self.u_0 = arredondar(2 * (self.a_p + self.b_p))
        self.F_Sd = self.gama_f * self.N_k

        texto_superficie_C_2 = ttk.Label(tela_superficie_C, text="Perímetro da superfície crítica C", font=fonte_padrao_negrito)
        texto_superficie_C_2.grid(row=0, column=0, sticky="w")
        texto_superficie_C_3 = ttk.Label(tela_superficie_C, text="u_0 = 2 * (a_p + b_p)")
        texto_superficie_C_3.grid(row=1, column=0, sticky="w")
        texto_superficie_C_4 = ttk.Label(tela_superficie_C, text=f"u_0 = 2 * ({self.a_p} + {self.b_p})")
        texto_superficie_C_4.grid(row=2, column=0, sticky="w")
        texto_superficie_C_5 = ttk.Label(tela_superficie_C, text=f"u_0 = {self.u_0} {unidades["comprimento"]}")
        texto_superficie_C_5.grid(row=3, column=0, sticky="w")

        separador_1 = ttk.Separator(tela_superficie_C, orient="horizontal")
        separador_1.grid(row=4, column=0, columnspan=3, sticky="ew")

        # tensão de cisalhamento atuante
        self.tau_Sd = arredondar(self.F_Sd / (self.u_0 * self.d))

        texto_superficie_C_6 = ttk.Label(tela_superficie_C, text="Tensão de cisalhamento atuante", font=fonte_padrao_negrito)
        texto_superficie_C_6.grid(row=5, column=0, sticky="w")
        texto_superficie_C_7 = ttk.Label(tela_superficie_C, text="τ_Sd = γ_f * N_k / (u_0 * d)")
        texto_superficie_C_7.grid(row=6, column=0, sticky="w")
        texto_superficie_C_8 = ttk.Label(tela_superficie_C, text=f"τ_Sd = {self.gama_f} * {self.N_k} / ({self.u_0} * {self.d})")
        texto_superficie_C_8.grid(row=7, column=0, sticky="w")
        texto_superficie_C_9 = ttk.Label(tela_superficie_C, text=f"τ_Sd = {self.tau_Sd} {unidades["tensão"]}")
        texto_superficie_C_9.grid(row=8, column=0, sticky="w")

        separador_2 = ttk.Separator(tela_superficie_C, orient="horizontal")
        separador_2.grid(row=9, column=0, columnspan=3, sticky="ew")

        # tensão de cisalhamento resistente
        self.tau_Rd2 = arredondar(0.27 * (1 - self.concreto / 250) * self.concreto / (10 * self.gama_c))

        texto_superficie_C_10 = ttk.Label(tela_superficie_C, text="Tensão de cisalhamento resistente", font=fonte_padrao_negrito)
        texto_superficie_C_10.grid(row=10, column=0, sticky="w")
        texto_superficie_C_11 = ttk.Label(tela_superficie_C, text="τ_Rd2 = 0.27 * (1 - f_ck / 250) * f_ck / (10 * γ_c)")
        texto_superficie_C_11.grid(row=11, column=0, sticky="w")
        texto_superficie_C_12 = ttk.Label(tela_superficie_C, text=f"τ_Rd2 = 0.27 * (1 - {self.concreto} / 250) * {self.concreto} / (10 * {self.gama_c})")
        texto_superficie_C_12.grid(row=12, column=0, sticky="w")
        texto_superficie_C_13 = ttk.Label(tela_superficie_C, text=f"τ_Rd2 = {self.tau_Rd2} {unidades["tensão"]}")
        texto_superficie_C_13.grid(row=13, column=0, sticky="w")

        separador_3 = ttk.Separator(tela_superficie_C, orient="horizontal")
        separador_3.grid(row=14, column=0, columnspan=3, sticky="ew")

        texto_superficie_C_14 = ttk.Label(tela_superficie_C, text="Verificação", font=fonte_padrao_negrito)
        texto_superficie_C_14.grid(row=15, column=0, sticky="w")
        texto_superficie_C_14 = ttk.Label(tela_superficie_C, text=f"τ_Sd <= τ_Rd2")
        texto_superficie_C_14.grid(row=16, column=0, sticky="w")
        texto_superficie_C_14 = ttk.Label(tela_superficie_C, text=f"{self.tau_Sd} {unidades["tensão"]} <= {self.tau_Rd2} {unidades["tensão"]}")
        texto_superficie_C_14.grid(row=16, column=0, sticky="w")
        # verificação
        if self.tau_Sd <= self.tau_Rd2:
            texto_superficie_C_14 = ttk.Label(tela_superficie_C, text="OK! Não irá ocorrer o esmagamento do concreto na diagonal comprimida.")
            texto_superficie_C_14.grid(row=17, column=0, columnspan=3, sticky="w")
        else:
            texto_superficie_C_14 = ttk.Label(tela_superficie_C, text="Não OK! Recomenda-se aumentar a seção transversal do pilar.")
            texto_superficie_C_14.grid(row=17, column=0, columnspan=3, sticky="w")

    def forca_cortante(self):
        if self.A < 5*self.d and self.B < 5*self.d or self.tipo_sapata=="rigida":
            return
        # tela força cortante
        tela_forca_cortante = ttk.Labelframe(self.tela_calculo, text=f"Verificação da força cortante", padding=5)
        tela_forca_cortante.pack(expand=True, fill="both")

        #tensão atuante de cálculo do concreto ao cisalhamento
        tela_tensao_atuante = ttk.Frame(tela_forca_cortante)
        tela_tensao_atuante.pack(expand=True, fill="both")
        V_SdA = arredondar(self.gama_f * self.V_Ad)
        V_SdB = arredondar(self.gama_f * self.V_Bd)
        texto_tensao_atuante_1 = ttk.Label(tela_tensao_atuante, text=f"Força cortante", font=fonte_padrao_negrito)
        texto_tensao_atuante_1.grid(row=0, column=0, sticky="w")
        if self.A >= 5*self.d:
            texto_tensao_atuante_2 = ttk.Label(tela_tensao_atuante, text=f"V_SdA = γf * V_Ad")
            texto_tensao_atuante_2.grid(row=1, column=0, sticky="w")
            texto_tensao_atuante_3 = ttk.Label(tela_tensao_atuante, text=f"V_SdA = {self.gama_f} * {self.V_Ad}")
            texto_tensao_atuante_3.grid(row=2, column=0, sticky="w")
            texto_tensao_atuante_4 = ttk.Label(tela_tensao_atuante, text=f"V_SdA = {V_SdA} {unidades["força"]}")
            texto_tensao_atuante_4.grid(row=3, column=0, sticky="w")
        if self.B >= 5*self.d and self.A >= 5*self.d:
            texto_tensao_atuante_5 = ttk.Label(tela_tensao_atuante, text=f"V_SdB = γf * V_Bd")
            texto_tensao_atuante_5.grid(row=1, column=1, sticky="w")
            texto_tensao_atuante_6 = ttk.Label(tela_tensao_atuante, text=f"V_SdB = {self.gama_f} * {self.V_Bd}")
            texto_tensao_atuante_6.grid(row=2, column=1, sticky="w")
            texto_tensao_atuante_7 = ttk.Label(tela_tensao_atuante, text=f"V_SdB = {V_SdB} {unidades["força"]}")
            texto_tensao_atuante_7.grid(row=3, column=1, sticky="w")
        elif self.B >= 5*self.d > self.A:
            texto_tensao_atuante_5 = ttk.Label(tela_tensao_atuante, text=f"V_SdB = γf * V_Bd")
            texto_tensao_atuante_5.grid(row=1, column=0, sticky="w")
            texto_tensao_atuante_6 = ttk.Label(tela_tensao_atuante, text=f"V_SdB = {self.gama_f} * {self.V_Bd}")
            texto_tensao_atuante_6.grid(row=2, column=0, sticky="w")
            texto_tensao_atuante_7 = ttk.Label(tela_tensao_atuante, text=f"V_SdB = {V_SdB} {unidades["força"]}")
            texto_tensao_atuante_7.grid(row=3, column=0, sticky="w")

        separador_0 = ttk.Separator(tela_forca_cortante, orient="horizontal")
        separador_0.pack(expand=True, fill="x")

        #tensão resistente de cálculo do concreto ao cisalhamento
        tela_tensao_resist = ttk.Frame(tela_forca_cortante)
        tela_tensao_resist.pack(expand=True, fill="both")
        tau_Rd = arredondar(0.25 * self.f_ctd)
        texto_tensao_resist_1 = ttk.Label(tela_tensao_resist, text=f"Tensão resistente de cálculo", font=fonte_padrao_negrito)
        texto_tensao_resist_1.grid(row=0, column=0, sticky="w")
        texto_tensao_resist_2 = ttk.Label(tela_tensao_resist, text=f"τ_Rd = 0.25 * f_ctd")
        texto_tensao_resist_2.grid(row=1, column=0, sticky="w")
        texto_tensao_resist_3 = ttk.Label(tela_tensao_resist, text=f"τ_Rd = 0.25 * {self.f_ctd}")
        texto_tensao_resist_3.grid(row=2, column=0, sticky="w")
        texto_tensao_resist_4 = ttk.Label(tela_tensao_resist, text=f"τ_Rd = {tau_Rd} {unidades["tensão"]}")
        texto_tensao_resist_4.grid(row=3, column=0, sticky="w")

        separador_1 = ttk.Separator(tela_forca_cortante, orient="horizontal")
        separador_1.pack(expand=True, fill="x")

        #coeficiente k
        tela_coef_k = ttk.Frame(tela_forca_cortante)
        tela_coef_k.pack(expand=True, fill="both")
        if unidades["comprimento"] == "m":
            k = 1.6 - self.d
            k = - k if k < 0 else k
            k = 1 if k < 1 else k
        if unidades["comprimento"] == "cm":
            k = 1.6 - self.d/100
            k = - k if k < 0 else k
            k = 1 if k < 1 else k
        if unidades["comprimento"] == "mm":
            k = 1.6 - self.d/1000
            k = - k if k < 0 else k
            k = 1 if k < 1 else k
        texto_coef_k_1 = ttk.Label(tela_coef_k, text=f"Coeficiente k", font=fonte_padrao_negrito)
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
        rho_1A = max(arredondar(self.barras_A * area_bitola / (100 * self.d)),0.02)
        rho_1B = max(arredondar(self.barras_B * area_bitola / (100 * self.d)),0.02)
        texto_armadura_taxa_0 = ttk.Label(tela_armadura_taxa, text="Taxa de armadura", font=fonte_padrao_negrito)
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
        texto_tensao_i_1 = ttk.Label(tela_tensao_i, text=f"Tensão inicial no concreto", font=fonte_padrao_negrito)
        texto_tensao_i_1.grid(row=0, column=0, sticky="w")
        texto_tensao_i_2 = ttk.Label(tela_tensao_i, text=f"N_Sd = 0 ⇒ σ_cp = 0")
        texto_tensao_i_2.grid(row=1, column=0, sticky="w")

        separador_4 = ttk.Separator(tela_forca_cortante, orient="horizontal")
        separador_4.pack(expand=True, fill="x")

        #Resistência de projeto ao cisalhamento
        tela_resist = ttk.Frame(tela_forca_cortante)
        tela_resist.pack(expand=True, fill="both")
        V_rd1A = arredondar((tau_Rd * k *(1.2 + 40 * rho_1A) + 0.15 * 0) * 100 * self.d)
        V_rd1B = arredondar((tau_Rd * k *(1.2 + 40 * rho_1B) + 0.15 * 0) * 100 * self.d)
        texto_resist_1 = ttk.Label(tela_resist, text=f"Resistência de projeto ao cisalhamento", font=fonte_padrao_negrito)
        texto_resist_1.grid(row=0, column=0, sticky="w")
        if self.A >= 5*self.d:
            texto_resist_2 = ttk.Label(tela_resist, text=f"V_Rd1A = [τ_Rd * k *(1.2 + 40 * ρ_1A) + 0.15 * σ_cp] * b_w * d")
            texto_resist_2.grid(row=1, column=0, sticky="w")
            texto_resist_3 = ttk.Label(tela_resist, text=f"V_Rd1A = [{tau_Rd} * {k} *(1.2 + 40 * {rho_1A}) + 0.15 * 0] * 100 * {self.d}")
            texto_resist_3.grid(row=2, column=0, sticky="w")
            texto_resist_4 = ttk.Label(tela_resist, text=f"V_Rd1A = {V_rd1A} {unidades["força"]}")
            texto_resist_4.grid(row=3, column=0, sticky="w")
        if self.B >= 5*self.d and self.A >= 5*self.d:
            texto_resist_5 = ttk.Label(tela_resist, text=f"V_Rd1B = [τ_Rd * k *(1.2 + 40 * ρ_1B) + 0.15 * σ_cp] * b_w * d")
            texto_resist_5.grid(row=1, column=1, sticky="w")
            texto_resist_6 = ttk.Label(tela_resist, text=f"V_Rd1B = [{tau_Rd} * {k} *(1.2 + 40 * {rho_1B}) + 0.15 * 0] * 100 * {self.d}")
            texto_resist_6.grid(row=2, column=1, sticky="w")
            texto_resist_7 = ttk.Label(tela_resist, text=f"V_Rd1B = {V_rd1B} {unidades["força"]}")
            texto_resist_7.grid(row=3, column=1, sticky="w")
        elif self.B >= 5*self.d > self.A:
            texto_resist_5 = ttk.Label(tela_resist, text=f"V_Rd1B = [τ_Rd * k *(1.2 + 40 * ρ_1B) + 0.15 * σ_cp] * b_w * d")
            texto_resist_5.grid(row=1, column=0, sticky="w")
            texto_resist_6 = ttk.Label(tela_resist, text=f"V_Rd1B = [{tau_Rd} * {k} *(1.2 + 40 * {rho_1B}) + 0.15 * 0] * 100 * {self.d}")
            texto_resist_6.grid(row=2, column=0, sticky="w")
            texto_resist_7 = ttk.Label(tela_resist, text=f"V_Rd1B = {V_rd1B} {unidades["força"]}")
            texto_resist_7.grid(row=3, column=0, sticky="w")

        separador_5 = ttk.Separator(tela_forca_cortante, orient="horizontal")
        separador_5.pack(expand=True, fill="x")

        #Verificação da dispensa da armadura de cisalhamento
        tela_verif = ttk.Frame(tela_forca_cortante)
        tela_verif.pack(expand=True, fill="both")
        texto_verif_1 = ttk.Label(tela_verif, text=f"Verificação", font=fonte_padrao_negrito)
        texto_verif_1.grid(row=0, column=0, sticky="w")
        if self.A >= 5*self.d:
            texto_verif_2 = ttk.Label(tela_verif, text=f"V_Ad ≤ V_Rd1A")
            texto_verif_2.grid(row=1, column=0, sticky="w")
            texto_verif_3 = ttk.Label(tela_verif, text=f"{self.V_Ad} {unidades["força"]} ≤ {V_rd1B} {unidades["força"]}")
            texto_verif_3.grid(row=2, column=0, sticky="w")
        if self.B >= 5*self.d and self.A >= 5*self.d:
            texto_verif_4 = ttk.Label(tela_verif, text=f"V_Bd ≤ V_Rd1B")
            texto_verif_4.grid(row=1, column=1, sticky="w")
            texto_verif_5 = ttk.Label(tela_verif, text=f"{self.V_Bd} {unidades["força"]} ≤ {V_rd1B} {unidades["força"]}")
            texto_verif_5.grid(row=2, column=1, sticky="w")
        elif self.B >= 5*self.d > self.A:
            texto_verif_4 = ttk.Label(tela_verif, text=f"V_Bd ≤ V_Rd1B")
            texto_verif_4.grid(row=1, column=0, sticky="w")
            texto_verif_5 = ttk.Label(tela_verif, text=f"{self.V_Bd} {unidades["força"]} ≤ {V_rd1B} {unidades["força"]}")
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
        return arredondar(max(bitola * self.f_yd * 10 / (4 * f_bd), 25 * bitola)/10)

    def fendilhamento(self):
        # tela fendilhamento
        tela_fendilhamento = ttk.Labelframe(self.tela_calculo, text="Verificação do fendilhamento", padding=5)
        tela_fendilhamento.pack(expand=True, fill="both")
        tela_fendilhamento.columnconfigure(2, weight=1)

        if self.M_a == 0 and self.M_b == 0:
            tensao_max = self.p_d
        elif self.M_a != 0 or self.M_b != 0:
            tensao_max = self.sigma1
        #força de fendilhamento
        N_sd = arredondar(self.gama_f * self.S_sap * tensao_max)

        texto_normal_1 = ttk.Label(tela_fendilhamento, text="Força de fendilhamento", font=fonte_padrao_negrito)
        texto_normal_1.grid(row=0, column=0, columnspan=3, sticky="w")
        texto_normal_2 = ttk.Label(tela_fendilhamento, text="N_sd = γf * S_sap * σ_max")
        texto_normal_2.grid(row=1, column=0, sticky="w")
        texto_normal_3 = ttk.Label(tela_fendilhamento, text=f"N_sd = {self.gama_f} * {self.S_sap} * {tensao_max}")
        texto_normal_3.grid(row=2, column=0, sticky="w")
        texto_normal_4 = ttk.Label(tela_fendilhamento, text=f"N_sd = {N_sd} * {unidades["força"]}")
        texto_normal_4.grid(row=3, column=0, sticky="w")

        texto_separacao_1 = ttk.Separator(tela_fendilhamento, orient="horizontal")
        texto_separacao_1.grid(row=4, columnspan=3, sticky="ew")

        #força resistente
        F_rd = self.a_p * self.b_p * self.f_cd * ((self.S_sap / (self.a_p * self.b_p))**0.5)
        F_rd = F_rd if F_rd <= 3.3 * self.f_cd * self.a_p * self.b_p else 3.3 * self.f_cd * self.a_p * self.b_p
        F_rd = arredondar(F_rd)

        texto_forca_1 = ttk.Label(tela_fendilhamento, text="Força resistente de fendilhamento", font=fonte_padrao_negrito)
        texto_forca_1.grid(row=5, column=0, columnspan=3, sticky="w")
        texto_forca_2 = ttk.Label(tela_fendilhamento, text="F_rd = a_p * b_p * f_cd * (S_sap / (a_p * b_p)) ^ 5 ≤ 3.3 * f_cd * a_p * b_p")
        texto_forca_2.grid(row=6, column=0, sticky="w")
        texto_forca_3 = ttk.Label(tela_fendilhamento, text=f"F_rd = {self.a_p} * {self.b_p} * {self.f_cd} * ({self.S_sap} / ({self.a_p} * {self.b_p})) ^ 5 ≤ 3.3 * {self.f_cd} * {self.a_p} * {self.b_p}")
        texto_forca_3.grid(row=7, column=0, sticky="w")
        texto_forca_4 = ttk.Label(tela_fendilhamento, text=f"F_rd = {arredondar(self.a_p * self.b_p * self.f_cd * ((self.S_sap / (self.a_p * self.b_p))**0.5))} ≤ {arredondar(3.3 * self.f_cd * self.a_p * self.b_p)}")
        texto_forca_4.grid(row=8, column=0, sticky="w")
        texto_forca_5 = ttk.Label(tela_fendilhamento, text=f"F_rd = {F_rd}")
        texto_forca_5.grid(row=9, column=0, sticky="w")

        texto_separacao_2 = ttk.Separator(tela_fendilhamento, orient="horizontal")
        texto_separacao_2.grid(row=10, columnspan=3, sticky="ew")

        texto_verificacao_1 = ttk.Label(tela_fendilhamento, text="Verificação", font=fonte_padrao_negrito)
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
        tela_tombamento = ttk.Labelframe(self.tela_calculo, text="Verificação do tombamento", padding=5)
        tela_tombamento.pack(expand=True, fill="both")
        tela_tombamento.columnconfigure(2, weight=1)

        # momento de tombamento
        self.M_tomb1 = self.M_a
        self.M_tomb2 = self.M_b

        texto_tombamento_1 = ttk.Label(tela_tombamento, text="Momento de tombamento", font=fonte_padrao_negrito)
        texto_tombamento_1.grid(row=0, column=0, columnspan=3, sticky="w")
        texto_tombamento_2 = ttk.Label(tela_tombamento, text=f"M_tombA = {self.M_a}")
        texto_tombamento_2.grid(row=1, column=0, sticky="w")
        texto_tombamento_3 = ttk.Label(tela_tombamento, text=f"M_tombB = {self.M_b}")
        texto_tombamento_3.grid(row=1, column=1, sticky="w")

        texto_separador_1 = ttk.Separator(tela_tombamento, orient="horizontal")
        texto_separador_1.grid(row=2, columnspan=3, sticky="ew")

        # momento estabilizador
        self.M_estab1 = arredondar((self.N_k * self.k_maj) * self.A / 2)
        self.M_estab2 = arredondar((self.N_k * self.k_maj) * self.B / 2)

        texto_estabilizador_1 = ttk.Label(tela_tombamento, text="Momento estabilizador", font=fonte_padrao_negrito)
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

        texto_verificacao_1 = ttk.Label(tela_tombamento, text="Verificação", font=fonte_padrao_negrito)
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
        tela_escorregamento = ttk.Labelframe(self.tela_calculo, text="Verificação do escorregamento", padding=5)
        tela_escorregamento.pack(expand=True, fill="both")
        tela_escorregamento.columnconfigure(0, weight=1)

        texto_normal_1 = ttk.Label(tela_escorregamento, text="A verificação não é realizada por não possuir dados do solo.")
        texto_normal_1.grid(row=0, column=0, sticky="w")

    def interface(self, contador):
        global gama_c, gama_f, gama_s, k_maj, R, bitola_sapata, aumentar_altura, aumentar_base

        def define_tela_calculo():
            self.container = ttk.Frame(self.tela_conteudo)
            self.container.pack(expand=True, fill="both")

            frame_1 = ttk.Labelframe(self.container, text="Dimensionamento da Sapata Isolada")
            frame_1.pack(expand=True, fill="both")

            canvas = tk.Canvas(frame_1)
            canvas.pack(side="left", expand=True, fill="both")

            barra_rolagem_vertical = ttk.Scrollbar(frame_1, command=canvas.yview)
            barra_rolagem_vertical.pack(side="right", fill="y")
            canvas.config(yscrollcommand=barra_rolagem_vertical.set)

            barra_rolagem_horizontal = ttk.Scrollbar(self.container, orient="horizontal", command=canvas.xview)
            barra_rolagem_horizontal.pack(side="bottom", fill="x")
            canvas.config(xscrollcommand=barra_rolagem_horizontal.set)

            self.tela_calculo = ttk.Frame(canvas)
            canvas.create_window((0, 0), window=self.tela_calculo, anchor="nw")

            canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1 * (e.delta / 120)), "units"))
            canvas.bind_all("<Shift-MouseWheel>", lambda e: canvas.xview_scroll(int(-1 * (e.delta / 120)), "units"))

            def atualizar_barra_rolagem(event):
                canvas.configure(scrollregion=canvas.bbox("all"))

            self.tela_calculo.bind("<Configure>", atualizar_barra_rolagem)

        def aplicar_alteração_dados():
            for widget in self.tela_conteudo.winfo_children():
                widget.destroy()

            definir_dados(self.root, self.dados)
            #recria as telas

        def voltar():
            global contador
            contador = 0
            self.tela_dados.destroy()
            self.tela_conteudo.destroy()
            Informacoes.Informacoes(self.root, self.dados)

        def chama_funcoes():
            global contador
            if contador == 0:
                info_lateral()
                acoes()
                contador += 1
            define_tela_calculo()

            if self.tipo_sapata == "rigida":
                #para sapata centrada
                if self.M_a == 0 and self.M_b == 0:
                    self.base()
                    self.altura()
                    self.momentos_internos()
                    self.armadura()
                    self.diagonal_comprimida()
                    self.tombamento()
                    self.escorregamento()
                #para sapata com dois momentos
                elif self.M_a != 0 and self.M_b != 0:
                    self.base()
                    self.tensoes_na_base()
                    self.altura()
                    self.momentos_internos_2_excentricidade()
                    self.armadura()
                    self.diagonal_comprimida()
                    self.tombamento()
                    self.escorregamento()
                #para sapata com um momento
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

            elif self.tipo_sapata == "flexivel":
                #para sapata centrada
                if self.M_a == 0 and self.M_b == 0:
                    self.base()
                    self.altura()
                    self.momentos_internos()
                    self.armadura()
                    self.forca_cortante()
                    self.diagonal_comprimida()
                    self.tombamento()
                    self.escorregamento()
                #para sapata com dois momentos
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
                #para sapata com um momento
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

        # Valida se o número é um número
        def validar_numero(texto):
            # Permite apenas números inteiros e decimais
            if " " in texto:  # Bloqueia espaços
                return False
            if texto == "" or texto == "-":  # Permite campo vazio ou simbolo de negativo
                return True
            try:
                float(texto)  # Testa se pode ser convertido para float
                return True
            except ValueError:
                return False
        validar = self.root.register(validar_numero)

        def info_lateral():
            global gama_c, gama_f, gama_s, k_maj, bitola_sapata, aumentar_altura, aumentar_base
            global texto_coef_c_2, texto_coef_f_2, texto_coef_s_2, texto_outros_k_maj_2, texto_outros_R_2, texto_outros_bitola_armadura_2, texto_outros_aumentar_altura_2, texto_outros_aumentar_base_2

            #dados na barra lateral (informações)
            self.tela_parametros = ttk.Labelframe(self.tela_dados, text="Parâmetros", padding=5)
            self.tela_parametros.pack(expand=True, fill="both", anchor="n")

            # coeficientes
            if True:
                self.tela_coeficientes = ttk.Labelframe(self.tela_parametros, text="Coeficientes", padding=5)
                self.tela_coeficientes.pack(expand=True, fill="both", anchor="n")

                texto_coef_c_1 = ttk.Label(self.tela_coeficientes, text="Coeficiente c:", font=fonte_padrao_negrito)
                texto_coef_c_1.grid(row=0, column=0, sticky="w")
                texto_coef_c_2 = ttk.Entry(self.tela_coeficientes, textvariable=gama_c, validate="key", validatecommand=(validar, "%P"), width=5)
                texto_coef_c_2.grid(row=0, column=1, sticky="w")

                texto_coef_f_1 = ttk.Label(self.tela_coeficientes, text="Coeficiente f:", font=fonte_padrao_negrito)
                texto_coef_f_1.grid(row=1, column=0, sticky="w")
                texto_coef_f_2 = ttk.Entry(self.tela_coeficientes, textvariable=gama_f, validate="key", validatecommand=(validar, "%P"), width=5)
                texto_coef_f_2.grid(row=1, column=1, sticky="w")

                texto_coef_s_1 = ttk.Label(self.tela_coeficientes, text="Coeficiente s:", font=fonte_padrao_negrito)
                texto_coef_s_1.grid(row=2, column=0, sticky="w")
                texto_coef_s_2 = ttk.Entry(self.tela_coeficientes, textvariable=gama_s, validate="key", validatecommand=(validar, "%P"), width=5)
                texto_coef_s_2.grid(row=2, column=1, sticky="w")

                texto_outros_k_maj_1 = ttk.Label(self.tela_coeficientes, text="Coeficiente k_maj:", font=fonte_padrao_negrito)
                texto_outros_k_maj_1.grid(row=3, column=0, sticky="w")
                texto_outros_k_maj_2 = ttk.Entry(self.tela_coeficientes, textvariable=k_maj, validate="key", validatecommand=(validar, "%P"), width=5)
                texto_outros_k_maj_2.grid(row=3, column=1, sticky="w")

            #Outros
            if True:
                self.tela_outros = ttk.Labelframe(self.tela_parametros, text="Outros", padding=5)
                self.tela_outros.pack(expand=True, fill="both", anchor="n")

                texto_outros_bitola_armadura_1 = ttk.Label(self.tela_outros, text="Bitola da armadura de flexão [mm]:", font=fonte_padrao_negrito)
                texto_outros_bitola_armadura_1.grid(row=0, column=0, sticky="w")
                texto_outros_bitola_armadura_2 = ttk.Entry(self.tela_outros, textvariable=bitola_sapata, validate="key", validatecommand=(validar, "%P"), width=5)
                texto_outros_bitola_armadura_2.grid(row=0, column=1, sticky="w")

                texto_outros_aumentar_altura_1 = ttk.Label(self.tela_outros, text="Aumentar altura em [cm]:", font=fonte_padrao_negrito)
                texto_outros_aumentar_altura_1.grid(row=1, column=0, sticky="w")
                texto_outros_aumentar_altura_2 = ttk.Entry(self.tela_outros, textvariable=aumentar_altura, validate="key", validatecommand=(validar, "%P"), width=5)
                texto_outros_aumentar_altura_2.grid(row=1, column=1, sticky="w")

                texto_outros_aumentar_base_1 = ttk.Label(self.tela_outros, text="Aumentar menor lado (B) em [cm]:", font=fonte_padrao_negrito)
                texto_outros_aumentar_base_1.grid(row=2, column=0, sticky="w")
                texto_outros_aumentar_base_2 = ttk.Entry(self.tela_outros, textvariable=aumentar_base, validate="key", validatecommand=(validar, "%P"), width=5)
                texto_outros_aumentar_base_2.grid(row=2, column=1, sticky="w")

            botão_aplicar_alteracao = ttk.Button(self.tela_parametros, text="Aplicar alterações", command=lambda: aplicar_alteração_dados())
            botão_aplicar_alteracao.pack(expand=True, fill="x", anchor="s")

        def acoes():
            # Botões de ação
            botao_avancar = ttk.Button(self.tela_acoes, text="Avançar", state="disabled")
            botao_avancar.place(anchor="center", relx=.75, rely=.5, width=70)

            botao_voltar = ttk.Button(self.tela_acoes, text="Voltar", command=lambda: voltar())
            botao_voltar.place(anchor="center", relx=.25, rely=.5, width=70)

        chama_funcoes()

    def definir_fontes(self):
        global fonte_padrao_negrito
        # Define fonte
        fonte_padrao_negrito = Estilo.fonte_padrao_negrito

