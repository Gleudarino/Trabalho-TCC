import tkinter
from tkinter import *
from tkinter import ttk
from typing import Any


#Fontes globais
fontes_disponiveis = None
fonte_titulo = None
fonte_titulo_local = None
fonte_padrao = None
fonte_padrao_negrito = None

#Estilos globais
estilo = None
estilo_atual = None
estilos_disponiveis = None


# centro de menus
def barra_de_menu(root) -> None:
    #cria a barra de menu
    barra_menu = tkinter.Menu(root)
    root.config(menu=barra_menu)

    #cria os menus
    arquivo = tkinter.Menu(barra_menu, tearoff=0)
    arquivo.add_command(label='Novo')
    arquivo.add_command(label='Abrir')
    arquivo.add_command(label='Salvar     Ctrl+S')
    arquivo.add_command(label='Salvar como...')
    arquivo.add_separator()
    arquivo.add_command(label='Sair', command=root.quit)
    barra_menu.add_cascade(label='Arquivo', menu=arquivo)

    editar = tkinter.Menu(barra_menu, tearoff=0)
    editar.add_command(label='Unidades', command=lambda: unidades(root))
    editar.add_command(label='Estilos', command=lambda: estilos(root))
    barra_menu.add_cascade(label='Editar', menu=editar)

    ajuda = tkinter.Menu(barra_menu, tearoff=0)
    ajuda.add_command(label='Ajuda', command=lambda: assistencia(root))
    ajuda.add_command(label='Glossário', command=lambda: glossario(root))
    ajuda.add_separator()
    ajuda.add_command(label='Sobre', command=lambda: sobre(root))
    barra_menu.add_cascade(label='Ajuda', menu=ajuda)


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

def icone(janela) -> None:
    """
    from PIL import Image, ImageTk
    import os

    caminho_base = os.path.abspath(os.path.dirname(__file__))
    caminho_icone = os.path.join(caminho_base, "Imagens", "Icone.png")
    imagem = Image.open(caminho_icone)
    icon_app = ImageTk.PhotoImage(imagem)
    janela.iconphoto(True, icon_app)
    """
    janela.iconbitmap("icone.png")


# itens do menu ajuda
def glossario(root) -> None:
    janela = Toplevel(root)
    janela.title("Glossário")
    posicao(root, janela, 400, 300)
    icone(janela)

    ttk.Label(janela, text="Glossário atualmente indisponível.").pack(anchor="w", padx=10, pady=5)
    ttk.Label(janela, text="").pack(anchor="w", padx=10, pady=5)
    ttk.Label(janela, text="").pack(anchor="w", padx=10, pady=5)

def assistencia(root) -> None:
    janela = Toplevel(root)
    janela.title("Ajuda")
    posicao(root, janela, 400, 300)
    icone(janela)

    ttk.Label(janela, text="Ajuda atualmente indisponível.").pack(anchor="w", padx=10, pady=5)
    ttk.Label(janela, text="").pack(anchor="w", padx=10, pady=5)
    ttk.Label(janela, text="").pack(anchor="w", padx=10, pady=5)

def sobre(root) -> None:
    janela = Toplevel(root)
    janela.title("Ajuda")
    posicao(root, janela, 400, 300)
    icone(janela)

    ttk.Label(janela, text="Sobre atualmente indisponível.").pack(anchor="w", padx=10, pady=5)
    ttk.Label(janela, text="").pack(anchor="w", padx=10, pady=5)
    ttk.Label(janela, text="").pack(anchor="w", padx=10, pady=5)


# itens do menu editar
def unidades(root: Any, inicializando: bool = False) -> None | list[str | int]:
    # unid. comprimento, unid. força, unid. bitola, unid. momento, unid. tensão
    unidades_definidas: list[str] = ['cm', 'kN', 'mm', 'kN.cm', 'kN/cm²']
    casas_decimais: int = 4

    # ao iniciar o programa
    if inicializando:
        # enviar as alterações
        #import Sapata
        #Sapata.definir_unidades(unidades_definidas, casas_decimais)
        pass

    # ao comando do usuário
    else:
        janela = Toplevel(root)
        janela.title("Ajuda")
        posicao(root, janela, 400, 300)
        icone(janela)

        ttk.Label(janela, text="Unidades atualmente indisponível.").pack(anchor="w", padx=10, pady=5)
        ttk.Label(janela, text="").pack(anchor="w", padx=10, pady=5)
        ttk.Label(janela, text="").pack(anchor="w", padx=10, pady=5)

def estilos(root, inicializando: bool = False) -> None:
    global estilo, estilo_atual, estilos_disponiveis
    global fontes_disponiveis, fonte_titulo, fonte_titulo_local, fonte_padrao, fonte_padrao_negrito

    import tkinter.font

    def aplicar_fontes_em_widgets():
        # aplica as fontes definidas nos widgets ttk, se o estilo já estiver inicializado
        if estilo:
            estilo.configure("TLabel", font=fonte_padrao)
            estilo.configure("TButton", font=fonte_padrao)
            estilo.configure("TCombobox", font=fonte_padrao)
            estilo.configure("TEntry", font=fonte_padrao)
            estilo.configure("Treeview", font=fonte_padrao)
            estilo.configure("TLabelframe.Label", font=fonte_titulo_local)

    # ao iniciar o programa
    if inicializando:
        estilo = ttk.Style(root)
        estilo_atual = str(estilo.theme_use())
        estilos_disponiveis = list(estilo.theme_names())
        estilos_disponiveis.sort()

        # estilo para deixar as abas mais bonitas na vertical
        estilo.layout("Tab",
            [('Notebook.tab', {'sticky': 'nswe', 'children':
                [('Notebook.padding', {'side': 'top', 'sticky': 'nswe', 'children':
                    [('Notebook.label', {'side': 'top', 'sticky': ''})],
                })],
            })]
        )
        estilo.configure("TNotebook.Tab", padding=10, anchor="center", width=10)

        # definindo fontes
        fontes_disponiveis = list(tkinter.font.families())
        fontes_disponiveis.sort()
        fonte_titulo = tkinter.font.Font(root=root, family="Segoe UI", size=12, weight="bold")
        fonte_titulo_local = tkinter.font.Font(root=root, family="Segoe UI", size=10, weight="bold")
        fonte_padrao = tkinter.font.Font(root=root, family="Segoe UI", size=9)
        fonte_padrao_negrito = tkinter.font.Font(root=root, family="Segoe UI", size=9, weight="bold")

        aplicar_fontes_em_widgets()

    # ao comando do usuário
    else:
        # configurações da janela
        janela = Toplevel(root)
        janela.title("Estilos")
        posicao(root, janela, 480, 360)
        icone(janela)
        janela.resizable(False, False)

        # estrutura da janela
        frame0 = ttk.Frame(janela)
        frame0.pack(expand=True, fill="both")
        frame1 = ttk.Frame(frame0)
        frame1.pack(fill="x", anchor="n", side="top", padx=75, pady=5)
        frame2 = ttk.Labelframe(frame0, text="Exemplos")
        frame2.pack(fill="x", anchor="n", side="top", padx=100, pady=5)
        frame3 = ttk.Frame(frame0)
        frame3.pack(fill="x", anchor="s", side="bottom", padx=50, pady=5)

        ttk.Label(janela, text="Estilos", font=fonte_titulo).pack(before=frame1, side="top", padx=10, pady=5)

        # widgets de seleção
        frame1.grid_columnconfigure(0, weight=1)
        frame1.grid_columnconfigure(1, weight=1)

        tema_nome = ttk.Label(frame1, text="Tema:")
        tema_nome.grid(column=0, row=1, padx=10, pady=5)
        selecao_tema = ttk.Combobox(frame1, values=estilos_disponiveis, state="readonly", width=20)
        selecao_tema.grid(column=1, row=1, padx=10, pady=5)
        selecao_tema.set(str(estilo.theme_use()))

        fonte_nome = ttk.Label(frame1, text="Fonte")
        fonte_nome.grid(column=0, row=2, padx=10, pady=5)
        selecao_fonte = ttk.Combobox(frame1, values=fontes_disponiveis, state="readonly", width=20)
        selecao_fonte.grid(column=1, row=2, padx=10, pady=5)
        selecao_fonte.set(fonte_padrao.actual("family"))

        # widgets de teste
        texto = "Texto"
        frame2.grid_columnconfigure(0, weight=1)

        label = ttk.Label(frame2, text=texto, anchor="n")
        label.grid(column=0, row=0, padx=5, pady=5, sticky="we")
        botao = ttk.Button(frame2, text=texto)
        botao.grid(column=0, row=1, padx=5, pady=5, sticky="we")
        entry = ttk.Entry(frame2, justify="center")
        entry.grid(column=0, row=2, padx=5, pady=5, sticky="we")

        # widgets de confirmação
        frame3.grid_columnconfigure(0, weight=1)
        frame3.grid_columnconfigure(1, weight=1)
        frame3.grid_columnconfigure(2, weight=1)

        # Atualiza os exemplos
        def alteracoes(event):
            # tema
            novo_tema = selecao_tema.get()
            estilo.theme_use(selecao_tema.get())

            # fonte
            nova_fonte = selecao_fonte.get()
            label.configure(font=tkinter.font.Font(root=root, family=nova_fonte))  # altera direto no named font
            estilo.configure("Custom.TButton", font=nova_fonte)
            botao.configure(style="Custom.TButton")
            entry.configure(font=tkinter.font.Font(root=root, family=nova_fonte))

        def confirmacao(aplicar: bool, cancelar: bool):
            if aplicar:
                # alterar a fonte
                nova_fonte = selecao_fonte.get()
                fonte_padrao.config(family=nova_fonte)
                fonte_padrao_negrito.config(family=nova_fonte)
                fonte_titulo.config(family=nova_fonte)
                fonte_titulo_local.config(family=nova_fonte)

                aplicar_fontes_em_widgets()
            if cancelar:
                if not aplicar:
                    estilo.theme_use(estilo_atual)
                janela.destroy()


        botao_ok = ttk.Button(frame3, text="OK", command=lambda: confirmacao(True, True))
        botao_ok.grid(column=0, row=0, padx=5)
        botao_aplicar = ttk.Button(frame3, text="Aplicar", command=lambda: confirmacao(True, False))
        botao_aplicar.grid(column=1, row=0, padx=5)
        botao_cancelar = ttk.Button(frame3, text="Cancelar", command=lambda: confirmacao(False, True))
        botao_cancelar.grid(column=2, row=0, padx=5)

        selecao_tema.bind("<<ComboboxSelected>>", alteracoes)
        selecao_fonte.bind("<<ComboboxSelected>>", alteracoes)



#define caracteres permitidos
def validar_texto(texto: str) -> bool:
    # símbolos proibidos
    proibido: list[str] = ['<', '>', ':', '"', '/', '|', '*', '?', '\\']
    for simbolo in proibido:
        if simbolo in texto:
            return False
    else:
        return True

#define números permitidos
def validar_numero(texto: str) -> bool:
    # proibe espaços
    if " " in texto:
        return False
    # permite vazio e símbolo de menos
    if texto == "" or texto == "-":
        return True
    # tenta transformar em float
    try:
        float(texto)
        return True
    except ValueError:
        return False

