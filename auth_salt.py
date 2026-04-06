import sqlite3
import hashlib
import os

def gerar_salt():
    return os.urandom(16).hex()

def hash_da_senha_com_salt(password, salt):
    senha_com_salt = password + salt
    return hashlib.sha256(senha_com_salt.encode()).hexdigest()

def registrar(username, password):
    salt = gerar_salt()
    senha_hash = hash_da_senha_com_salt(password, salt)
    with sqlite3.connect("users.db") as connection:
        cursor = connection.cursor()
        try: 
            cursor.execute("""INSERT INTO usuarios (username, password, salt)VALUES (?, ?, ?)""", (username, senha_hash, salt))
            connection.commit()
            print(f"Usuário {username} registrado com sucesso!")
        except sqlite3.IntegrityError:
            print("Erro: Este nome de usuário já existe.")


def login(username, password):
    with sqlite3.connect("users.db") as connection:
        cursor = connection.cursor()
        cursor.execute("""SELECT password, salt FROM usuarios WHERE username=? """, (username,))
        resultado_da_busca = cursor.fetchone()

        if resultado_da_busca:
            senha, salt = resultado_da_busca
            senha_com_salt_hash = hash_da_senha_com_salt(password, salt)
            return senha_com_salt_hash == senha
        else:
            return False
        
        