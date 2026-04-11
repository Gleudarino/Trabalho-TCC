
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
def validar_numero(texto: str, permitir_negativo: bool = True) -> bool:
    # proibe espaços
    if " " in texto:
        return False
    # permite vazio e símbolo de menos
    if texto == "" or (texto == "-" and permitir_negativo):
        return True
    # tenta transformar em float
    try:
        float(texto)
        return True
    except ValueError:
        return False

