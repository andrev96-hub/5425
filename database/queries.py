import sqlite3
from config import DB_PATH
import hashlib



def obter_stock_atual_db(produto_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT stock_atual FROM produto WHERE id = ?", (produto_id,))
        resultado = cursor.fetchone()
        if resultado is None:
            return None
        return resultado[0]
    finally:
        conn.close()


def atualizar_stock_produto_db(produto_id, novo_stock):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        cursor.execute(
            "UPDATE produto SET stock_atual = ? WHERE id = ?",
            (novo_stock, produto_id),
        )
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def verificar_utilizador_db(username, password):
    password_hash = hashlib.sha256(password.encode()).hexdigest()
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, username, perfil, ativo 
        FROM utilizador 
        WHERE username = ? AND password_hash = ?
    """, (username, password_hash))
    
    utilizador = cursor.fetchone()
    conn.close()
    return utilizador

def inserir_produto_db(codigo_sku, nome, preco_unitario, categoria_id, stock_minimo=0, stock_atual=0):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO produto (codigo_sku, nome, preco_unitario, categoria_id, stock_minimo, stock_atual)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (codigo_sku, nome, preco_unitario, categoria_id, stock_minimo, stock_atual))
    conn.commit()
    conn.close()

def listar_produtos_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, codigo_sku, nome, preco_unitario, stock_atual FROM produto")
    produtos = cursor.fetchall()
    conn.close()
    return produtos

def categoria_existe(categoria_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM categoria WHERE id = ?", (categoria_id,))
    existe = cursor.fetchone() is not None
    conn.close()
    return existe


def registar_movimento_db(produto_id, tipo, quantidade, stock_anterior, stock_novo, utilizador_id=None):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO movimento_stock (
                produto_id, tipo, quantidade, stock_anterior, stock_novo, utilizador_id
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (produto_id, tipo, quantidade, stock_anterior, stock_novo, utilizador_id))
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def listar_movimentos_stock_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT
                m.id,
                m.data_movimento,
                p.codigo_sku,
                p.nome,
                m.tipo,
                m.quantidade,
                m.stock_anterior,
                m.stock_novo,
                COALESCE(u.username, 'Sistema') AS utilizador
            FROM movimento_stock m
            JOIN produto p ON p.id = m.produto_id
            LEFT JOIN utilizador u ON u.id = m.utilizador_id
            ORDER BY m.id DESC
        """)
        return cursor.fetchall()
    finally:
        conn.close()