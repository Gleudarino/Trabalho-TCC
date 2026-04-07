# geral
import tkinter
from tkinter import ttk

# arquivos do programa
import Configuracao_menus
import Interface_dados


def tela_de_inicio(root) -> None:
    # definir atalhos
    root.bind("<Return>", lambda event: avancar())
    root.bind("<KP_Enter>", lambda event: avancar())

    #define a tela
    tela_inicial = tkinter.ttk.Frame(root)
    tela_inicial.pack(expand=True, fill='both')

    #define o texto de entrada
    tela_saudacao = tkinter.ttk.Frame(tela_inicial)
    tela_saudacao.place(relx=0.5, rely=0.5, anchor='s')

    #linha da saudação
    saudacao_texto = tkinter.ttk.Label(tela_saudacao, text='Bem-vindo(a) ao SapCalc!')
    saudacao_texto.pack(fill='x', expand=True)
    saudacao_separador = tkinter.ttk.Separator(tela_saudacao, orient="horizontal")
    saudacao_separador.pack(fill='x', expand=True)
    saudacao_texto2 = tkinter.ttk.Label(tela_saudacao, text='\n')
    saudacao_texto2.pack(fill='x', expand=True)

    #define o conteúdo
    tela_conteudo = tkinter.ttk.Frame(tela_inicial)
    tela_conteudo.place(relx=0.5, rely=0.5, anchor='n')

    #para validar texto
    texto_para_validar = root.register(Configuracao_menus.validar_texto)

    #linha do arquivo
    arquivo_texto = tkinter.ttk.Label(tela_conteudo, text='Arquivo:')
    arquivo_texto.grid(row=0, column=0, sticky='w', padx=2, pady=2)
    nome_arquivo = tkinter.StringVar()
    arquivo_nome_texto = tkinter.ttk.Entry(tela_conteudo, textvariable=nome_arquivo, validate='key', validatecommand=(texto_para_validar, "%P"), width=43)
    arquivo_nome_texto.grid(row=0, column=1, columnspan=3, sticky='w', padx=2, pady=2, ipadx=7)
    arquivo_formato_texto = tkinter.ttk.Label(tela_conteudo, text='.json')
    arquivo_formato_texto.grid(row=0, column=4, sticky='w', padx=2, pady=2)

    #botão de avançar
    avancar_botao = tkinter.ttk.Button(tela_conteudo, takefocus=0, text='Avançar', command=lambda: avancar(), width=10)

    #linha do nome da sapata e quantidade
    entradas_vars: list = []
    entradas_widgets: list = []
    entradas_texto: list = []
    def criar_entries(_event) -> None:
        nonlocal entradas_vars, entradas_widgets, entradas_texto, quanto_sapata
        qtd: int = int(quanto_sapata.get())

        # Apaga entradas antigas
        for widget in entradas_widgets:
            widget.destroy()
        for widget in entradas_texto:
            widget.destroy()
        entradas_widgets.clear()
        entradas_vars.clear()
        entradas_texto.clear()

        # Cria novas entradas
        for i in range(1, qtd + 1):
            var = tkinter.StringVar()
            entradas_vars.append(var)

            nome_texto = tkinter.ttk.Label(tela_conteudo, text=f'Sapata {i}:')
            nome_texto.grid(row=i, column=0, sticky='w', padx=2, pady=2)
            entradas_texto.append(nome_texto)

            entry = tkinter.ttk.Entry(tela_conteudo, textvariable=var, validate='key', validatecommand=(texto_para_validar, "%P"), width=20)
            entry.grid(row=i, column=1, sticky='w', padx=2, pady=2)
            entradas_widgets.append(entry)

        avancar_botao.grid(row=qtd+1, column=0, columnspan=5, sticky='s', padx=0, pady=6)

    quanto_sapata_texto = tkinter.ttk.Label(tela_conteudo, text='Quantidade:')
    quanto_sapata_texto.grid(row=1, column=2, sticky='w', padx=2, pady=2)
    quanto_sapata = tkinter.IntVar()
    quanto_sapata_valores: list[str] = ['1', '2', '3', '4', '5']
    quanto_sapata_caixa = tkinter.ttk.Combobox(tela_conteudo, textvariable=quanto_sapata, values=quanto_sapata_valores, state='readonly', width=8)
    quanto_sapata_caixa.grid(row=1, column=3, sticky='w', padx=2, pady=2)
    quanto_sapata_caixa.current(0)
    quanto_sapata_caixa.bind("<<ComboboxSelected>>", criar_entries)
    criar_entries(True)

    def avancar() -> None:
        nonlocal root, nome_arquivo, tela_inicial
        # conteúdo do arquivo
        dados: dict = {
            'nome_do_arquivo': nome_arquivo.get() + '.json' if nome_arquivo.get() != '' else 'Sem título.json'
        }
        sapata_1: dict = {}
        sapata_2: dict = {}
        sapata_3: dict = {}
        sapata_4: dict = {}
        sapata_5: dict = {}
        sapatas: list = [sapata_1, sapata_2, sapata_3, sapata_4, sapata_5]
        for i in range(min(len(entradas_vars), len(sapatas))):
            nome: dict = entradas_vars[i].get() if entradas_vars[i].get() != '' else f'Sapata {i + 1}'
            sapatas[i].update({'nome_da_sapata': nome})
            dados.update({f'sapata_{i + 1}': sapatas[i]})

        # avança para coleta de dados
        tela_inicial.destroy()
        Interface_dados.tela_de_dados(root, dados)