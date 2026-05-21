import json
import zipfile
import io
from tkinter import filedialog, messagebox

def converter_livros_para_json(lista_livros):
    try:
        conteudo_json = json.dumps(lista_livros, ensure_ascii=False, indent=4)
        return True, conteudo_json, "Livros convertidos para JSON com sucesso!"
    except Exception as e:
        return False, None, f"Erro ao converter livros para JSON: {e}"

def salvar_json_em_zip(conteudo_json, usuario="usuario"):
    nome_sugerido = f"exportacao_livros_{usuario}.zip"
    caminho_arquivo = filedialog.asksaveasfilename(
        defaultextension=".zip",
        filetypes=[("Arquivo ZIP", "*.zip")],
        initialfile=nome_sugerido,
        title="Salvar Exportação"
    )

    if not caminho_arquivo:
        return False, "Exportação cancelada pelo usuário."

    try:
        with zipfile.ZipFile(caminho_arquivo, 'w', zipfile.ZIP_DEFLATED) as zip_file:
            zip_file.writestr('livros.json', conteudo_json)
        return True, "Arquivo exportado com sucesso!"
    except Exception as e:
        return False, f"Erro ao gerar arquivo ZIP: {e}"