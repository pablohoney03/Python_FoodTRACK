import sqlite3
import os
from datetime import datetime, timedelta

# Caminho do banco na mesma pasta onde o script está sendo executado
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "estoque.db")

# cria o arquivo se não existir (sqlite faz isso automaticamente ao conectar)
def conectar():
    return sqlite3.connect(DB_PATH)

# cria as tabelas se o arquivo ainda não existir
def criar_tab():
    con = conectar()
    cursor = con.cursor()

    cursor.execute(""" 
    CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        categoria TEXT NOT NULL,
        quantidade REAL NOT NULL,
        unidade TEXT,
        validade DATE,
        preco_venda REAL,
        preco_compra REAL
    )""")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        usuario TEXT UNIQUE,
        senha TEXT
    )""")

    cursor.execute("SELECT * FROM usuarios WHERE usuario = 'admin'")
    if not cursor.fetchone():
        cursor.execute("INSERT INTO usuarios (usuario, senha) VALUES ('admin', 'admin')")

    con.commit()
    con.close()


# Insere um novo produto no banco de dados, caso ele já exista ele atualiza apenas
def inserir_item(nome, categoria, quantidade, unidade, validade, preco_venda=None, preco_compra=None):
    con = conectar()
    cursor = con.cursor()

    # Verifica se o produto já existe
    cursor.execute("""
        SELECT id, quantidade FROM produtos
        WHERE nome = ? AND categoria = ?
    """, (nome, categoria))
    existente = cursor.fetchone()

    # Se já existe, soma a quantidade nova com a existente
    if existente:
        novo_valor = existente[1] + quantidade
        cursor.execute("""
            UPDATE produtos
            SET quantidade = ?, unidade = ?, validade = ?, preco_venda = ?, preco_compra = ?
            WHERE id = ?
        """, (novo_valor, unidade, validade, preco_venda, preco_compra, existente[0]))
        print(f"[ATUALIZADO] Produto '{nome}' já existia. Nova quantidade: {novo_valor} {unidade}.")
    # Caso contrário, ele é inserido normalmente
    else:
        cursor.execute("""
            INSERT INTO produtos (nome, categoria, quantidade, unidade, validade, preco_venda, preco_compra)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (nome, categoria, quantidade, unidade, validade, preco_venda, preco_compra))
        print(f"[NOVO] Produto '{nome}' cadastrado com sucesso!")

    con.commit()
    con.close()

# Retorna todos os registros da tabela 'produtos'
def buscar_todos():
    con = conectar()
    cursor = con.cursor()
    cursor.execute("SELECT * FROM produtos")
    registros = cursor.fetchall()
    con.close()
    return registros

# Atualiza os dados de um produto existente no banco
def atualizar_item(item_id, nome, categoria, quantidade, unidade, validade, preco_venda, preco_compra):
    con = conectar()
    cursor = con.cursor()
    cursor.execute("""
        UPDATE produtos
        SET nome=?, categoria=?, quantidade=?, unidade=?, validade=?, preco_venda=?, preco_compra=?
        WHERE id=?
    """, (nome, categoria, quantidade, unidade, validade, preco_venda, preco_compra, item_id))
    con.commit()
    con.close()
    
# Remove um item do banco de dados pelo ID
def deletar_item(item_id):
    con = conectar()
    cursor = con.cursor()
    cursor.execute("DELETE FROM produtos WHERE id = ?", (item_id,))
    con.commit()
    con.close()

# Retorna produtos cuja validade esteja dentro do numero informado, no caso: 7 dias
def buscar_validade(dias=7):
    con = conectar()
    cursor = con.cursor()
    cursor.execute("SELECT * FROM produtos WHERE validade IS NOT NULL AND validade != ''")
    resultados = []

    hoje = datetime.now().date()
    limite = hoje + timedelta(days=dias)

    for row in cursor.fetchall():
        try:
            validade = datetime.strptime(row[5], "%d/%m/%Y").date()
            if hoje <= validade <= limite:
                resultados.append(row)
        except Exception:
            pass

    con.close()
    return resultados

# Retorna a lista de produtos com baixo estoque, com um limíte diferente para cada unidade de medida.
def buscar_estoque(limite=5):
    con = conectar()
    cursor = con.cursor()
    cursor.execute("SELECT * FROM produtos")
    registros = cursor.fetchall()
    con.close()

    limites = {
        "un": 5,
        "kg": 1,
        "g": 500,
        "l": 2,
        "ml": 500, 
    }
    baixo_estoque = []

    for row in registros:
        nome = row[1]
        quantidade = float(row[3]) if row[3] else 0
        unidade = (row[4] or "").lower()

        if unidade not in limites:
            continue

        limite = limites[unidade]

        if quantidade <= limite:
            baixo_estoque.append(row)

    return baixo_estoque

def verificar_login(usuario, senha):
    # verifica se o login existe e se a senha está correta
    
    con = conectar()
    cursor = con.cursor()
    cursor.execute("SELECT * FROM usuarios WHERE usuario = ? AND senha = ?", (usuario, senha))
    resultado = cursor.fetchone()
    con.close()
    return resultado is not None


def registrar_usuario(usuario, senha):
    # tenta registrar um novo usuário, se ele já existir retorna em false
    con = conectar()
    cursor = con.cursor()

    # verifica se já existe
    cursor.execute("SELECT * FROM usuarios WHERE usuario = ?", (usuario,))
    if cursor.fetchone():
        con.close()
        return False

    cursor.execute("INSERT INTO usuarios (usuario, senha) VALUES (?, ?)", (usuario, senha))
    con.commit()
    con.close()
    return True