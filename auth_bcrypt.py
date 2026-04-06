import sqlite3
import bcrypt
import re

def registrar(username, password):
    if not validar_senha_forte(password):
        return None
    senha_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    with sqlite3.connect("users.db") as connection:
        cursor = connection.cursor()
        try:
            cursor.execute("INSERT INTO usuarios (username, password, tentativas_falhas) VALUES (?, ?, 0)", 
                           (username, senha_hash))
            connection.commit()
            print("Usuário registrado com sucesso!")
        except sqlite3.IntegrityError:
            print("Usuário já existe.")

def login(username, password):
    with sqlite3.connect("users.db") as connection:
        cursor = connection.cursor()
        cursor.execute("SELECT password, tentativas_falhas FROM usuarios WHERE username=?", (username,))
        resultado = cursor.fetchone()
        
        if not resultado:
            print("Usuário não encontrado.")
            return False
            
        senha_hash_db, falhas = resultado
        
        if falhas >= 3:
            print("CONTA BLOQUEADA: excesso de tentativas falhas.")
            return False
            
        if bcrypt.checkpw(password.encode(), senha_hash_db):
            cursor.execute("UPDATE usuarios SET tentativas_falhas = 0 WHERE username=?", (username,))
            connection.commit()
            print("Login realizado com sucesso!")
            return True
        else:
            cursor.execute("UPDATE usuarios SET tentativas_falhas = tentativas_falhas + 1 WHERE username=?", (username,))
            connection.commit()
            print(f"Senha incorreta! Tentativa {falhas + 1} de 3.")
            return False
        
def validar_senha_forte(password):
    if len(password) < 8:
        print("Erro: A senha deve ter pelo menos 8 caracteres.")
        return False
    if not re.search(r"[A-Z]", password):
        print("Erro: A senha deve conter pelo menos uma letra maiúscula.")
        return False
    if not re.search(r"[0-9]", password):
        print("Erro: A senha deve conter pelo menos um número.")
        return False
    return True
        

