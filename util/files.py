import json
import zipfile
import io
import requests
from tkinter import filedialog, messagebox
import os
import re
from util.debug import print_debug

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


def pegar_JSON_via_web(url):
    if url is None or url.strip() == "":
        return False, None, "URL não informada."

    try:
        response = requests.get(url)
        response.raise_for_status() 
        
        content_type = response.headers.get('Content-Type', '').lower()
        texto_resposta = response.text.strip()

        if re.search(r'<html|<!doctype\s+html', texto_resposta, re.IGNORECASE):
            match = re.search(r'/d/([a-zA-Z0-9-_]+)', url_drive)
            
            if not match:
                return False, None, "ID do arquivo não encontrado na URL fornecida."
                
            file_id = match.group(1)
            
            url_direta = f"https://drive.google.com/uc?export=download&id={file_id}"
            
            response = requests.get(url_direta)
            
            if not response.status_code == 200:
                print_debug(f"Erro ao acessar o Drive. Código de status: {response.status_code}")
                return False, None, "Erro ao acessar o Google Drive."

            return False, None, "O endereço fornecido retornou uma página HTML em vez de um arquivo JSON. Certifique-se de que a URL aponta diretamente para o arquivo JSON bruto."
            
        dados_importados = response.json()

        return True, dados_importados, "Dados importados com sucesso!"

    except requests.exceptions.RequestException as e:
        if str(e).__contains__("401"):
            return False, None, "Acesso negado. Verifique as credenciais ou permissões para acessar o endereço."
        
        print_debug(f"Erro ao acessar o endereço web: {e}")
        return False, None, f"Não foi possível acessar o endereço fornecido."
        
    except json.JSONDecodeError:
        return False, None, "O formato dos dados não é um JSON válido."

def pegar_JSON_via_diretorio(diretorio_inicial):
    if diretorio_inicial is None or diretorio_inicial.strip() == "":
        diretorio_inicial = os.getcwd()

    caminho_arquivo = filedialog.askopenfilename(
        initialdir=diretorio_inicial,
        title="Selecione o arquivo JSON para importação",
        filetypes=[("Arquivos JSON", "*.json"), ("Todos os arquivos", "*.*")]
    )
    
    if not caminho_arquivo:
        return False, None, "Importação cancelada pelo usuário."
    
    try:
        nome_arquivo = os.path.basename(caminho_arquivo)

        with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
            dados = json.load(arquivo)
        return True, dados, f"Arquivo [{nome_arquivo}] carregado com sucesso!"
        
    except json.JSONDecodeError:
        return False, None, "O arquivo selecionado não contém um formato JSON válido."
    except Exception as e:
        return False, None, f"Erro ao abrir e ler o arquivo: {str(e)}"