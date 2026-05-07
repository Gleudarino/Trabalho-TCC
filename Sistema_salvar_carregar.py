# geral
import tkinter
from tkinter import messagebox, filedialog
import json
from typing import Any


def salvar_arquivo(pular: bool, dados: dict) -> bool:

    # cria ou reescreve arquivo público
    if pular:
        dados.update({'local do arquivo': ''})
        with open(dados['arquivo'], 'w', encoding='utf-8') as arquivo_json:
            json.dump(dados, arquivo_json, indent=4, ensure_ascii=False)
        return True

    # cria ou reescreve arquivo com nome privado
    else:
        caminho_arquivo: str = tkinter.filedialog.asksaveasfilename(
            title='Salvar',
            filetypes=[("Arquivo json", "*.json"), ("Todos os arquivos", "*.*")],
            defaultextension='*.json',
            confirmoverwrite=True,
            initialfile=dados['arquivo']
        )
        if not caminho_arquivo:
            tkinter.messagebox.showwarning("Aviso", "Salve o arquivo!")
            return False
        else:
            dados.update({'local do arquivo': caminho_arquivo})
            try:
                with open(dados['local do arquivo'], 'w', encoding='utf-8') as arquivo_json:
                    json.dump(dados, arquivo_json, indent=4, ensure_ascii=False)
            except Exception as e:
                tkinter.messagebox.showerror("Erro", f"Erro ao salvar:\n{e}")
                return False
        return True


dados_salvos: Any = {}

class Salvar_informacoes:
    def __init__(self, dados_salvar: dict) -> None:
        global dados_salvos
        dados_salvos = dados_salvar
        self.retornar()

    def retornar(self):
        return dados_salvos
    # print(dados_salvos)
    # print('Salvando arquivo...')

