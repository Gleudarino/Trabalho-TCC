# geral
import tkinter, ttkthemes
from tkinter import ttk

# arquivos do programa
import Sistema_validacao


def tela_barra_lateral(root: ttkthemes.ThemedTk, dados: dict) -> None:
    # definir atalhos e configurações
    # root.bind("<Return>", lambda event: avancar())
    # root.bind("<KP_Enter>", lambda event: avancar())
    texto_para_validar = root.register(Sistema_validacao.validar_texto)
    numero_para_validar = root.register(Sistema_validacao.validar_numero)


    # define a tela
    tela_lateral = tkinter.ttk.Frame(root)
    tela_lateral.pack(expand=True, fill='y', side='left')

    # define os widgets dos nomes
    quadro_nomes = tkinter.ttk.Frame(tela_lateral)
    quadro_nomes.grid(column=0, row=0, sticky='nw')

    nome_arquivo_titulo = tkinter.ttk.Label(quadro_nomes, text='Arquivo:')
    nome_arquivo_titulo.pack(fill='x', expand=True)
    nome_arquivo_texto = tkinter.ttk.Label(quadro_nomes, text=dados['nome_do_arquivo'])
    saudacao_separador = tkinter.ttk.Separator(quadro_nomes, orient="horizontal")
    saudacao_separador.pack(fill='x', expand=True)
    saudacao_texto2 = tkinter.ttk.Label(quadro_nomes, text='\n')
    saudacao_texto2.pack(fill='x', expand=True)

    # Tela Informações da Sapata
    tela_info = ttk.LabelFrame(tela_dados, text="Informações", padding=5)
    tela_info.pack(expand=True, fill="both", anchor="n")

    # Informações do arquivo
    texto_info_arquivo = ttk.Label(tela_info, text="Nome do arquivo:", font=fonte_padrao_negrito)
    texto_info_arquivo.grid(column=0, row=0, sticky="w")
    texto_info_arquivo_valor = ttk.Label(tela_info, text="", anchor="w", width=20)
    texto_info_arquivo_valor.grid(column=1, row=0, sticky="w")

    # Informações do tipo de sapata
    texto_info_tipo_sapata = ttk.Label(tela_info, text="Tipo de sapata:", font=fonte_padrao_negrito)
    texto_info_tipo_sapata.grid(column=0, row=1, sticky="w")
    lista_tipo_sapata = ["Sapata Isolada"]
    texto_info_tipo_sapata_valor = ttk.Combobox(tela_info, values=lista_tipo_sapata, state="readonly", width=16)
    texto_info_tipo_sapata_valor.grid(column=1, row=1, sticky="w")
    texto_info_tipo_sapata_valor.current(0)
    Tipo_sapata(0)
    # se necessário adicionar outros tipos de sapatas
    # texto_info_tipo_sapata_valor.bind("<<ComboboxSelected>>", Tipo_sapata)

    # Informações do tipo de rigidez
    texto_info_rigidez_sapata = ttk.Label(tela_info, text="Tipo de rigidez:", font=fonte_padrao_negrito)
    texto_info_rigidez_sapata.grid(column=0, row=2, sticky="w")
    lista_rigidez_sapata = ["Rígida", "Flexível"]
    texto_info_rigidez_sapata_valor = ttk.Combobox(tela_info, values=lista_rigidez_sapata, state="readonly", width=8)
    texto_info_rigidez_sapata_valor.grid(column=1, row=2, sticky="w")