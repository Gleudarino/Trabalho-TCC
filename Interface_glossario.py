import tkinter as tk
from tkinter import ttk, TclError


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



def glossario(root: tk.Tk | tk.Toplevel, traducao) -> None:
    # criação da janela
    janela = tk.Toplevel(root)
    janela.resizable(False, False)
    janela.transient(root)
    janela.grab_set()
    posicao(root, janela, 540, 240)

    # region sistema de tradução
    def atualizar_glossario():
        try:
            janela.title(traduzir("tela_glossario.glossario"))
        except TclError:
            pass

    tradutor = traducao
    traduzir = tradutor.traduzir
    # endregion

    # frame principal
    quadro_principal = ttk.Frame(janela, padding=15)
    quadro_principal.pack(expand=True, fill="both")

    # título
    texto_titulo = ttk.Label(quadro_principal)
    texto_titulo.pack(anchor="center", side="top")
    # autor
    texto_autor = ttk.Label(quadro_principal)
    texto_autor.pack(anchor="center")
    # descrição
    texto_descricao = ttk.Label(quadro_principal, justify="center")
    texto_descricao.pack(anchor="center", pady=(50, 0))
    # botão fechar
    botao_fechar = ttk.Button(quadro_principal, command=janela.destroy)
    botao_fechar.pack(anchor="center", side="bottom")

    atualizar_glossario()