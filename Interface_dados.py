# geral
import tkinter
from tkinter import ttk, messagebox

import _tkinter

# arquivos do programa
import Sistema_validacao, Sistema_barra_rolagem


class Coleta_de_dados:
    def __init__(self, root: tkinter.Tk, aba_notebook: tkinter.ttk.Frame, traducao, dados: dict, indice_aba,
                 classe_notebook) -> None:

        # geral
        self.tela_dados = None
        self.tela_lateral_scroll = None
        self.quadro_acoes = None
        self.botao_calcular = None

        # widgets do desenho
        self.tela_dados_desenho = None
        self.desenho = None

        # region widgets do pilar
        self.doublevar_entrada_pilar_x = None
        self.stringvar_caixa_selecao_pilar_x = None
        self.doublevar_entrada_pilar_y = None
        self.stringvar_caixa_selecao_pilar_y = None
        self.stringvar_caixa_selecao_pilar_bitola = None

        self.tela_dados_pilar = None
        self.texto_titulo_pilar_x = None
        self.entrada_pilar_x = None
        self.caixa_selecao_pilar_x = None
        self.texto_titulo_pilar_y = None
        self.entrada_pilar_y = None
        self.caixa_selecao_pilar_y = None
        self.texto_titulo_pilar_bitola = None
        self.caixa_selecao_pilar_bitola = None
        # endregion

        # region widgets das cargas
        self.tela_dados_cargas = None
        self.texto_titulo_cargas_normal = None
        self.botao_radial_cargas_normal_divididas = None
        self.texto_cargas_normal_divididas = None
        self.entrada_cargas_normal_divididas_per = None
        self.caixa_selecao_cargas_normal_divididas_per = None
        self.entrada_cargas_normal_divididas_var = None
        self.caixa_selecao_cargas_normal_divididas_var = None
        self.botao_radial_cargas_normal_unica = None
        self.entrada_cargas_normal_unica = None
        self.caixa_selecao_cargas_normal_unica = None
        self.texto_titulo_cargas_momento_x = None
        self.entrada_cargas_momento_x = None
        self.caixa_selecao_cargas_momento_x = None
        self.texto_titulo_cargas_momento_y = None
        self.entrada_cargas_momento_y = None
        self.caixa_selecao_cargas_momento_y = None

        self.intvar_cargas_normal = None
        self.doublevar_entrada_cargas_normal_divididas_per = None
        self.stringvar_caixa_selecao_cargas_normal_divididas_per = None
        self.doublevar_entrada_cargas_normal_divididas_var = None
        self.stringvar_caixa_selecao_cargas_normal_divididas_var = None
        self.doublevar_entrada_cargas_normal_unica = None
        self.stringvar_caixa_selecao_cargas_normal_unica = None
        self.doublevar_entrada_cargas_momento_x = None
        self.stringvar_caixa_selecao_cargas_momento_x = None
        self.doublevar_entrada_cargas_momento_y = None
        self.stringvar_caixa_selecao_cargas_momento_y = None
        # endregion

        # region widgets dos materiais
        self.tela_dados_material = None
        self.texto_titulo_material_concreto = None
        self.caixa_selecao_material_concreto = None
        self.texto_titulo_material_aco = None
        self.caixa_selecao_material_aco = None
        self.texto_titulo_material_solo = None
        self.entrada_material_solo = None
        self.caixa_selecao_material_solo = None

        self.stringvar_caixa_selecao_material_concreto = None
        self.stringvar_caixa_selecao_material_aco = None
        self.stringvar_entrada_material_solo = None
        self.stringvar_caixa_selecao_material_solo = None
        # endregion

        # region widgets dos outros
        self.tela_dados_outros = None
        self.texto_titulo_outros_cobrimento = None
        self.entrada_outros_cobrimento = None
        self.caixa_selecao_outros_cobrimento = None
        self.texto_titulo_outros_colarinho = None
        self.entrada_outros_colarinho = None
        self.caixa_selecao_outros_colarinho = None
        self.texto_titulo_outros_balanco = None
        self.lista_outros_balanco = None
        self.caixa_selecao_outros_balanco = None
        self.texto_titulo_outros_balanco_razao = None
        self.entrada_outros_balanco_razao = None

        self.doublevar_entrada_outros_cobrimento = None
        self.stringvar_caixa_selecao_outros_cobrimento = None
        self.doublevar_entrada_outros_colarinho = None
        self.stringvar_caixa_selecao_outros_colarinho = None
        self.stringvar_caixa_selecao_outros_balanco = None
        self.doublevar_entrada_outros_balanco_razao = None
        # endregion

        # inicialização
        self.root = root
        self.aba_notebook = aba_notebook
        self.dados = dados
        self.indice_aba = indice_aba
        self.classe_notebook = classe_notebook
        self.texto_para_validar = self.root.register(Sistema_validacao.validar_texto)
        self.numero_para_validar = self.root.register(Sistema_validacao.validar_numero)
        self.tradutor = traducao
        self.tradutor.registrar(self.atualizar_texto)
        self.tela_de_dados()
        self.atualizar_texto()
        self.carregar_dados()


    def atualizar_texto(self) -> None:
        traduzir = self.tradutor.traduzir  # .configure(text=traduzir("tela_dados."))

        self.tela_dados.configure(text=traduzir("tela_dados.titulo_tela_dados"))
        self.botao_calcular.configure(text=traduzir("tela_dados.calcular"))

        # widgets do pilar
        self.tela_dados_pilar.configure(text=traduzir("tela_dados.pilar"))
        self.texto_titulo_pilar_x.configure(text=traduzir("tela_dados.pilar_x"))
        self.texto_titulo_pilar_y.configure(text=traduzir("tela_dados.pilar_y"))
        self.texto_titulo_pilar_bitola.configure(text=traduzir("tela_dados.pilar_bitola"))

        # widgets das cargas
        self.tela_dados_cargas.configure(text=traduzir("tela_dados.cargas"))
        self.texto_titulo_cargas_normal.configure(text=traduzir("tela_dados.carga_normal"))
        self.botao_radial_cargas_normal_divididas.configure(text=traduzir("tela_dados.carga_normal_dividida_per"))
        self.texto_cargas_normal_divididas.configure(text=traduzir("tela_dados.carga_normal_dividida_var"))
        self.botao_radial_cargas_normal_unica.configure(text=traduzir("tela_dados.carga_normal_total"))
        self.texto_titulo_cargas_momento_x.configure(text=traduzir("tela_dados.carga_momento_x"))
        self.texto_titulo_cargas_momento_y.configure(text=traduzir("tela_dados.carga_momento_y"))

        # widgets dos materiais
        self.tela_dados_material.configure(text=traduzir("tela_dados.material"))
        self.texto_titulo_material_concreto.configure(text=traduzir("tela_dados.material_concreto"))
        self.texto_titulo_material_aco.configure(text=traduzir("tela_dados.material_aco"))
        self.texto_titulo_material_solo.configure(text=traduzir("tela_dados.material_solo"))

        # widgets dos outros
        self.tela_dados_outros.configure(text=traduzir("tela_dados.outros"))
        self.texto_titulo_outros_cobrimento.configure(text=traduzir("tela_dados.outros_cobrimento"))
        # self.texto_titulo_outros_colarinho.configure(text=traduzir("tela_dados.outros_colarinho"))
        self.texto_titulo_outros_balanco.configure(text=traduzir("tela_dados.outros_balanco"))
        self.lista_outros_balanco = [traduzir("tela_dados.outros_lista_balanco_igual"),
                                     traduzir("tela_dados.outros_lista_balanco_diferente")]
        self.caixa_selecao_outros_balanco["values"] = self.lista_outros_balanco
        self.caixa_selecao_outros_balanco.current(0)
        self.texto_titulo_outros_balanco_razao.configure(text=traduzir("tela_dados.outros_balanco_razao"))


    def tela_de_dados(self) -> None:
        # lista de unidades
        unidade_comprimento = ('m', 'cm', 'mm')
        unidade_carga = ('N', 'kN')
        unidade_momento = ('N.m', 'kN.m', 'kN.cm')
        unidade_tensao = ('MPa', 'kN/cm²', 'kgf/cm²')
        unidade_bitola = ('cm', 'mm')
        resistencia_concreto = ('C20', 'C25', 'C30', 'C35', 'C40', 'C45')
        resistencia_aco = ('CA-50', 'CA-60')

        # region define a tela e os widgets de ações
        self.tela_dados = ttk.LabelFrame(self.aba_notebook, padding=5)
        self.tela_dados.pack(expand=True, fill="both", side="top", anchor="n")
        self.tela_lateral_scroll = Sistema_barra_rolagem.ScrollFrame(self.tela_dados)
        self.tela_lateral_scroll.pack(fill="both", expand=True)

        self.quadro_acoes = tkinter.ttk.Frame(self.tela_dados, relief="groove", borderwidth=1, padding=5)
        self.quadro_acoes.pack(expand=False, fill='both', side='bottom', anchor="center", ipady=40)
        self.botao_calcular = tkinter.ttk.Button(self.quadro_acoes,
                                                 command=lambda: self.classe_notebook.criar_resultados(self.indice_aba))
        self.botao_calcular.place(anchor="center", relx=.5, rely=.5, relwidth=0.75)
        # endregion


        # region define a tela de dados - Desenho
        self.tela_dados_desenho = ttk.Frame(self.tela_lateral_scroll.inner, padding=5)
        self.tela_dados_desenho.pack(expand=True, fill="both", anchor="n", pady=25)

        # dimensões da sapata
        A = 250  # largura sapata
        B = 187.5  # altura sapata
        a = 100  # largura pilar
        b = 75  # altura pilar
        x0 = 80 + A / 2
        y0 = 40
        cx = x0 + A / 2
        cy = y0 + B / 2
        px0 = cx - a / 2
        py0 = cy - b / 2
        px1 = cx + a / 2
        py1 = cy + b / 2
        espessura_estrutura = 1
        espessura_barras = 3

        self.desenho = tkinter.Canvas(self.tela_dados_desenho, width=x0 * 2, height=cy * 2 - 20, highlightthickness=0)
        self.desenho.pack(expand=True, fill="both", anchor="n")

        # sapata
        self.desenho.create_rectangle(x0, y0, x0 + A, y0 + B, width=espessura_estrutura, outline="#222")
        # pilar
        self.desenho.create_rectangle(px0, py0, px1, py1, width=espessura_estrutura, fill="#d9d9d9", outline="#000")
        # diagonais
        self.desenho.create_line(x0, y0, px0, py0, width=espessura_estrutura)
        self.desenho.create_line(x0, y0 + B, px0, py1, width=espessura_estrutura)
        self.desenho.create_line(x0 + A, y0, px1, py0, width=espessura_estrutura)
        self.desenho.create_line(x0 + A, y0 + B, px1, py1, width=espessura_estrutura)


        # seguimento tracejado
        Ay = y0 - 20
        Ax = x0 + A
        Bx = x0 - 20
        By = y0 + B
        ay = py1 + 20
        bx = px1 + 20

        # A
        self.desenho.create_line(x0, Ay, Ax, Ay, arrow="both")
        self.desenho.create_text(cx, Ay, anchor="s", text="A")
        self.desenho.create_line(x0, y0, x0, Ay, dash=1)
        self.desenho.create_line(Ax, y0, Ax, Ay, dash=1)
        # B
        self.desenho.create_line(Bx, y0, Bx, By, arrow="both")
        self.desenho.create_text(Bx, cy, anchor="s", text="B", angle=90)
        self.desenho.create_line(x0, y0, Bx, y0, dash=1)
        self.desenho.create_line(x0, By, Bx, By, dash=1)
        # a
        self.desenho.create_line(px0, ay, px1, ay, arrow="both")
        self.desenho.create_text(cx, ay, anchor="n", text="a_p")
        self.desenho.create_line(px0, py1, px0, ay, dash=1)
        self.desenho.create_line(px1, py1, px1, ay, dash=1)
        # b
        self.desenho.create_line(bx, py0, bx, py1, arrow="both")
        self.desenho.create_text(bx, cy, anchor="n", text="b_p", angle=90)
        self.desenho.create_line(px0, py0, bx, py0, dash=1)
        self.desenho.create_line(px1, py1, bx, py1, dash=1)
        # Ma
        self.desenho.create_line(cx, cy + 30, cx, cy - 30, arrow="last", width=espessura_barras, fill="blue")
        self.desenho.create_text(cx + 5, cy - 30, anchor="w", text="M_a", fill="blue", font=("Segoe UI", 10, "bold"))
        # Mb
        self.desenho.create_line(cx - 30, cy, cx + 30, cy, arrow="last", width=espessura_barras, fill="red")
        self.desenho.create_text(cx + 30, cy + 5, anchor="n", text="M_b", fill="red", font=("Segoe UI", 10, "bold"))
        # N
        self.desenho.create_oval(cx, cy, cx, cy, width=espessura_barras * 2, fill="black")
        self.desenho.create_text(cx - 5, cy + 5, anchor="ne", text="N", font=("Segoe UI", 10, "bold"))
        # endregion


        # region define a tela de dados - Pilar
        self.tela_dados_pilar = ttk.LabelFrame(self.tela_lateral_scroll.inner, padding=5)
        self.tela_dados_pilar.pack(expand=True, fill="both", anchor="n")

        # configuração das colunas
        self.tela_dados_pilar.columnconfigure(0, weight=1)
        self.tela_dados_pilar.columnconfigure(1, weight=0)
        self.tela_dados_pilar.columnconfigure(2, weight=0)
        padx = 5
        pady = 3
        width = 15

        # variáveis
        self.doublevar_entrada_pilar_x = tkinter.DoubleVar()
        self.stringvar_caixa_selecao_pilar_x = tkinter.StringVar()
        self.doublevar_entrada_pilar_y = tkinter.DoubleVar()
        self.stringvar_caixa_selecao_pilar_y = tkinter.StringVar()
        self.stringvar_caixa_selecao_pilar_bitola = tkinter.StringVar()

        # pilar em x
        self.texto_titulo_pilar_x = ttk.Label(self.tela_dados_pilar)
        self.texto_titulo_pilar_x.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
        self.entrada_pilar_x = ttk.Entry(self.tela_dados_pilar, textvariable=self.doublevar_entrada_pilar_x,
                                         validate="key", validatecommand=(self.numero_para_validar, "%P"),
                                         width=width)
        self.entrada_pilar_x.grid(column=1, row=0, padx=padx, pady=pady)
        self.caixa_selecao_pilar_x = ttk.Combobox(self.tela_dados_pilar,
                                                  textvariable=self.stringvar_caixa_selecao_pilar_x,
                                                  values=unidade_comprimento, state="readonly", width=8)
        self.caixa_selecao_pilar_x.grid(column=2, row=0, padx=padx, pady=pady, sticky="w")
        self.caixa_selecao_pilar_x.current(1)

        # pilar em y
        self.texto_titulo_pilar_y = ttk.Label(self.tela_dados_pilar)
        self.texto_titulo_pilar_y.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)
        self.entrada_pilar_y = ttk.Entry(self.tela_dados_pilar, textvariable=self.doublevar_entrada_pilar_y,
                                         validate="key", validatecommand=(self.numero_para_validar, "%P"),
                                         width=width)
        self.entrada_pilar_y.grid(column=1, row=1, padx=padx, pady=pady)
        self.caixa_selecao_pilar_y = ttk.Combobox(self.tela_dados_pilar,
                                                  textvariable=self.stringvar_caixa_selecao_pilar_y,
                                                  values=unidade_comprimento, state="readonly", width=8)
        self.caixa_selecao_pilar_y.grid(column=2, row=1, padx=padx, pady=pady, sticky="w")
        self.caixa_selecao_pilar_y.current(1)

        # bitola
        self.texto_titulo_pilar_bitola = ttk.Label(self.tela_dados_pilar)
        self.texto_titulo_pilar_bitola.grid(column=0, row=2, sticky="w", padx=padx, pady=pady)
        lista_tamanhos_bitola: list = [6.3, 8.0, 10.0, 12.5, 16.0, 20.0, 25.0, 32.0, 40.0]
        self.caixa_selecao_pilar_bitola = ttk.Combobox(self.tela_dados_pilar,
                                                       textvariable=self.stringvar_caixa_selecao_pilar_bitola,
                                                       values=lista_tamanhos_bitola, state="readonly", width=25)
        self.caixa_selecao_pilar_bitola.grid(column=1, row=2, columnspan=2, sticky="we", padx=padx, pady=pady)
        self.caixa_selecao_pilar_bitola.current(2)
        # endregion


        # region define a tela de dados - Cargas
        self.tela_dados_cargas = ttk.LabelFrame(self.tela_lateral_scroll.inner, padding=5)
        self.tela_dados_cargas.pack(expand=True, fill="both", anchor="n")

        # configuração das colunas
        self.tela_dados_cargas.columnconfigure(0, weight=1)
        padx = 5
        pady = 3
        width = 15

        def cargas_normal_atualizar():
            if self.intvar_cargas_normal.get() == 1:
                entrada_div = "normal"
                entrada_tot = "disabled"
                caixa_div = "readonly"
                caixa_tot = "disabled"
            else:
                entrada_div = "disabled"
                entrada_tot = "normal"
                caixa_div = "disabled"
                caixa_tot = "readonly"

            self.entrada_cargas_normal_divididas_per.configure(state=entrada_div)
            self.caixa_selecao_cargas_normal_divididas_per.configure(state=caixa_div)
            self.entrada_cargas_normal_divididas_var.configure(state=entrada_div)
            self.caixa_selecao_cargas_normal_divididas_var.configure(state=caixa_div)
            self.entrada_cargas_normal_unica.configure(state=entrada_tot)
            self.caixa_selecao_cargas_normal_unica.configure(state=caixa_tot)

        # variáveis
        self.doublevar_entrada_cargas_normal_divididas_per = tkinter.DoubleVar()
        self.stringvar_caixa_selecao_cargas_normal_divididas_per = tkinter.StringVar()
        self.doublevar_entrada_cargas_normal_divididas_var = tkinter.DoubleVar()
        self.stringvar_caixa_selecao_cargas_normal_divididas_var = tkinter.StringVar()
        self.doublevar_entrada_cargas_normal_unica = tkinter.DoubleVar()
        self.stringvar_caixa_selecao_cargas_normal_unica = tkinter.StringVar()
        self.doublevar_entrada_cargas_momento_x = tkinter.DoubleVar()
        self.stringvar_caixa_selecao_cargas_momento_x = tkinter.StringVar()
        self.doublevar_entrada_cargas_momento_y = tkinter.DoubleVar()
        self.stringvar_caixa_selecao_cargas_momento_y = tkinter.StringVar()

        # normal
        self.texto_titulo_cargas_normal = ttk.Label(self.tela_dados_cargas)
        self.texto_titulo_cargas_normal.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
        self.intvar_cargas_normal = tkinter.IntVar(value=1)

        self.botao_radial_cargas_normal_divididas = ttk.Radiobutton(self.tela_dados_cargas,
                                                                    variable=self.intvar_cargas_normal, value=1,
                                                                    command=cargas_normal_atualizar)
        self.botao_radial_cargas_normal_divididas.grid(column=1, row=0, sticky="w", padx=padx, pady=pady)
        self.texto_cargas_normal_divididas = ttk.Label(self.tela_dados_cargas)
        self.texto_cargas_normal_divididas.grid(column=1, row=1, sticky="w", padx=padx, pady=pady)

        self.entrada_cargas_normal_divididas_per = ttk.Entry(self.tela_dados_cargas,
                                                             textvariable=self.doublevar_entrada_cargas_normal_divididas_per,
                                                             validate="key",
                                                             validatecommand=(self.numero_para_validar, "%P"),
                                                             width=width)
        self.entrada_cargas_normal_divididas_per.grid(column=2, row=0, sticky="w", padx=padx, pady=pady)
        self.caixa_selecao_cargas_normal_divididas_per = ttk.Combobox(self.tela_dados_cargas,
                                                                      textvariable=self.stringvar_caixa_selecao_cargas_normal_divididas_per,
                                                                      values=unidade_carga, state="readonly",
                                                                      width=8)
        self.caixa_selecao_cargas_normal_divididas_per.grid(column=3, row=0, sticky="w", padx=padx, pady=pady)
        self.caixa_selecao_cargas_normal_divididas_per.current(1)

        self.entrada_cargas_normal_divididas_var = ttk.Entry(self.tela_dados_cargas,
                                                             textvariable=self.doublevar_entrada_cargas_normal_divididas_var,
                                                             validate="key",
                                                             validatecommand=(self.numero_para_validar, "%P"),
                                                             width=width)
        self.entrada_cargas_normal_divididas_var.grid(column=2, row=1, sticky="w", padx=padx, pady=pady)
        self.caixa_selecao_cargas_normal_divididas_var = ttk.Combobox(self.tela_dados_cargas,
                                                                      textvariable=self.stringvar_caixa_selecao_cargas_normal_divididas_var,
                                                                      values=unidade_carga, state="readonly",
                                                                      width=8)
        self.caixa_selecao_cargas_normal_divididas_var.grid(column=3, row=1, sticky="w", padx=padx, pady=pady)
        self.caixa_selecao_cargas_normal_divididas_var.current(1)

        self.botao_radial_cargas_normal_unica = ttk.Radiobutton(self.tela_dados_cargas,
                                                                variable=self.intvar_cargas_normal, value=2,
                                                                command=cargas_normal_atualizar)
        self.botao_radial_cargas_normal_unica.grid(column=1, row=2, sticky="w", padx=padx, pady=pady)
        self.entrada_cargas_normal_unica = ttk.Entry(self.tela_dados_cargas,
                                                     textvariable=self.doublevar_entrada_cargas_normal_unica,
                                                     validate="key",
                                                     validatecommand=(self.numero_para_validar, "%P"), width=width)
        self.entrada_cargas_normal_unica.grid(column=2, row=2, sticky="w", padx=padx, pady=pady)
        self.caixa_selecao_cargas_normal_unica = ttk.Combobox(self.tela_dados_cargas,
                                                              textvariable=self.stringvar_caixa_selecao_cargas_normal_unica,
                                                              values=unidade_carga, state="readonly", width=8)
        self.caixa_selecao_cargas_normal_unica.grid(column=3, row=2, sticky="w", padx=padx, pady=pady)
        self.caixa_selecao_cargas_normal_unica.current(1)

        cargas_normal_atualizar()

        # momento x
        self.texto_titulo_cargas_momento_x = ttk.Label(self.tela_dados_cargas)
        self.texto_titulo_cargas_momento_x.grid(column=0, row=3, sticky="w", padx=padx, pady=pady)
        self.entrada_cargas_momento_x = ttk.Entry(self.tela_dados_cargas,
                                                  textvariable=self.doublevar_entrada_cargas_momento_x,
                                                  validate="key", validatecommand=(self.numero_para_validar, "%P"),
                                                  width=width)
        self.entrada_cargas_momento_x.grid(column=2, row=3, padx=padx, pady=pady)
        self.caixa_selecao_cargas_momento_x = ttk.Combobox(self.tela_dados_cargas,
                                                           textvariable=self.stringvar_caixa_selecao_cargas_momento_x,
                                                           values=unidade_momento, state="readonly", width=8)
        self.caixa_selecao_cargas_momento_x.grid(column=3, row=3, padx=padx, pady=pady)
        self.caixa_selecao_cargas_momento_x.current(2)

        # momento y
        self.texto_titulo_cargas_momento_y = ttk.Label(self.tela_dados_cargas)
        self.texto_titulo_cargas_momento_y.grid(column=0, row=4, sticky="w", padx=padx, pady=pady)
        self.entrada_cargas_momento_y = ttk.Entry(self.tela_dados_cargas,
                                                  textvariable=self.doublevar_entrada_cargas_momento_y,
                                                  validate="key", validatecommand=(self.numero_para_validar, "%P"),
                                                  width=width)
        self.entrada_cargas_momento_y.grid(column=2, row=4, padx=padx, pady=pady)
        self.caixa_selecao_cargas_momento_y = ttk.Combobox(self.tela_dados_cargas,
                                                           textvariable=self.stringvar_caixa_selecao_cargas_momento_y,
                                                           values=unidade_momento, state="readonly", width=8)
        self.caixa_selecao_cargas_momento_y.grid(column=3, row=4, padx=padx, pady=pady)
        self.caixa_selecao_cargas_momento_y.current(2)
        # endregion


        # region define a tela de dados - Materiais
        self.tela_dados_material = ttk.LabelFrame(self.tela_lateral_scroll.inner, padding=5)
        self.tela_dados_material.pack(expand=True, fill="both", anchor="n")

        # configuração das colunas
        self.tela_dados_material.columnconfigure(0, weight=1)
        padx = 5
        pady = 3
        width = 15

        # variáveis
        self.stringvar_caixa_selecao_material_concreto = tkinter.StringVar()
        self.stringvar_caixa_selecao_material_aco = tkinter.StringVar()
        self.stringvar_entrada_material_solo = tkinter.StringVar(value="0.0")
        self.stringvar_caixa_selecao_material_solo = tkinter.StringVar()

        # concreto
        self.texto_titulo_material_concreto = ttk.Label(self.tela_dados_material)
        self.texto_titulo_material_concreto.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
        self.caixa_selecao_material_concreto = ttk.Combobox(self.tela_dados_material,
                                                            textvariable=self.stringvar_caixa_selecao_material_concreto,
                                                            values=resistencia_concreto, state="readonly", width=12)
        self.caixa_selecao_material_concreto.grid(column=1, row=0, columnspan=2, sticky="we", padx=padx, pady=pady)
        self.caixa_selecao_material_concreto.current(0)

        # AÇO
        self.texto_titulo_material_aco = ttk.Label(self.tela_dados_material)
        self.texto_titulo_material_aco.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)
        self.caixa_selecao_material_aco = ttk.Combobox(self.tela_dados_material,
                                                       textvariable=self.stringvar_caixa_selecao_material_aco,
                                                       values=resistencia_aco, state="readonly", width=12)
        self.caixa_selecao_material_aco.grid(column=1, row=1, columnspan=2, sticky="we", padx=padx, pady=pady)
        self.caixa_selecao_material_aco.current(0)

        # SOLO
        self.texto_titulo_material_solo = ttk.Label(self.tela_dados_material)
        self.texto_titulo_material_solo.grid(column=0, row=2, sticky="w", padx=padx, pady=pady)
        self.entrada_material_solo = ttk.Entry(self.tela_dados_material,
                                               textvariable=self.stringvar_entrada_material_solo, validate="key",
                                               validatecommand=(self.numero_para_validar, "%P"), width=width)
        self.entrada_material_solo.grid(column=1, row=2, padx=padx, pady=pady)
        self.caixa_selecao_material_solo = ttk.Combobox(self.tela_dados_material,
                                                        textvariable=self.stringvar_caixa_selecao_material_solo,
                                                        values=unidade_tensao, state="readonly", width=8)
        self.caixa_selecao_material_solo.grid(column=2, row=2, sticky="w", padx=padx, pady=pady)
        self.caixa_selecao_material_solo.current(0)
        # endregion


        # region define a tela de dados - Outros
        self.tela_dados_outros = ttk.LabelFrame(self.tela_lateral_scroll.inner, padding=5)
        self.tela_dados_outros.pack(expand=True, fill="both", anchor="n")

        # configuração das colunas
        self.tela_dados_outros.columnconfigure(0, weight=1)
        padx = 5
        pady = 3
        width = 15

        # variáveis
        self.doublevar_entrada_outros_cobrimento = tkinter.DoubleVar()
        self.stringvar_caixa_selecao_outros_cobrimento = tkinter.StringVar()
        self.doublevar_entrada_outros_colarinho = tkinter.DoubleVar()
        self.stringvar_caixa_selecao_outros_colarinho = tkinter.StringVar()
        self.stringvar_caixa_selecao_outros_balanco = tkinter.StringVar()
        self.doublevar_entrada_outros_balanco_razao = tkinter.DoubleVar(value=1)

        # cobrimento
        self.texto_titulo_outros_cobrimento = ttk.Label(self.tela_dados_outros)
        self.texto_titulo_outros_cobrimento.grid(column=0, row=0, sticky="w", padx=padx, pady=pady)
        self.entrada_outros_cobrimento = ttk.Entry(self.tela_dados_outros,
                                                   textvariable=self.doublevar_entrada_outros_cobrimento,
                                                   validate="key", validatecommand=(self.numero_para_validar, "%P"),
                                                   width=width)
        self.entrada_outros_cobrimento.grid(column=1, row=0, sticky="w", padx=padx, pady=pady)
        self.caixa_selecao_outros_cobrimento = ttk.Combobox(self.tela_dados_outros,
                                                            textvariable=self.stringvar_caixa_selecao_outros_cobrimento,
                                                            values=unidade_comprimento, state="readonly", width=8)
        self.caixa_selecao_outros_cobrimento.grid(column=2, row=0, sticky="w", padx=padx, pady=pady)
        self.caixa_selecao_outros_cobrimento.current(1)

        # colarinho
        # self.texto_titulo_outros_colarinho = ttk.Label(self.tela_dados_outros)
        # self.texto_titulo_outros_colarinho.grid(column=0, row=1, sticky="w", padx=padx, pady=pady)
        # self.entrada_outros_colarinho = ttk.Entry(self.tela_dados_outros,
        #                                           textvariable=self.doublevar_entrada_outros_colarinho,
        #                                           validate="key", validatecommand=(self.numero_para_validar, "%P"),
        #                                           width=width)
        # self.entrada_outros_colarinho.grid(column=1, row=1, sticky="w", padx=padx, pady=pady)
        # self.caixa_selecao_outros_colarinho = ttk.Combobox(self.tela_dados_outros,
        #                                                    textvariable=self.stringvar_caixa_selecao_outros_colarinho,
        #                                                    values=unidade_comprimento, state="readonly", width=8)
        # self.caixa_selecao_outros_colarinho.grid(column=2, row=1, sticky="w", padx=padx, pady=pady)
        # self.caixa_selecao_outros_colarinho.current(1)

        # balanço
        def validar_balanco(texto):
            # Bloqueia espaços
            if " " in texto:
                return False
            # Permite vazio
            if texto == "":
                return True
            try:
                valor = float(texto)
                return 1 <= valor <= 3
            except ValueError:
                return False

        def razaobalanco(_event):
            selecionado = self.caixa_selecao_outros_balanco.get()
            if selecionado == self.lista_outros_balanco[1]:
                self.entrada_outros_balanco_razao.configure(state="normal")
            else:
                self.entrada_outros_balanco_razao.configure(state="disabled")

        validarbalanco = self.root.register(validar_balanco)

        self.texto_titulo_outros_balanco = ttk.Label(self.tela_dados_outros)
        self.texto_titulo_outros_balanco.grid(column=0, row=2, sticky="w", padx=padx, pady=pady)
        self.lista_outros_balanco = ["0", "1"]
        self.caixa_selecao_outros_balanco = ttk.Combobox(self.tela_dados_outros,
                                                         textvariable=self.stringvar_caixa_selecao_outros_balanco,
                                                         values=self.lista_outros_balanco, state="readonly",
                                                         width=12)
        self.caixa_selecao_outros_balanco.grid(column=1, row=2, columnspan=2, sticky="we", padx=padx, pady=pady)
        self.caixa_selecao_outros_balanco.current(0)
        self.caixa_selecao_outros_balanco.bind("<<ComboboxSelected>>", razaobalanco)

        # razão do balanço
        self.texto_titulo_outros_balanco_razao = ttk.Label(self.tela_dados_outros)
        self.texto_titulo_outros_balanco_razao.grid(column=0, row=3, sticky="w", padx=padx, pady=pady)
        self.entrada_outros_balanco_razao = ttk.Entry(self.tela_dados_outros,
                                                      textvariable=self.doublevar_entrada_outros_balanco_razao,
                                                      validate="key", validatecommand=(validarbalanco, "%P"),
                                                      width=width, state="disabled")
        self.entrada_outros_balanco_razao.grid(column=1, row=3, columnspan=2, sticky="we", padx=padx, pady=pady)
        # endregion


    def obter_dados(self):
        traduzir = self.tradutor.traduzir
        if self.stringvar_caixa_selecao_outros_balanco.get() == traduzir("tela_dados.outros_lista_balanco_igual"):
            var_balanco = True
        else:
            var_balanco = False

        dados_obtidos = {
            "a": self.doublevar_entrada_pilar_x.get(),
            "a_uni": self.stringvar_caixa_selecao_pilar_x.get(),
            "b": self.doublevar_entrada_pilar_y.get(),
            "b_uni": self.stringvar_caixa_selecao_pilar_y.get(),
            "pilar_bitola": self.stringvar_caixa_selecao_pilar_bitola.get(),

            "opcao_radiobutton": self.intvar_cargas_normal.get(),
            "N_gk": self.doublevar_entrada_cargas_normal_divididas_per.get(),
            "N_gk_uni": self.stringvar_caixa_selecao_cargas_normal_divididas_per.get(),
            "N_qk": self.doublevar_entrada_cargas_normal_divididas_var.get(),
            "N_qk_uni": self.stringvar_caixa_selecao_cargas_normal_divididas_var.get(),
            "N_k": self.doublevar_entrada_cargas_normal_unica.get(),
            "N_k_uni": self.stringvar_caixa_selecao_cargas_normal_unica.get(),
            "M_a": self.doublevar_entrada_cargas_momento_x.get(),
            "M_a_uni": self.stringvar_caixa_selecao_cargas_momento_x.get(),
            "M_b": self.doublevar_entrada_cargas_momento_y.get(),
            "M_b_uni": self.stringvar_caixa_selecao_cargas_momento_y.get(),

            "concreto": self.stringvar_caixa_selecao_material_concreto.get(),
            "aco": self.stringvar_caixa_selecao_material_aco.get(),
            "R_dsolo": float(self.stringvar_entrada_material_solo.get()),
            "R_dsolo_uni": self.stringvar_caixa_selecao_material_solo.get(),

            "cobrimento": self.doublevar_entrada_outros_cobrimento.get(),
            "cobrimento_uni": self.stringvar_caixa_selecao_outros_cobrimento.get(),
            "bf": self.doublevar_entrada_outros_colarinho.get(),
            "bf_uni": self.stringvar_caixa_selecao_outros_colarinho.get(),
            "balanco": var_balanco,
            "R": self.doublevar_entrada_outros_balanco_razao.get()
        }
        return dados_obtidos


    def carregar_dados(self):
        try:
            traduzir = self.tradutor.traduzir
            if self.stringvar_caixa_selecao_outros_balanco.get() == traduzir("tela_dados.outros_lista_balanco_igual"):
                var_balanco = True
            else:
                var_balanco = False

            traduzir = self.tradutor.traduzir
            for i in range(1, len(self.dados.keys())):
                if (self.indice_aba + 1) == i:
                    if self.dados[f"sapata_{i}"]["balanco"] == True:
                        self.stringvar_caixa_selecao_outros_balanco.set(traduzir("tela_dados.outros_lista_balanco_igual"))
                        self.caixa_selecao_outros_balanco.current(0)
                    else:
                        self.stringvar_caixa_selecao_outros_balanco.set(traduzir("tela_dados.outros_lista_balanco_diferente"))
                        self.caixa_selecao_outros_balanco.current(1)

                    self.doublevar_entrada_pilar_x.set(self.dados[f"sapata_{i}"]["a"])
                    self.stringvar_caixa_selecao_pilar_x.set(self.dados[f"sapata_{i}"]["a_uni"])
                    self.doublevar_entrada_pilar_y.set(self.dados[f"sapata_{i}"]["b"])
                    self.stringvar_caixa_selecao_pilar_y.set(self.dados[f"sapata_{i}"]["b_uni"])
                    self.stringvar_caixa_selecao_pilar_bitola.set(self.dados[f"sapata_{i}"]["pilar_bitola"])

                    self.intvar_cargas_normal.set(self.dados[f"sapata_{i}"]["opcao_radiobutton"])
                    self.doublevar_entrada_cargas_normal_divididas_per.set(self.dados[f"sapata_{i}"]["N_gk"])
                    self.stringvar_caixa_selecao_cargas_normal_divididas_per.set(self.dados[f"sapata_{i}"]["N_gk_uni"])
                    self.doublevar_entrada_cargas_normal_divididas_var.set(self.dados[f"sapata_{i}"]["N_qk"])
                    self.stringvar_caixa_selecao_cargas_normal_divididas_var.set(self.dados[f"sapata_{i}"]["N_qk_uni"])
                    self.doublevar_entrada_cargas_normal_unica.set(self.dados[f"sapata_{i}"]["N_k"])
                    self.stringvar_caixa_selecao_cargas_normal_unica.set(self.dados[f"sapata_{i}"]["N_k_uni"])
                    self.doublevar_entrada_cargas_momento_x.set(self.dados[f"sapata_{i}"]["M_a"])
                    self.stringvar_caixa_selecao_cargas_momento_x.set(self.dados[f"sapata_{i}"]["M_a_uni"])
                    self.doublevar_entrada_cargas_momento_y.set(self.dados[f"sapata_{i}"]["M_b"])
                    self.stringvar_caixa_selecao_cargas_momento_y.set(self.dados[f"sapata_{i}"]["M_b_uni"])

                    self.stringvar_caixa_selecao_material_concreto.set(self.dados[f"sapata_{i}"]["concreto"])
                    self.stringvar_caixa_selecao_material_aco.set(self.dados[f"sapata_{i}"]["aco"])
                    self.stringvar_entrada_material_solo.set(self.dados[f"sapata_{i}"]["R_dsolo"])
                    self.stringvar_caixa_selecao_material_solo.set(self.dados[f"sapata_{i}"]["R_dsolo_uni"])

                    self.doublevar_entrada_outros_cobrimento.set(self.dados[f"sapata_{i}"]["cobrimento"])
                    self.stringvar_caixa_selecao_outros_cobrimento.set(self.dados[f"sapata_{i}"]["cobrimento_uni"])
                    self.doublevar_entrada_outros_colarinho.set(self.dados[f"sapata_{i}"]["bf"])
                    self.stringvar_caixa_selecao_outros_colarinho.set(self.dados[f"sapata_{i}"]["bf_uni"])
                    self.doublevar_entrada_outros_balanco_razao.set(self.dados[f"sapata_{i}"]["R"])

            def cargas_normal_atualizar():
                if self.intvar_cargas_normal.get() == 1:
                    entrada_div = "normal"
                    entrada_tot = "disabled"
                    caixa_div = "readonly"
                    caixa_tot = "disabled"
                else:
                    entrada_div = "disabled"
                    entrada_tot = "normal"
                    caixa_div = "disabled"
                    caixa_tot = "readonly"

                self.entrada_cargas_normal_divididas_per.configure(state=entrada_div)
                self.caixa_selecao_cargas_normal_divididas_per.configure(state=caixa_div)
                self.entrada_cargas_normal_divididas_var.configure(state=entrada_div)
                self.caixa_selecao_cargas_normal_divididas_var.configure(state=caixa_div)
                self.entrada_cargas_normal_unica.configure(state=entrada_tot)
                self.caixa_selecao_cargas_normal_unica.configure(state=caixa_tot)
            cargas_normal_atualizar()
        except:
            pass



