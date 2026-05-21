import mysql.connector
import requests
from mysql.connector import Error
from database.connection import get_connection 

def cadastrar_livro(titulo, autor, genero, usuario_id, total_paginas):
    if not titulo and not autor and not genero and not total_paginas:
        return False, "Preencha todos os campos do livro."

    if not titulo:
        return False, "Titulo não informado."

    if not autor:
        return False, "Autor não informado."

    if not genero:
        return False, "Gênero não informado."

    if not total_paginas or not str(total_paginas).isdigit() or int(total_paginas) <= 0:
        return False, "Total de páginas inválido."

    if any(caractere.isdigit() for caractere in autor):
        return False, "O nome do autor não pode conter números."

    if any(caractere.isdigit() for caractere in genero):
        return False, "O gênero não pode conter números."

    conexao = get_connection()
    if not conexao:
        return False, "Não foi possível conectar ao banco de dados."
    
    cursor = conexao.cursor()
    
    try:
        sql = "SELECT * FROM livros WHERE titulo = %s AND id_usuario = %s AND autor = %s AND genero = %s"
        cursor.execute(sql, (titulo, usuario_id, autor, genero))
        resultado = cursor.fetchone()
        if resultado:
            cursor.fetchall()  # Consome quaisquer resultados restantes para evitar erros
            return False, "Livro já cadastrado."

        sql = "INSERT INTO livros (titulo, autor, genero, id_usuario, total_paginas) VALUES (%s, %s, %s, %s, %s)"
        valores = (titulo, autor, genero, usuario_id, total_paginas)
        cursor.execute(sql, valores)
        conexao.commit()

        id_livro_novo = cursor.lastrowid  
        
        return id_livro_novo, f"\"{titulo}\" cadastrado com sucesso." 
    except Error as erro:
        return False, "Erro ao cadastrar livro."
    finally:
        cursor.close()
        conexao.close()

def listar_livros_usuario(id_usuario):
    from database.connection import get_connection
    from mysql.connector import Error
    
    conn = get_connection()
    if not conn:
        return False, [], "Não foi possível conectar ao banco de dados."
        
    try:
        cursor = conn.cursor(dictionary=True)

        sql = """
            SELECT 
                l.id AS id_livro, l.titulo, l.autor, l.genero, l.total_paginas,
                p.paginas_lidas, p.nota, p.comentario, l.origem, u.usuario
            FROM livros l
            LEFT JOIN progresso p ON l.id = p.id_livro
            LEFT JOIN Usuarios u ON l.id_usuario = u.id
            WHERE l.id_usuario = %s
        """
        
        cursor.execute(sql, (id_usuario,))
        livros = cursor.fetchall()
        return True, livros, "Livros listados com sucesso!"
        
    except Error as e:
        return False, [], f"Erro ao listar livros: {e}"
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

def excluir_livro(livro_id):
    conexao = get_connection()
    if not conexao:
        return False, "Não foi possível conectar ao banco de dados."
    
    cursor = conexao.cursor()
    try:
        sql = "DELETE FROM livros WHERE id = %s"
        cursor.execute(sql, (livro_id,))
        conexao.commit()
        return True, "Livro excluido com sucesso!"
    except Error as erro:
        return False, f"Erro ao excluir livro: {erro}"
    finally:
        cursor.close()
        conexao.close()

def salvar_ou_atualizar_progresso(livro_id, paginas_lidas, nota, comentario):
    conexao = get_connection()
    if not conexao:
        return False, "Não foi possível conectar ao banco de dados."

    if not str(nota).isdigit() or int(nota) < 0 or int(nota) > 5:
        return False, "Nota deve ser um número entre 0 e 5."

    if len(comentario) > 15000:
        return False, "Comentário muito longo. Máximo de 15.0000 caracteres."
    
    cursor = conexao.cursor()
    try:
        sql = "SELECT total_paginas FROM livros WHERE id = %s"
        cursor.execute(sql, (livro_id,))
        resultado = cursor.fetchone()
        if not resultado:
            return False, "Livro não encontrado."

        total_paginas = resultado[0]

        if not str(paginas_lidas).isdigit() or int(paginas_lidas) < 0 or int(paginas_lidas) > total_paginas:
            return False, "Número de páginas lidas inválido."

        sql = """
            INSERT INTO progresso (id_livro, paginas_lidas, nota, comentario)
            VALUES (%s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
                paginas_lidas = VALUES(paginas_lidas),
                nota = VALUES(nota),
                comentario = VALUES(comentario)
        """
        valores = (livro_id, paginas_lidas, nota, comentario)
        cursor.execute(sql, valores)
        conexao.commit()
        return True, "Progresso atualizado com sucesso!"
    except Error as erro:
        return False, f"Erro ao atualizar progresso da leitura: {erro}"
    finally:
        cursor.close()
        conexao.close()

def importar_dados_da_web(url, id_usuario):
    try:
        response = requests.get(url)
        response.raise_for_status() 
        dados_importados = response.json()
    except requests.exceptions.RequestException as e:
        return False, f"Erro ao acessar o endereço web: {e}"
    except ValueError:
        return False, "O arquivo baixado não está em um formato JSON válido."

    conn = get_connection()
    if not conn:
        return False, "Erro ao conectar com o banco de dados."

    try:
        cursor = conn.cursor()
        
        nome_arquivo = url.split("/")[-1] or "importacao_web.json"

        sql_importacao = """
            INSERT INTO importacao (nome_arquivo, id_usuario) 
            VALUES (%s, %s)
        """
        cursor.execute(sql_importacao, (nome_arquivo, id_usuario))
        id_importacao_gerado = cursor.lastrowid # Recupera o ID gerado

        for item in dados_importados:
            sql_livro = """
                INSERT INTO livros (titulo, autor, genero, id_usuario, total_paginas, origem) 
                VALUES (%s, %s, %s, %s, %s, 'Importacao')
            """
            cursor.execute(sql_livro, (
                item.get('titulo', 'Desconhecido'),
                item.get('autor', 'Desconhecido'),
                item.get('genero', 'Indefinido'),
                id_usuario,
                item.get('total_paginas', 0)
            ))
            id_livro_gerado = cursor.lastrowid

            sql_detalhes = """
                INSERT INTO importacaoDetalhes (id_importacao, id_livro) 
                VALUES (%s, %s)
            """
            cursor.execute(sql_detalhes, (id_importacao_gerado, id_livro_gerado))

        conn.commit()
        return True, f"Importação concluída! {len(dados_importados)} livros adicionados."

    except Error as e:
        conn.rollback() 
        return False, f"Erro no banco de dados durante a importação: {e}"
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()