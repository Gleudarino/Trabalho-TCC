import tkinter as tk
from tkinter import ttk, TclError
import Sistema_barra_rolagem

#define posição e ícones para janelas
def posicao(root, janela, largura: int, altura: int) -> None:
    root.update_idletasks()
    # Tamanho e posição da janela principal (root)
    largura_root, altura_root = root.winfo_width(), root.winfo_height()
    x_root, y_root = root.winfo_x(), root.winfo_y()
    # Calcula a posição para centralizar
    x = x_root + (largura_root // 2) - (largura // 2)
    y = y_root + (altura_root // 2) - (altura // 2)

    janela.geometry(f"{largura}x{altura}+{x}+{y}")

def ajuda(root: tk.Tk | tk.Toplevel, traducao) -> None:
    # criação da janela
    janela = tk.Toplevel(root)
    janela.resizable(False, False)
    janela.transient(root)
    janela.grab_set()
    posicao(root, janela, 540, 540)

    # region sistema de tradução
    def atualizar_ajuda():
        try:
            janela.title(traduzir("tela_ajuda.ajuda"))
            tela_ajuda.configure(text=traduzir("tela_ajuda.manual"))
            botao_fechar.configure(text=traduzir("tela_ajuda.fechar"))

            # region tela inicial
            tela_ajuda_tela_inicial.configure( text=traduzir("tela_ajuda.tela_inicial") )
            texto_descricao_tela_inicial.configure( text=traduzir("tela_ajuda.tela_inicial_descricao"), wraplength=480, justify="left" )
            quadro_saudacao.configure( text=traduzir("tela_ajuda.saudacao") )
            texto_saudacao.configure( text=traduzir("tela_ajuda.saudacao_descricao"), wraplength=460, justify="left" )
            quadro_arquivo.configure( text=traduzir("tela_ajuda.arquivo") )
            texto_arquivo.configure( text=traduzir("tela_ajuda.arquivo_descricao"), wraplength=460, justify="left" )
            quadro_quantidade.configure( text=traduzir("tela_ajuda.quantidade") )
            texto_quantidade.configure( text=traduzir("tela_ajuda.quantidade_descricao"), wraplength=460, justify="left" )
            quadro_nome_sapatas.configure( text=traduzir("tela_ajuda.nome_sapatas") )
            texto_nome_sapatas.configure( text=traduzir("tela_ajuda.nome_sapatas_descricao"), wraplength=460, justify="left" )
            quadro_avancar.configure( text=traduzir("tela_ajuda.avancar") )
            texto_avancar.configure( text=traduzir("tela_ajuda.avancar_descricao"), wraplength=460, justify="left" )
            quadro_padrao.configure( text=traduzir("tela_ajuda.valores_padrao") )
            texto_padrao.configure( text=traduzir("tela_ajuda.valores_padrao_descricao"), wraplength=460, justify="left" )
            # endregion

            # region tela de dados
            tela_ajuda_tela_dados.configure(text=traduzir("tela_ajuda.tela_dados"))
            texto_descricao_tela_dados.configure(text=traduzir("tela_ajuda.tela_dados_descricao"),wraplength=480,justify="left")
            quadro_barra_lateral.configure(text=traduzir("tela_ajuda.barra_lateral"))
            texto_barra_lateral.configure(text=traduzir("tela_ajuda.barra_lateral_descricao"),wraplength=460,justify="left")
            quadro_informacoes_gerais.configure(text=traduzir("tela_ajuda.informacoes_gerais"))
            texto_informacoes_gerais.configure(text=traduzir("tela_ajuda.informacoes_gerais_descricao"),wraplength=460,justify="left")
            quadro_informacoes_sapatas.configure(text=traduzir("tela_ajuda.informacoes_sapatas"))
            texto_informacoes_sapatas.configure(text=traduzir("tela_ajuda.informacoes_sapatas_descricao"),wraplength=460,justify="left")
            quadro_aplicar_alteracoes.configure(text=traduzir("tela_ajuda.aplicar_alteracoes"))
            texto_aplicar_alteracoes.configure(text=traduzir("tela_ajuda.aplicar_alteracoes_descricao"),wraplength=460,justify="left")
            quadro_notebook.configure(text=traduzir("tela_ajuda.notebook"))
            texto_notebook.configure(text=traduzir("tela_ajuda.notebook_descricao"),wraplength=460,justify="left")
            quadro_sapata_isolada.configure(text=traduzir("tela_ajuda.sapata_isolada"))
            texto_sapata_isolada.configure(text=traduzir("tela_ajuda.sapata_isolada_descricao"),wraplength=460,justify="left")
            quadro_pilar.configure(text=traduzir("tela_ajuda.pilar"))
            texto_pilar.configure(text=traduzir("tela_ajuda.pilar_descricao"),wraplength=460,justify="left")
            quadro_cargas.configure(text=traduzir("tela_ajuda.cargas"))
            texto_cargas.configure(text=traduzir("tela_ajuda.cargas_descricao"),wraplength=460,justify="left")
            quadro_materiais.configure(text=traduzir("tela_ajuda.materiais"))
            texto_materiais.configure(text=traduzir("tela_ajuda.materiais_descricao"),wraplength=460,justify="left")
            quadro_outros.configure(text=traduzir("tela_ajuda.outros"))
            texto_outros.configure(text=traduzir("tela_ajuda.outros_descricao"),wraplength=460,justify="left")
            quadro_unidades.configure(text=traduzir("tela_ajuda.unidades"))
            texto_unidades.configure(text=traduzir("tela_ajuda.unidades_descricao"),wraplength=460,justify="left")
            quadro_recomendacoes.configure(text=traduzir("tela_ajuda.recomendacoes"))
            texto_recomendacoes.configure(text=traduzir("tela_ajuda.recomendacoes_descricao"),wraplength=460,justify="left")
            quadro_dimensionamento.configure(text=traduzir("tela_ajuda.dimensionamento"))
            texto_dimensionamento.configure(text=traduzir("tela_ajuda.dimensionamento_descricao"),wraplength=460,justify="left")
            # endregion

            # region barra de menus
            tela_ajuda_barra_menus.configure(text=traduzir("tela_ajuda.barra_menus"))
            texto_descricao_barra_menus.configure(text=traduzir("tela_ajuda.barra_menus_descricao"),wraplength=480,justify="left")
            quadro_menu_arquivo.configure(text=traduzir("tela_ajuda.menu_arquivo"))
            texto_menu_arquivo.configure(text=traduzir("tela_ajuda.menu_arquivo_descricao"),wraplength=460,justify="left")
            quadro_novo.configure(text=traduzir("tela_ajuda.novo"))
            texto_novo.configure(text=traduzir("tela_ajuda.novo_descricao"),wraplength=460,justify="left")
            quadro_abrir.configure(text=traduzir("tela_ajuda.abrir"))
            texto_abrir.configure(text=traduzir("tela_ajuda.abrir_descricao"),wraplength=460,justify="left")
            quadro_salvar.configure(text=traduzir("tela_ajuda.salvar"))
            texto_salvar.configure(text=traduzir("tela_ajuda.salvar_descricao"),wraplength=460,justify="left")
            quadro_sair.configure(text=traduzir("tela_ajuda.sair"))
            texto_sair.configure(text=traduzir("tela_ajuda.sair_descricao"),wraplength=460,justify="left")
            quadro_menu_editar.configure(text=traduzir("tela_ajuda.menu_editar"))
            texto_menu_editar.configure(text=traduzir("tela_ajuda.menu_editar_descricao"),wraplength=460,justify="left")
            quadro_estilos.configure(text=traduzir("tela_ajuda.estilos"))
            texto_estilos.configure(text=traduzir("tela_ajuda.estilos_descricao"),wraplength=460,justify="left")
            quadro_idioma.configure(text=traduzir("tela_ajuda.idioma"))
            texto_idioma.configure(text=traduzir("tela_ajuda.idioma_descricao"),wraplength=460,justify="left")
            quadro_menu_ajuda.configure(text=traduzir("tela_ajuda.menu_ajuda"))
            texto_menu_ajuda.configure(text=traduzir("tela_ajuda.menu_ajuda_descricao"),wraplength=460,justify="left")
            quadro_ajuda.configure(text=traduzir("tela_ajuda.ajuda_menu"))
            texto_ajuda.configure(text=traduzir("tela_ajuda.ajuda_menu_descricao"),wraplength=460,justify="left")
            quadro_sobre.configure(text=traduzir("tela_ajuda.sobre"))
            texto_sobre.configure(text=traduzir("tela_ajuda.sobre_descricao"),wraplength=460,justify="left")
            quadro_operacao.configure(text=traduzir("tela_ajuda.operacao"))
            texto_operacao.configure(text=traduzir("tela_ajuda.operacao_descricao"),wraplength=460,justify="left")
            # endregion

        except TclError:
            pass

    tradutor = traducao
    traduzir = tradutor.traduzir
    # endregion

    # region define a tela e os widgets de ações
    tela_ajuda = ttk.LabelFrame(janela, padding=5)
    tela_ajuda.pack(expand=True, fill="both", side="top", anchor="n")
    tela_lateral_scroll = Sistema_barra_rolagem.ScrollFrame(tela_ajuda)
    tela_lateral_scroll.pack(fill="both", expand=True)

    quadro_acoes = ttk.Frame(janela, relief="groove", borderwidth=1, padding=5)
    quadro_acoes.pack(expand=False, fill='both', side='bottom', anchor="center", ipady=40)
    botao_fechar = ttk.Button(quadro_acoes, command=janela.destroy)
    botao_fechar.place(anchor="center", relx=.5, rely=.5, relwidth=0.75)

    padx = 5
    pady = 3
    width = 15
    # endregion

    # region Tela inicial
    tela_ajuda_tela_inicial = ttk.LabelFrame(tela_lateral_scroll.inner, padding=5)
    tela_ajuda_tela_inicial.pack(expand=True, fill="both", anchor="n", padx=5, pady=5)
    # descrição geral
    texto_descricao_tela_inicial = ttk.Label(tela_ajuda_tela_inicial )
    texto_descricao_tela_inicial.grid( column=0, row=0, sticky="w", padx=padx, pady=pady )
    # saudação inicial
    quadro_saudacao = ttk.LabelFrame(tela_ajuda_tela_inicial, padding=5 )
    quadro_saudacao.grid( column=0, row=1, sticky="ew", padx=padx, pady=pady )
    texto_saudacao = ttk.Label(quadro_saudacao)
    texto_saudacao.pack(anchor="w")
    # nome do arquivo
    quadro_arquivo = ttk.LabelFrame(tela_ajuda_tela_inicial, padding=5 )
    quadro_arquivo.grid( column=0, row=2, sticky="ew", padx=padx, pady=pady )
    texto_arquivo = ttk.Label(quadro_arquivo)
    texto_arquivo.pack(anchor="w")
    # quantidade de sapatas
    quadro_quantidade = ttk.LabelFrame(tela_ajuda_tela_inicial, padding=5 )
    quadro_quantidade.grid(column=0, row=3, sticky="ew", padx=padx, pady=pady )
    texto_quantidade = ttk.Label(quadro_quantidade)
    texto_quantidade.pack(anchor="w")
    # nome das sapatas
    quadro_nome_sapatas = ttk.LabelFrame(tela_ajuda_tela_inicial, padding=5 )
    quadro_nome_sapatas.grid( column=0, row=4, sticky="ew", padx=padx, pady=pady )
    texto_nome_sapatas = ttk.Label(quadro_nome_sapatas)
    texto_nome_sapatas.pack(anchor="w")
    # botão avançar
    quadro_avancar = ttk.LabelFrame(tela_ajuda_tela_inicial, padding=5 )
    quadro_avancar.grid(column=0, row=5, sticky="ew", padx=padx, pady=pady )
    texto_avancar = ttk.Label(quadro_avancar)
    texto_avancar.pack(anchor="w")
    # valores padrão
    quadro_padrao = ttk.LabelFrame(tela_ajuda_tela_inicial, padding=5 )
    quadro_padrao.grid(column=0, row=6, sticky="ew", padx=padx, pady=pady )
    texto_padrao = ttk.Label(quadro_padrao)
    texto_padrao.pack(anchor="w")
    # endregion

    # region Tela de dados
    tela_ajuda_tela_dados = ttk.LabelFrame(tela_lateral_scroll.inner,padding=5)
    tela_ajuda_tela_dados.pack(expand=True,fill="both",anchor="n",padx=5,pady=5)

    # descrição geral
    texto_descricao_tela_dados = ttk.Label(tela_ajuda_tela_dados)
    texto_descricao_tela_dados.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)

    # barra lateral
    quadro_barra_lateral = ttk.LabelFrame(tela_ajuda_tela_dados,padding=5)
    quadro_barra_lateral.grid(column=0,row=1,sticky="ew",padx=padx,pady=pady)
    texto_barra_lateral = ttk.Label(quadro_barra_lateral)
    texto_barra_lateral.grid(column=0,row=0,sticky="ew",padx=padx,pady=pady)

    # informações gerais
    quadro_informacoes_gerais = ttk.LabelFrame(quadro_barra_lateral,padding=5)
    quadro_informacoes_gerais.grid(column=0,row=1,sticky="ew",padx=padx,pady=pady)
    texto_informacoes_gerais = ttk.Label(quadro_informacoes_gerais)
    texto_informacoes_gerais.pack(anchor="w")

    # informações das sapatas
    quadro_informacoes_sapatas = ttk.LabelFrame(quadro_barra_lateral,padding=5)
    quadro_informacoes_sapatas.grid(column=0,row=2,sticky="ew",padx=padx,pady=pady)
    texto_informacoes_sapatas = ttk.Label(quadro_informacoes_sapatas)
    texto_informacoes_sapatas.pack(anchor="w")

    # aplicar alterações
    quadro_aplicar_alteracoes = ttk.LabelFrame(quadro_barra_lateral,padding=5)
    quadro_aplicar_alteracoes.grid(column=0,row=3,sticky="ew",padx=padx,pady=pady)
    texto_aplicar_alteracoes = ttk.Label(quadro_aplicar_alteracoes)
    texto_aplicar_alteracoes.pack(anchor="w")

    # notebook
    quadro_notebook = ttk.LabelFrame(tela_ajuda_tela_dados,padding=5)
    quadro_notebook.grid(column=0,row=2,sticky="ew",padx=padx,pady=pady)
    texto_notebook = ttk.Label(quadro_notebook)
    texto_notebook.grid(column=0,row=0,sticky="ew",padx=padx,pady=pady)

    # tela da sapata isolada
    quadro_sapata_isolada = ttk.LabelFrame(quadro_notebook,padding=5)
    quadro_sapata_isolada.grid(column=0,row=1,sticky="ew",padx=padx,pady=pady)
    texto_sapata_isolada = ttk.Label(quadro_sapata_isolada)
    texto_sapata_isolada.grid(column=0,row=0,sticky="ew",padx=padx,pady=pady)

    # seção pilar
    quadro_pilar = ttk.LabelFrame(quadro_sapata_isolada,padding=5)
    quadro_pilar.grid(column=0,row=1,sticky="ew",padx=padx,pady=pady)
    texto_pilar = ttk.Label(quadro_pilar)
    texto_pilar.pack(anchor="w")

    # seção cargas
    quadro_cargas = ttk.LabelFrame(quadro_sapata_isolada,padding=5)
    quadro_cargas.grid(column=0,row=2,sticky="ew",padx=padx,pady=pady)
    texto_cargas = ttk.Label(quadro_cargas)
    texto_cargas.pack(anchor="w")

    # seção materiais
    quadro_materiais = ttk.LabelFrame(quadro_sapata_isolada,padding=5)
    quadro_materiais.grid(column=0,row=3,sticky="ew",padx=padx,pady=pady)
    texto_materiais = ttk.Label(quadro_materiais)
    texto_materiais.pack(anchor="w")

    # seção outros
    quadro_outros = ttk.LabelFrame(quadro_sapata_isolada,padding=5)
    quadro_outros.grid(column=0,row=4,sticky="ew",padx=padx,pady=pady)
    texto_outros = ttk.Label(quadro_outros)
    texto_outros.pack(anchor="w")

    # unidades
    quadro_unidades = ttk.LabelFrame(quadro_sapata_isolada,padding=5)
    quadro_unidades.grid(column=0,row=5,sticky="ew",padx=padx,pady=pady)
    texto_unidades = ttk.Label(quadro_unidades)
    texto_unidades.pack(anchor="w")

    # recomendações
    quadro_recomendacoes = ttk.LabelFrame(quadro_sapata_isolada,padding=5)
    quadro_recomendacoes.grid(column=0,row=6,sticky="ew",padx=padx,pady=pady)
    texto_recomendacoes = ttk.Label(quadro_recomendacoes)
    texto_recomendacoes.pack(anchor="w")

    # tela de dimensionamento
    quadro_dimensionamento = ttk.LabelFrame(quadro_notebook,padding=5)
    quadro_dimensionamento.grid(column=0,row=2,sticky="ew",padx=padx,pady=pady)
    texto_dimensionamento = ttk.Label(quadro_dimensionamento)
    texto_dimensionamento.pack(anchor="w")
    # endregion

    # region Barra de menus
    tela_ajuda_barra_menus = ttk.LabelFrame(tela_lateral_scroll.inner,padding=5)
    tela_ajuda_barra_menus.pack(expand=True,fill="both",anchor="n",padx=5,pady=5)

    # descrição geral
    texto_descricao_barra_menus = ttk.Label(tela_ajuda_barra_menus)
    texto_descricao_barra_menus.grid(column=0,row=0,sticky="w",padx=padx,pady=pady)

    # menu arquivo
    quadro_menu_arquivo = ttk.LabelFrame(tela_ajuda_barra_menus,padding=5)
    quadro_menu_arquivo.grid(column=0,row=1,sticky="ew",padx=padx,pady=pady)
    texto_menu_arquivo = ttk.Label(quadro_menu_arquivo)
    texto_menu_arquivo.grid(column=0,row=0,sticky="ew",padx=padx,pady=pady)

    # novo
    quadro_novo = ttk.LabelFrame(quadro_menu_arquivo,padding=5)
    quadro_novo.grid(column=0,row=1,sticky="ew",padx=padx,pady=pady)
    texto_novo = ttk.Label(quadro_novo)
    texto_novo.pack(anchor="w")

    # abrir
    quadro_abrir = ttk.LabelFrame(quadro_menu_arquivo,padding=5)
    quadro_abrir.grid(column=0,row=2,sticky="ew",padx=padx,pady=pady)
    texto_abrir = ttk.Label(quadro_abrir)
    texto_abrir.pack(anchor="w")

    # salvar
    quadro_salvar = ttk.LabelFrame(quadro_menu_arquivo,padding=5)
    quadro_salvar.grid(column=0,row=3,sticky="ew",padx=padx,pady=pady)
    texto_salvar = ttk.Label(quadro_salvar)
    texto_salvar.pack(anchor="w")

    # sair
    quadro_sair = ttk.LabelFrame(quadro_menu_arquivo,padding=5)
    quadro_sair.grid(column=0,row=4,sticky="ew",padx=padx,pady=pady)
    texto_sair = ttk.Label(quadro_sair)
    texto_sair.pack(anchor="w")

    # menu editar
    quadro_menu_editar = ttk.LabelFrame(tela_ajuda_barra_menus,padding=5)
    quadro_menu_editar.grid(column=0,row=2,sticky="ew",padx=padx,pady=pady)
    texto_menu_editar = ttk.Label(quadro_menu_editar)
    texto_menu_editar.grid(column=0,row=0,sticky="ew",padx=padx,pady=pady)

    # estilos
    quadro_estilos = ttk.LabelFrame(quadro_menu_editar,padding=5)
    quadro_estilos.grid(column=0,row=1,sticky="ew",padx=padx,pady=pady)
    texto_estilos = ttk.Label(quadro_estilos)
    texto_estilos.pack(anchor="w")

    # idioma
    quadro_idioma = ttk.LabelFrame(quadro_menu_editar,padding=5)
    quadro_idioma.grid(column=0,row=2,sticky="ew",padx=padx,pady=pady)
    texto_idioma = ttk.Label(quadro_idioma)
    texto_idioma.pack(anchor="w")

    # menu ajuda
    quadro_menu_ajuda = ttk.LabelFrame(tela_ajuda_barra_menus,padding=5)
    quadro_menu_ajuda.grid(column=0,row=3,sticky="ew",padx=padx,pady=pady)
    texto_menu_ajuda = ttk.Label(quadro_menu_ajuda)
    texto_menu_ajuda.grid(column=0,row=0,sticky="ew",padx=padx,pady=pady)

    # ajuda
    quadro_ajuda = ttk.LabelFrame(quadro_menu_ajuda,padding=5)
    quadro_ajuda.grid(column=0,row=1,sticky="ew",padx=padx,pady=pady)
    texto_ajuda = ttk.Label(quadro_ajuda)
    texto_ajuda.pack(anchor="w")

    # sobre
    quadro_sobre = ttk.LabelFrame(quadro_menu_ajuda,padding=5)
    quadro_sobre.grid(column=0,row=2,sticky="ew",padx=padx,pady=pady)
    texto_sobre = ttk.Label(quadro_sobre)
    texto_sobre.pack(anchor="w")

    # observação final
    quadro_operacao = ttk.LabelFrame(tela_ajuda_barra_menus,padding=5)
    quadro_operacao.grid(column=0,row=4,sticky="ew",padx=padx,pady=pady)
    texto_operacao = ttk.Label(quadro_operacao)
    texto_operacao.pack(anchor="w")
    # endregion


    atualizar_ajuda()
