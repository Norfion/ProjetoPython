import mysql.connector
from mysql.connector import Error
from util.debug import print_debug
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
        print_debug(f"Erro ao conectar ao MySQL: {e}")
        return None

def inicializar_banco():
    # Variável para rastrear exatamente onde o código parou
    etapa_atual = "Inicialização do script"
    
    try:
        etapa_atual = "Conectar ao servidor MySQL"
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD
        )
        cursor = conn.cursor()
        
        # 1. Cria o banco de dados
        etapa_atual = f"Criar/Acessar o banco de dados '{DB_NAME}'"
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
        cursor.execute(f"USE {DB_NAME}")
        print_debug(f"Banco de dados '{DB_NAME}' verificado/criado com sucesso.")

        # 2. Criação da Tabela de Usuários
        etapa_atual = "Criar tabela 'usuarios'"
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id_usuario      INT AUTO_INCREMENT PRIMARY KEY,
                usuario         VARCHAR(50) NOT NULL UNIQUE,
                senha           VARCHAR(255) NOT NULL
            ) ENGINE=InnoDB;
        """)
        print_debug("Tabela 'usuarios' verificada/criada com sucesso.")

        # 3. Criação da Tabela de Livros
        etapa_atual = "Criar tabela 'livros'"
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS livros (
                id_livro        INT AUTO_INCREMENT PRIMARY KEY,
                titulo          VARCHAR(150) NOT NULL,
                autor           VARCHAR(100) NOT NULL,
                genero          VARCHAR(50),
                total_paginas   INT NOT NULL,
                id_usuario      INT NOT NULL,
                origem          VARCHAR(20) DEFAULT 'usuario',
                FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario) ON DELETE CASCADE
            ) ENGINE=InnoDB;
        """)
        print_debug("Tabela 'livros' verificada/criada com sucesso.")

        # 4. Criação da Tabela de Progresso e Avaliação
        etapa_atual = "Criar tabela 'progresso'"
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS progresso (
                id_progresso    INT AUTO_INCREMENT PRIMARY KEY,
                id_livro        INT NOT NULL UNIQUE,
                paginas_lidas   INT DEFAULT 0,
                nota            INT DEFAULT NULL,
                comentario      TEXT,
                FOREIGN KEY (id_livro) REFERENCES livros(id_livro) ON DELETE CASCADE
            ) ENGINE=InnoDB;
        """)
        print_debug("Tabela 'progresso' verificada/criada com sucesso.")

        # 5. Criação das Tabelas de Importação
        etapa_atual = "Criar tabela 'importacao'"
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS importacao (
                id_importacao   INT AUTO_INCREMENT PRIMARY KEY,
                nome_arquivo    VARCHAR(255) NOT NULL,
                id_usuario      INT NOT NULL,
                dt_importacao   TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario) ON DELETE CASCADE
            ) ENGINE=InnoDB;
        """)
        print_debug("Tabela 'importacao' verificada/criada com sucesso.")

        etapa_atual = "Criar tabela 'importacaoDetalhes'"
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS importacaoDetalhes (
                id_importacaoDetalhes   INT AUTO_INCREMENT PRIMARY KEY,
                id_importacao           INT NOT NULL,
                id_livro                INT NOT NULL,
                FOREIGN KEY (id_importacao) REFERENCES importacao(id_importacao) ON DELETE CASCADE
            ) ENGINE=InnoDB;
        """)
        print_debug("Tabela 'importacaoDetalhes' verificada/criada com sucesso.")

        etapa_atual = "Persistir alterações no banco (Commit)"
        conn.commit()
        
        etapa_atual = "Fechar conexão com o banco"
        cursor.close()
        conn.close()

    except Error as e:
        mensagem = "\n" + "="*60 + "\n❌ ERRO DE BANCO DE DADOS DETECTADO" + f"\n📍 Falha exata na etapa: [{etapa_atual}]" + f"\n🔢 Código do Erro (errno): {e.errno}" + f"\n🔤 Estado SQL (sqlstate): {e.sqlstate}" + f"\n💬 Mensagem do MySQL: {e.msg}" + "\n" + "="*60 + "\n"
        print_debug(mensagem)

        
    except Exception as general_e:
        # Captura erros comuns do Python (como variáveis globais ausentes ou erros de digitação)
        print_debug(f"❌ Erro inesperado no Python durante a etapa [{etapa_atual}]: {general_e}")

def apagar_banco():
    conn = get_connection()
    if not conn:
        print_debug("Não foi possível conectar para apagar o banco de dados.")
        return

    try:
        cursor = conn.cursor()

        cursor.execute(f"DROP DATABASE IF EXISTS {DB_NAME}")

    except Error as e:
        print_debug(f"Erro ao apagar o banco: {e}")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()