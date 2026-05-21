import mysql.connector
from mysql.connector import Error
from config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME

def get_connection():
    try:
        connection = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"Erro ao conectar ao MySQL: {e}")
        return None

def inicializar_banco():
    try:
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD
        )
        cursor = conn.cursor()
        
        # 1. Cria o banco de dados
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
        cursor.execute(f"USE {DB_NAME}")
        print(f"Banco de dados '{DB_NAME}' verificado/criado com sucesso.")

        # 2. Criação da Tabela de Usuários
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id      INT AUTO_INCREMENT PRIMARY KEY,
                usuario VARCHAR(50) NOT NULL UNIQUE,
                senha   VARCHAR(255) NOT NULL
            ) ENGINE=InnoDB;
        """)

        # 3. Criação da Tabela de Livros
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS livros (
                id              INT AUTO_INCREMENT PRIMARY KEY,
                titulo          VARCHAR(150) NOT NULL,
                autor           VARCHAR(100) NOT NULL,
                genero          VARCHAR(50),
                total_paginas   INT NOT NULL,
                id_usuario      INT NOT NULL,
                origem          VARCHAR(20) DEFAULT 'usuario',
                FOREIGN KEY (id_usuario) REFERENCES usuarios(id) ON DELETE CASCADE
            ) ENGINE=InnoDB;
        """)

        # 4. Criação da Tabela de Progresso e Avaliação
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS progresso (
                id              INT AUTO_INCREMENT PRIMARY KEY,
                id_livro        INT NOT NULL UNIQUE,
                paginas_lidas   INT DEFAULT 0,
                nota            INT DEFAULT NULL,
                comentario      TEXT,
                FOREIGN KEY (id_livro) REFERENCES livros(id) ON DELETE CASCADE
            ) ENGINE=InnoDB;
        """)
        
        # 5. Criação das Tabelas de Importação
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS importacao (
                id              INT AUTO_INCREMENT PRIMARY KEY,
                nome_arquivo    VARCHAR(255) NOT NULL UNIQUE,
                id_usuario      INT NOT NULL,
                dt_importacao   TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (id_usuario) REFERENCES usuarios(id) ON DELETE CASCADE
            ) ENGINE=InnoDB;
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS importacaoDetalhes (
                id              INT AUTO_INCREMENT PRIMARY KEY,
                id_importacao   VARCHAR(255) NOT NULL UNIQUE,
                id_livro        INT NOT NULL,
                FOREIGN KEY (id_livro) REFERENCES livros(id) ON DELETE CASCADE
            ) ENGINE=InnoDB;
        """)

        conn.commit()
        cursor.close()
        conn.close()

    except Error as e:
        print(f"Erro ao configurar o banco de dados: {e}")

def resetar_banco():
    conn = get_connection()
    if not conn:
        print("Não foi possível conectar para resetar o banco de dados.")
        return

    try:
        cursor = conn.cursor()

        print("Iniciando remoção das tabelas...")

        # Desativar a verificação de FK garante que não haverá erros de constraint
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0;")

        cursor.execute("DROP TABLE IF EXISTS progresso;")
        print("Tabela 'progresso' removida (se existia).")

        cursor.execute("DROP TABLE IF EXISTS livros;")
        print("Tabela 'livros' removida (se existia).")

        cursor.execute("DROP TABLE IF EXISTS usuarios;")
        print("Tabela 'usuarios' removida (se existia).")

        # Reativar a verificação de FK
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1;")

        conn.commit()
        print("Todas as tabelas foram resetadas com sucesso!")

    except Error as e:
        print(f"Erro ao resetar as tabelas: {e}")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()