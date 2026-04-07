


def salvar(pular: bool, dicio_dados: dict) -> bool:

    # conteúdo do arquivo
    dados = {
        'arquivo': nome_arquivo.get() + '.json' if nome_arquivo.get() != '' else 'Sem título.json'
    }

    sapata_1: dict = {}
    sapata_2: dict = {}
    sapata_3: dict = {}
    sapata_4: dict = {}
    sapata_5: dict = {}
    sapatas = [sapata_1, sapata_2, sapata_3, sapata_4, sapata_5]

    for i in range(min(len(entradas_vars), len(sapatas))):
        nome = entradas_vars[i].get() if entradas_vars[i].get() != '' else f'Sapata {i + 1}'
        sapatas[i].update({'nome': nome})
        dados.update({f'sapata {i + 1}': sapatas[i]})

    # cria ou reescreve arquivo público
    if pular:
        dados.update({'local do arquivo': ''})
        with open(dados['arquivo'], 'w', encoding='utf-8') as arquivo_json:
            json.dump(dados, arquivo_json, indent=4, ensure_ascii=False)
        return True

    # cria ou reescreve arquivo com nome privado
    else:
        caminho_arquivo: str = filedialog.asksaveasfilename(
            title='Salvar',
            filetypes=[("Arquivo json", "*.json"), ("Todos os arquivos", "*.*")],
            defaultextension='*.json',
            confirmoverwrite=True,
            initialfile=dados['arquivo']
        )
        if not caminho_arquivo:
            messagebox.showwarning("Aviso", "Salve o arquivo!")
            return False
        else:
            dados.update({'local do arquivo': caminho_arquivo})
            try:
                with open(dados['local do arquivo'], 'w', encoding='utf-8') as arquivo_json:
                    json.dump(dados, arquivo_json, indent=4, ensure_ascii=False)
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao salvar:\n{e}")
                return False
        return True
