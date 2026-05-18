# geral
import tkinter, ttkthemes
from tkinter import ttk

# arquivos do programa
import Sistema_validacao, Sistema_menu, Sistema_salvar_carregar
import Interface_barra_lateral, Interface_notebook

tela_inicial_carregada = None
tela_inicial_root = None
tela_inicial_tradutor = None
carregar_dados = None


def avancar_carregado(dados):
    # avança para coleta de dados
    carregar_dados = dados
    tela_inicial_carregada.destroy()
    Interface_barra_lateral.Barra_lateral(tela_inicial_root, tela_inicial_tradutor, dados)
    Interface_notebook.Notebook(tela_inicial_root, tela_inicial_tradutor, dados)

class Tela_de_inicio:
    def __init__(self, root: ttkthemes.ThemedTk, traducao):
        self.tela_inicio = None
        self.tela_saudacao = None
        self.texto_saudacao = None
        self.separador_saudacao = None
        self.texto_saudacao_branco = None
        self.tela_conteudo = None
        self.texto_titulo_arquivo = None
        self.stringvar_nome_arquivo = None
        self.entrada_nome_arquivo = None
        self.texto_formato_arquivo = None
        self.botao_avancar = None
        self.entradas_vars = None
        self.entradas_widgets = None
        self.entradas_texto = None
        self.texto_titulo_quantidade_sapata = None
        self.intvar_quantidade_sapata = None
        self.lista_quantidade_sapata = None
        self.combobox_quantidade_sapata = None
        self.dados = None

        # inicialização
        self.root = root
        self.texto_para_validar = self.root.register(Sistema_validacao.validar_texto)
        self.tradutor = traducao
        self.tradutor.registrar(self.atualizar_texto)
        self.root.bind("<Control-s>", lambda event: self.salvar_inicio())
        self.root.bind("<Control-s>", lambda event: Sistema_menu.salvar(), add="+")
        self.root.bind("<Control-S>", lambda event: self.salvar_inicio())
        self.root.bind("<Control-S>", lambda event: Sistema_menu.salvar(), add="+")
        self.root.bind("<Control-a>", lambda event: Sistema_menu.carregar(self.root))
        # self.root.bind("<Control-a>", lambda event: self.carregar(), add="+")
        self.root.bind("<Control-A>", lambda event: Sistema_menu.carregar(self.root))
        # self.root.bind("<Control-A>", lambda event: self.carregar(), add="+")
        self.tela_de_inicio()
        self.atualizar_texto()

    def salvar_inicio(self) -> None:
        # conteúdo do arquivo
        self.dados: dict = {
            "info_arquivo": {
                "nome_do_arquivo": self.stringvar_nome_arquivo.get() + ".json" if self.stringvar_nome_arquivo.get() != "" else "Sem título.json",
                "coeficientes": {
                    "k_maj": 1.1, "gama_f": 1.4, "gama_c": 1.4, "gama_s": 1.15
                }
            }
        }
        sapata_1: dict = {}
        sapata_2: dict = {}
        sapata_3: dict = {}
        sapata_4: dict = {}
        sapata_5: dict = {}
        sapatas: list = [sapata_1, sapata_2, sapata_3, sapata_4, sapata_5]
        for i in range(min(len(self.entradas_vars), len(sapatas))):
            nome: dict = self.entradas_vars[i].get() if self.entradas_vars[i].get() != '' else f'Sapata {i + 1}'
            sapatas[i].update({'nome_da_sapata': nome})
            self.dados.update({f'sapata_{i + 1}': sapatas[i]})

        atualizar_infos = Sistema_salvar_carregar
        atualizar_infos.atualizar_dados(self.dados)


    def avancar(self) -> None:
        self.salvar_inicio()

        # # avança para coleta de dados
        avancar_carregado(self.dados)
        # self.tela_inicio.destroy()
        # Interface_barra_lateral.Barra_lateral(self.root, self.tradutor, self.dados)
        # Interface_notebook.Notebook(self.root, self.tradutor, self.dados)

    def carregar(self) -> None:
        self.dados = Sistema_salvar_carregar.dados_salvos

        self.stringvar_nome_arquivo.set(self.dados['info_arquivo']['nome_do_arquivo'])
        for i in range(1, len(self.dados) + 1):

            self.entradas_vars[i - 1].set(self.dados[f'sapata_{i}']['nome_da_sapata'])
            self.intvar_quantidade_sapata.set(f'{i}')
            self.combobox_quantidade_sapata.current(i - 1)

    def atualizar_texto(self) -> None:
        traduzir = self.tradutor.traduzir

        try:
            self.texto_saudacao.configure(text=traduzir("tela_inicio.boas_vindas"))
            self.texto_saudacao_branco.configure(text=traduzir("tela_inicio.espaco_branco"))
            self.texto_titulo_arquivo.configure(text=traduzir("tela_inicio.arquivo"))
            self.texto_formato_arquivo.configure(text=traduzir("tela_inicio.formato"))
            self.botao_avancar.configure(text=traduzir("tela_inicio.avancar"))
            self.texto_titulo_quantidade_sapata.configure(text=traduzir("tela_inicio.quantidade"))

            for i in range(len(self.entradas_texto)):
                self.entradas_texto[i].configure(text=f"{traduzir("tela_inicio.sapata")} {str(i + 1)}:")
        except:
            pass

    def criar_entries(self, _event) -> None:
        qtd: int = int(self.intvar_quantidade_sapata.get())

        # apaga entradas antigas
        for widget in self.entradas_widgets:
            widget.destroy()
        for widget in self.entradas_texto:
            widget.destroy()
        self.entradas_widgets.clear()
        self.entradas_vars.clear()
        self.entradas_texto.clear()

        # cria novas entradas
        for i in range(1, qtd + 1):
            var = tkinter.StringVar()
            self.entradas_vars.append(var)

            nome_texto = tkinter.ttk.Label(self.tela_conteudo)
            nome_texto.grid(row=i, column=0, sticky='w', padx=2, pady=2)
            self.entradas_texto.append(nome_texto)

            entry = tkinter.ttk.Entry(self.tela_conteudo, textvariable=var, validate='key', validatecommand=(self.texto_para_validar, "%P"), width=20)
            entry.grid(row=i, column=1, sticky='w', padx=2, pady=2)
            self.entradas_widgets.append(entry)

        self.atualizar_texto()
        self.botao_avancar.grid(row=qtd+1, column=0, columnspan=5, sticky='s', padx=0, pady=6)

    def tela_de_inicio(self) -> None:
        global tela_inicial_carregada, tela_inicial_root, tela_inicial_tradutor
        # definir a tela
        self.tela_inicio = tkinter.ttk.Frame(self.root)
        self.tela_inicio.pack(expand=True, fill='both')
        tela_inicial_carregada = self.tela_inicio
        tela_inicial_root = self.root
        tela_inicial_tradutor = self.tradutor


        # definir o texto de entrada
        self.tela_saudacao = tkinter.ttk.Frame(self.tela_inicio)
        self.tela_saudacao.place(relx=0.5, rely=0.5, anchor='s')

        self.texto_saudacao = tkinter.ttk.Label(self.tela_saudacao)
        self.texto_saudacao.pack(fill='x', expand=True)
        self.separador_saudacao = tkinter.ttk.Separator(self.tela_saudacao, orient="horizontal")
        self.separador_saudacao.pack(fill='x', expand=True)
        self.texto_saudacao_branco = tkinter.ttk.Label(self.tela_saudacao)
        self.texto_saudacao_branco.pack(fill='x', expand=True)

        # definir o conteúdo
        self.tela_conteudo = tkinter.ttk.Frame(self.tela_inicio)
        self.tela_conteudo.place(relx=0.5, rely=0.5, anchor='n')

        # linha do arquivo
        self.texto_titulo_arquivo = tkinter.ttk.Label(self.tela_conteudo)
        self.texto_titulo_arquivo.grid(row=0, column=0, sticky='w', padx=2, pady=2)
        self.stringvar_nome_arquivo = tkinter.StringVar()
        self.entrada_nome_arquivo = tkinter.ttk.Entry(self.tela_conteudo, textvariable=self.stringvar_nome_arquivo, validate='key', validatecommand=(self.texto_para_validar, "%P"), width=43)
        self.entrada_nome_arquivo.grid(row=0, column=1, columnspan=3, sticky='w', padx=2, pady=2, ipadx=7)
        self.texto_formato_arquivo = tkinter.ttk.Label(self.tela_conteudo)
        self.texto_formato_arquivo.grid(row=0, column=4, sticky='w', padx=2, pady=2)

        # botão de avançar
        self.botao_avancar = tkinter.ttk.Button(self.tela_conteudo, takefocus=0, command=lambda: self.avancar(), width=10)

        # linha do nome da sapata e quantidade
        self.entradas_vars: list = []
        self.entradas_widgets: list = []
        self.entradas_texto: list = []
        self.texto_titulo_quantidade_sapata = tkinter.ttk.Label(self.tela_conteudo)
        self.texto_titulo_quantidade_sapata.grid(row=1, column=2, sticky='w', padx=2, pady=2)
        self.intvar_quantidade_sapata = tkinter.IntVar()
        self.lista_quantidade_sapata: list[str] = ['1', '2', '3', '4', '5']
        self.combobox_quantidade_sapata = tkinter.ttk.Combobox(self.tela_conteudo, textvariable=self.intvar_quantidade_sapata, values=self.lista_quantidade_sapata, state='readonly', width=8)
        self.combobox_quantidade_sapata.grid(row=1, column=3, sticky='w', padx=2, pady=2)
        self.combobox_quantidade_sapata.current(0)
        self.combobox_quantidade_sapata.bind("<<ComboboxSelected>>", self.criar_entries)
        self.criar_entries(True)
