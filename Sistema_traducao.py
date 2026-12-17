# geral
import json, os, sys


def caminho_relativo(caminho):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, caminho)


class Tradutor:
    def __init__(self, idioma="pt"):
        self.idioma = idioma
        self.dados = {}
        self.observadores = []
        self.carregar()

    def carregar(self):
        caminho = caminho_relativo(
            os.path.join("idiomas", f"{self.idioma}.json")
        )
        with open(caminho, encoding="utf-8") as f:
            self.dados = json.load(f)

    def traduzir(self, chave):
        partes = chave.split(".")
        valor = self.dados
        try:
            for p in partes:
                valor = valor[p]
            return valor
        except KeyError:
            return chave

    def mudar_idioma(self, novo_idioma):
        self.idioma = novo_idioma
        self.carregar()
        self.notificar()

    def registrar(self, callback):
        self.observadores.append(callback)

    def notificar(self):
        for callback in self.observadores:
            callback()

