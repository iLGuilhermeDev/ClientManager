import sqlite3

def criar_banco():
    """Cria o banco de dados e a tabela de clientes"""
    conexao = sqlite3.connect('cliente.db')
    cursor = conexao.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            telefone TEXT,
            cidade TEXT,
            data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conexao.commit()
    conexao.close()
    print("✅ Banco de dados criado com sucesso!")

def conectar():
    """Retorna uma conexão com o banco de dados"""
    return sqlite3.connect('cliente.db')

def inserir_cliente(nome, email, telefone, cidade):
    """Insere um novo cliente no banco de dados"""
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        
        cursor.execute('''
            INSERT INTO clientes (nome, email, telefone, cidade)
            VALUES (?, ?, ?, ?)
        ''', (nome, email, telefone, cidade))
        
        conexao.commit()
        conexao.close()
        return True, "✅ Cliente cadastrado com sucesso!"
    except sqlite3.IntegrityError:
        return False, "❌ Email já cadastrado!"
    except Exception as e:
        return False, f"❌ Erro: {e}"

def listar_clientes():
    """Retorna todos os clientes do banco de dados"""
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        
        cursor.execute('SELECT id, nome, email, telefone, cidade, data_cadastro FROM clientes ORDER BY id DESC')
        clientes = cursor.fetchall()
        
        conexao.close()
        return clientes
    except Exception as e:
        print(f"Erro ao listar clientes: {e}")
        return []

def buscar_cliente(busca):
    """Busca clientes por nome ou email"""
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        
        cursor.execute('''
            SELECT id, nome, email, telefone, cidade, data_cadastro 
            FROM clientes 
            WHERE nome LIKE ? OR email LIKE ?
            ORDER BY id DESC
        ''', (f'%{busca}%', f'%{busca}%'))
        
        clientes = cursor.fetchall()
        conexao.close()
        return clientes
    except Exception as e:
        print(f"Erro ao buscar clientes: {e}")
        return []

def atualizar_cliente(id, nome, email, telefone, cidade):
    """Atualiza os dados de um cliente"""
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        
        cursor.execute('''
            UPDATE clientes 
            SET nome = ?, email = ?, telefone = ?, cidade = ?
            WHERE id = ?
        ''', (nome, email, telefone, cidade, id))
        
        conexao.commit()
        conexao.close()
        return True, "✅ Cliente atualizado com sucesso!"
    except sqlite3.IntegrityError:
        return False, "❌ Email já cadastrado para outro cliente!"
    except Exception as e:
        return False, f"❌ Erro: {e}"

def deletar_cliente(id):
    """Remove um cliente do banco de dados"""
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        
        cursor.execute('DELETE FROM clientes WHERE id = ?', (id,))
        
        conexao.commit()
        conexao.close()
        return True, "✅ Cliente removido com sucesso!"
    except Exception as e:
        return False, f"❌ Erro ao deletar: {e}"