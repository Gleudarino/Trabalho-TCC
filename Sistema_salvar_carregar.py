# geral
import tkinter
from tkinter import messagebox, filedialog
import json
from typing import Any

# variaveis globais
dados_salvos: Any = {}


def atualizar_dados(dados_salvar: dict):
    global dados_salvos

    dados_salvos = dados_salvar
    return dados_salvos


def salvar_arquivo(pular: bool = False):
    global dados_salvos

    # cria ou reescreve arquivo público
    if pular:
        dados_salvos["info_arquivo"].update({'local_arquivo': ''})
        with open(dados_salvos['info_arquivo']['nome_do_arquivo'], 'w', encoding='utf-8') as arquivo_json:
            json.dump(dados_salvos, arquivo_json, indent=4, ensure_ascii=False)
        return True

    # cria ou reescreve arquivo com nome privado
    else:
        caminho_arquivo: str = tkinter.filedialog.asksaveasfilename(
            title='Salvar',
            filetypes=[("Arquivo json", "*.json"), ("Todos os arquivos", "*.*")],
            defaultextension='.json',
            confirmoverwrite=True,
            initialfile=dados_salvos['info_arquivo']['nome_do_arquivo']
        )
        if not caminho_arquivo:
            tkinter.messagebox.showwarning("Aviso", "Salve o arquivo!")
            return False
        else:
            dados_salvos["info_arquivo"].update({'local_arquivo': caminho_arquivo})
            try:
                with open(dados_salvos["info_arquivo"]['local_arquivo'], 'w', encoding='utf-8') as arquivo_json:
                    json.dump(dados_salvos, arquivo_json, indent=4, ensure_ascii=False)
            except Exception as e:
                tkinter.messagebox.showerror("Erro", f"Erro ao salvar:\n{e}")
                return False
        return True


def abrir_arquivo() -> dict | None:
    global dados_salvos

    caminho_arquivo = tkinter.filedialog.askopenfilename(
        title='Abrir',
        filetypes=[("Arquivo json", "*.json"), ("Todos os arquivos", "*.*")]
    )
    # usuário cancelou
    if not caminho_arquivo:
        tkinter.messagebox.showwarning("Aviso", "Nenhum arquivo selecionado!")
        return None

    try:
        with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo_json:
            dados_salvos = json.load(arquivo_json)
        return dados_salvos
    except Exception as e:
        tkinter.messagebox.showerror(
            "Erro",
            f"Erro ao abrir arquivo:\n{e}"
        )
        return None






