import hashlib
import mysql.connector
from database.connection import get_connection

def hash_senha(senha: str) -> str:
    senha_bytes = senha.encode('utf-8')
    return hashlib.sha256(senha_bytes).hexdigest()

def cadastrar_usuario(usuario, senha):
    if not usuario or not senha:
        return False, "Preencha todos os campos!"
        
    if len(senha) < 6 or not any(caractere.isdigit() for caractere in senha) or not any(caractere.isalpha() for caractere in senha):
        return False, "A senha deve conter pelo menos 6 caracteres, incluindo letras e numeros."

    if len(usuario) < 8:
        return False, "O nome de usuário deve conter pelo menos 8 caracteres!"

    conn = get_connection()
    if not conn:
        return False, "Falha na conexão com o banco de dados."
        
    try:
        cursor = conn.cursor()

        cursor.execute("SELECT id_usuario FROM usuarios WHERE usuario = %s", (usuario,))
        if cursor.fetchone():
            return False, "Este nome de usuário já está em uso!"
            
        senha_criptografada = hash_senha(senha)
            
        query = "INSERT INTO usuarios (usuario, senha) VALUES (%s, %s)"
        cursor.execute(query, (usuario, senha_criptografada))
        conn.commit()
        return True, "Usuário cadastrado com sucesso!"
    except mysql.connector.Error as e:
        return False, f"Erro no banco de dados: {e}"
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

def verificar_login(usuario, senha):
    if not usuario or not senha:
        return None
        
    conn = get_connection()
    if not conn:
        return None
        
    try:
        cursor = conn.cursor()
        
        senha_criptografada = hash_senha(senha)
        
        query = "SELECT id_usuario FROM usuarios WHERE usuario = %s AND senha = %s"
        cursor.execute(query, (usuario, senha_criptografada))
        result = cursor.fetchone()
        
        if result:
            return result[0]  # Retorna o ID do usuário logado
        return None
    except mysql.connector.Error:
        return None
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()