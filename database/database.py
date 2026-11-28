import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config import DB_PATH
import sqlite3
import hashlib


def criar_base_de_dados():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # 1. Tabela de Categorias
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS categoria (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT UNIQUE NOT NULL
        )
    """)
    
    # 2. Tabela de Produtos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produto (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo_sku TEXT UNIQUE NOT NULL,
            nome TEXT NOT NULL,
            preco_unitario REAL NOT NULL,
            categoria_id INTEGER,
            stock_minimo INTEGER DEFAULT 0,
            stock_atual INTEGER DEFAULT 0,
            FOREIGN KEY (categoria_id) REFERENCES categoria(id)
        )
    """)
    
    # 3. Tabela de Utilizadores
    cursor.execute("DROP TABLE IF EXISTS utilizador;") 
    cursor.execute("""
        CREATE TABLE utilizador (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            perfil TEXT NOT NULL,
            ativo INTEGER NOT NULL DEFAULT 1
        )
    """)

    # 4. Tabela de Movimentos de Stock
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS movimento_stock (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            produto_id INTEGER NOT NULL,
            tipo TEXT NOT NULL CHECK (tipo IN ('ENTRADA', 'SAIDA')),
            quantidade INTEGER NOT NULL CHECK (quantidade > 0),
            stock_anterior INTEGER NOT NULL,
            stock_novo INTEGER NOT NULL,
            utilizador_id INTEGER,
            data_movimento TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (produto_id) REFERENCES produto(id),
            FOREIGN KEY (utilizador_id) REFERENCES utilizador(id)
        )
    """)
    
    # Inserir utilizadores
    pwd_gestor = hashlib.sha256("admin123".encode()).hexdigest()
    pwd_operador = hashlib.sha256("op123".encode()).hexdigest()
    
    cursor.execute("""
        INSERT OR IGNORE INTO utilizador (username, password_hash, perfil, ativo)
        VALUES 
        ('admin', ?, 'gestor', 1),
        ('operador1', ?, 'operador', 1)
    """, (pwd_gestor, pwd_operador))
    
    conn.commit()
    conn.close()
    print("Base de dados e tabelas inicializadas com sucesso!")

if __name__ == "__main__":
    criar_base_de_dados()