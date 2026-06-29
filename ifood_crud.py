"""
=============================================================
  iFood - Sistema de Gerenciamento de Banco de Dados
  CRUD Completo com MySQL
  Disciplina: Banco de Dados | UNIVALI – POLITÉCNICA – NEI
=============================================================
  Dependências: pip install mysql-connector-python
  Uso: python ifood_crud.py
=============================================================
"""

import mysql.connector
from mysql.connector import Error
from datetime import datetime

# ─────────────────────────────────────────────────────────────
#  CONFIGURAÇÃO DE CONEXÃO
#  Altere host/user/password conforme seu ambiente MySQL
# ─────────────────────────────────────────────────────────────
DB_CONFIG = {
    "host":     "localhost",
    "user":     "root",
    "password": "", 
    "database": "ifood_db",
    "charset":  "utf8mb4",
}


def conectar():
    """Retorna uma conexão com o banco de dados."""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        print(f"\n[ERRO DE CONEXÃO] {e}")
        return None


# ═════════════════════════════════════════════════════════════
#  CRUD — CLIENTE
# ═════════════════════════════════════════════════════════════

def criar_cliente(nome, email, telefone, cpf):
    """
    CREATE – Insere um novo cliente.
    SQL: INSERT INTO cliente (nome, email, telefone, cpf)
         VALUES (%s, %s, %s, %s)
    """
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor()
        sql = """INSERT INTO cliente (nome, email, telefone, cpf)
                 VALUES (%s, %s, %s, %s)"""
        cursor.execute(sql, (nome, email, telefone, cpf))
        conn.commit()
        print(f"\n✅ Cliente '{nome}' cadastrado com ID {cursor.lastrowid}.")
    except Error as e:
        print(f"\n[ERRO] {e}")
    finally:
        cursor.close()
        conn.close()


def listar_clientes():
    """
    READ – Lista todos os clientes.
    SQL: SELECT id_cliente, nome, email, telefone, cpf, data_cadastro
         FROM cliente ORDER BY nome
    """
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""SELECT id_cliente, nome, email, telefone, cpf, data_cadastro
                          FROM cliente ORDER BY nome""")
        rows = cursor.fetchall()
        if not rows:
            print("\n  Nenhum cliente cadastrado.")
            return
        print(f"\n{'ID':<5} {'Nome':<25} {'E-mail':<30} {'Telefone':<18} {'CPF':<15}")
        print("─" * 98)
        for r in rows:
            print(f"{r['id_cliente']:<5} {r['nome']:<25} {r['email']:<30} "
                  f"{r['telefone']:<18} {r['cpf']:<15}")
    except Error as e:
        print(f"\n[ERRO] {e}")
    finally:
        cursor.close()
        conn.close()


def buscar_cliente(id_cliente):
    """
    READ – Busca um cliente pelo ID.
    SQL: SELECT * FROM cliente WHERE id_cliente = %s
    """
    conn = conectar()
    if not conn:
        return None
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM cliente WHERE id_cliente = %s", (id_cliente,))
        return cursor.fetchone()
    except Error as e:
        print(f"\n[ERRO] {e}")
        return None
    finally:
        cursor.close()
        conn.close()


def atualizar_cliente(id_cliente, nome=None, email=None, telefone=None):
    """
    UPDATE – Atualiza dados de um cliente existente.
    SQL: UPDATE cliente SET nome=%s, email=%s, telefone=%s
         WHERE id_cliente=%s
    """
    atual = buscar_cliente(id_cliente)
    if not atual:
        print(f"\n[ERRO] Cliente ID {id_cliente} não encontrado.")
        return
    nome     = nome     or atual['nome']
    email    = email    or atual['email']
    telefone = telefone or atual['telefone']

    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor()
        sql = """UPDATE cliente SET nome=%s, email=%s, telefone=%s
                 WHERE id_cliente=%s"""
        cursor.execute(sql, (nome, email, telefone, id_cliente))
        conn.commit()
        print(f"\n✅ Cliente ID {id_cliente} atualizado com sucesso.")
    except Error as e:
        print(f"\n[ERRO] {e}")
    finally:
        cursor.close()
        conn.close()


def deletar_cliente(id_cliente):
    """
    DELETE – Remove um cliente pelo ID.
    SQL: DELETE FROM cliente WHERE id_cliente = %s
    """
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM cliente WHERE id_cliente = %s", (id_cliente,))
        conn.commit()
        if cursor.rowcount:
            print(f"\n✅ Cliente ID {id_cliente} removido.")
        else:
            print(f"\n[AVISO] Nenhum cliente encontrado com ID {id_cliente}.")
    except Error as e:
        print(f"\n[ERRO] {e}")
    finally:
        cursor.close()
        conn.close()


# ═════════════════════════════════════════════════════════════
#  CRUD — RESTAURANTE
# ═════════════════════════════════════════════════════════════

def criar_restaurante(nome, cnpj, telefone, categoria, taxa_entrega, tempo_entrega_min):
    """
    CREATE – Cadastra um novo restaurante.
    SQL: INSERT INTO restaurante (nome, cnpj, telefone, categoria, taxa_entrega, tempo_entrega_min)
         VALUES (%s, %s, %s, %s, %s, %s)
    """
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor()
        sql = """INSERT INTO restaurante
                 (nome, cnpj, telefone, categoria, taxa_entrega, tempo_entrega_min)
                 VALUES (%s, %s, %s, %s, %s, %s)"""
        cursor.execute(sql, (nome, cnpj, telefone, categoria, taxa_entrega, tempo_entrega_min))
        conn.commit()
        print(f"\n✅ Restaurante '{nome}' cadastrado com ID {cursor.lastrowid}.")
    except Error as e:
        print(f"\n[ERRO] {e}")
    finally:
        cursor.close()
        conn.close()


def listar_restaurantes():
    """
    READ – Lista todos os restaurantes ativos.
    SQL: SELECT id_restaurante, nome, categoria, taxa_entrega, tempo_entrega_min, avaliacao
         FROM restaurante WHERE ativo=1 ORDER BY nome
    """
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""SELECT id_restaurante, nome, categoria, taxa_entrega,
                                 tempo_entrega_min, avaliacao
                          FROM restaurante WHERE ativo=1 ORDER BY nome""")
        rows = cursor.fetchall()
        if not rows:
            print("\n  Nenhum restaurante ativo.")
            return
        print(f"\n{'ID':<5} {'Nome':<25} {'Categoria':<18} {'Taxa':<8} {'Tempo':<8} {'Aval.':<6}")
        print("─" * 76)
        for r in rows:
            print(f"{r['id_restaurante']:<5} {r['nome']:<25} {r['categoria']:<18} "
                  f"R${r['taxa_entrega']:<6.2f} {r['tempo_entrega_min']}min   {r['avaliacao']:.1f}⭐")
    except Error as e:
        print(f"\n[ERRO] {e}")
    finally:
        cursor.close()
        conn.close()


def atualizar_restaurante(id_restaurante, taxa_entrega=None, tempo_entrega_min=None, ativo=None):
    """
    UPDATE – Atualiza taxa de entrega, tempo ou status do restaurante.
    SQL: UPDATE restaurante SET taxa_entrega=%s, tempo_entrega_min=%s, ativo=%s
         WHERE id_restaurante=%s
    """
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM restaurante WHERE id_restaurante=%s", (id_restaurante,))
        atual = cursor.fetchone()
        if not atual:
            print(f"\n[ERRO] Restaurante ID {id_restaurante} não encontrado.")
            return
        taxa_entrega      = taxa_entrega      if taxa_entrega      is not None else atual['taxa_entrega']
        tempo_entrega_min = tempo_entrega_min if tempo_entrega_min is not None else atual['tempo_entrega_min']
        ativo             = ativo             if ativo             is not None else atual['ativo']

        sql = """UPDATE restaurante SET taxa_entrega=%s, tempo_entrega_min=%s, ativo=%s
                 WHERE id_restaurante=%s"""
        cursor.execute(sql, (taxa_entrega, tempo_entrega_min, ativo, id_restaurante))
        conn.commit()
        print(f"\n✅ Restaurante ID {id_restaurante} atualizado.")
    except Error as e:
        print(f"\n[ERRO] {e}")
    finally:
        cursor.close()
        conn.close()


def deletar_restaurante(id_restaurante):
    """
    DELETE (soft delete) – Desativa um restaurante (ativo=0).
    SQL: UPDATE restaurante SET ativo=0 WHERE id_restaurante=%s
    """
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor()
        cursor.execute("UPDATE restaurante SET ativo=0 WHERE id_restaurante=%s", (id_restaurante,))
        conn.commit()
        if cursor.rowcount:
            print(f"\n✅ Restaurante ID {id_restaurante} desativado.")
        else:
            print(f"\n[AVISO] Restaurante ID {id_restaurante} não encontrado.")
    except Error as e:
        print(f"\n[ERRO] {e}")
    finally:
        cursor.close()
        conn.close()


# ═════════════════════════════════════════════════════════════
#  CRUD — PEDIDO  (entidade central)
# ═════════════════════════════════════════════════════════════

def criar_pedido(id_cliente, id_restaurante, id_endereco, itens, observacao=""):
    """
    CREATE – Cria um pedido com seus itens.
    itens: list of dict -> {id_produto, quantidade, preco_unitario}

    SQL (pedido):
        INSERT INTO pedido (id_cliente, id_restaurante, id_endereco, status,
                            valor_subtotal, valor_entrega, valor_total, observacao)
        VALUES (%s, %s, %s, 'PENDENTE', %s, %s, %s, %s)

    SQL (item_pedido):
        INSERT INTO item_pedido (id_pedido, id_produto, quantidade, preco_unitario, subtotal)
        VALUES (%s, %s, %s, %s, %s)
    """
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor(dictionary=True)

        # Busca taxa de entrega do restaurante
        cursor.execute("SELECT taxa_entrega FROM restaurante WHERE id_restaurante=%s",
                       (id_restaurante,))
        rest = cursor.fetchone()
        if not rest:
            print(f"\n[ERRO] Restaurante {id_restaurante} não encontrado.")
            return

        taxa_entrega   = float(rest['taxa_entrega'])
        valor_subtotal = sum(i['quantidade'] * i['preco_unitario'] for i in itens)
        valor_total    = valor_subtotal + taxa_entrega

        sql_pedido = """INSERT INTO pedido
                        (id_cliente, id_restaurante, id_endereco, status,
                         valor_subtotal, valor_entrega, valor_total, observacao)
                        VALUES (%s, %s, %s, 'PENDENTE', %s, %s, %s, %s)"""
        cursor.execute(sql_pedido,
                       (id_cliente, id_restaurante, id_endereco,
                        valor_subtotal, taxa_entrega, valor_total, observacao))
        id_pedido = cursor.lastrowid

        sql_item = """INSERT INTO item_pedido
                      (id_pedido, id_produto, quantidade, preco_unitario, subtotal)
                      VALUES (%s, %s, %s, %s, %s)"""
        for item in itens:
            subtotal = item['quantidade'] * item['preco_unitario']
            cursor.execute(sql_item,
                           (id_pedido, item['id_produto'],
                            item['quantidade'], item['preco_unitario'], subtotal))

        conn.commit()
        print(f"\n✅ Pedido #{id_pedido} criado! Total: R$ {valor_total:.2f}")
    except Error as e:
        conn.rollback()
        print(f"\n[ERRO] {e}")
    finally:
        cursor.close()
        conn.close()


def listar_pedidos(id_cliente=None):
    """
    READ – Lista pedidos, opcionalmente filtrando por cliente.
    SQL: SELECT p.id_pedido, c.nome, r.nome, p.status, p.valor_total, p.data_pedido
         FROM pedido p
         JOIN cliente c ON c.id_cliente = p.id_cliente
         JOIN restaurante r ON r.id_restaurante = p.id_restaurante
         [WHERE p.id_cliente = %s]
         ORDER BY p.data_pedido DESC
    """
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor(dictionary=True)
        sql = """SELECT p.id_pedido, c.nome AS cliente, r.nome AS restaurante,
                        p.status, p.valor_total, p.data_pedido
                 FROM pedido p
                 JOIN cliente     c ON c.id_cliente     = p.id_cliente
                 JOIN restaurante r ON r.id_restaurante = p.id_restaurante"""
        params = ()
        if id_cliente:
            sql += " WHERE p.id_cliente = %s"
            params = (id_cliente,)
        sql += " ORDER BY p.data_pedido DESC"
        cursor.execute(sql, params)
        rows = cursor.fetchall()
        if not rows:
            print("\n  Nenhum pedido encontrado.")
            return
        print(f"\n{'ID':<6} {'Cliente':<22} {'Restaurante':<22} {'Status':<15} {'Total':<10} {'Data'}")
        print("─" * 100)
        for r in rows:
            data = r['data_pedido'].strftime('%d/%m/%Y %H:%M') if r['data_pedido'] else ''
            print(f"{r['id_pedido']:<6} {r['cliente']:<22} {r['restaurante']:<22} "
                  f"{r['status']:<15} R${r['valor_total']:<8.2f} {data}")
    except Error as e:
        print(f"\n[ERRO] {e}")
    finally:
        cursor.close()
        conn.close()


def atualizar_status_pedido(id_pedido, novo_status):
    """
    UPDATE – Atualiza o status de um pedido.
    SQL: UPDATE pedido SET status=%s WHERE id_pedido=%s
    """
    status_validos = ('PENDENTE','CONFIRMADO','EM_PREPARO','EM_ENTREGA','ENTREGUE','CANCELADO')
    if novo_status.upper() not in status_validos:
        print(f"\n[ERRO] Status inválido. Use: {status_validos}")
        return
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor()
        cursor.execute("UPDATE pedido SET status=%s WHERE id_pedido=%s",
                       (novo_status.upper(), id_pedido))
        conn.commit()
        if cursor.rowcount:
            print(f"\n✅ Pedido #{id_pedido} atualizado para '{novo_status.upper()}'.")
        else:
            print(f"\n[AVISO] Pedido #{id_pedido} não encontrado.")
    except Error as e:
        print(f"\n[ERRO] {e}")
    finally:
        cursor.close()
        conn.close()


def cancelar_pedido(id_pedido):
    """
    DELETE (lógico) – Cancela um pedido definindo status='CANCELADO'.
    SQL: UPDATE pedido SET status='CANCELADO' WHERE id_pedido=%s
         AND status NOT IN ('ENTREGUE','CANCELADO')
    """
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor()
        sql = """UPDATE pedido SET status='CANCELADO'
                 WHERE id_pedido=%s AND status NOT IN ('ENTREGUE','CANCELADO')"""
        cursor.execute(sql, (id_pedido,))
        conn.commit()
        if cursor.rowcount:
            print(f"\n✅ Pedido #{id_pedido} cancelado.")
        else:
            print(f"\n[AVISO] Pedido não pode ser cancelado (já entregue/cancelado ou não existe).")
    except Error as e:
        print(f"\n[ERRO] {e}")
    finally:
        cursor.close()
        conn.close()


# ═════════════════════════════════════════════════════════════
#  CRUD — PRODUTO
# ═════════════════════════════════════════════════════════════

def criar_produto(id_restaurante, nome, descricao, preco, categoria):
    """
    CREATE – Cadastra um produto no cardápio.
    SQL: INSERT INTO produto (id_restaurante, nome, descricao, preco, categoria)
         VALUES (%s, %s, %s, %s, %s)
    """
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor()
        sql = """INSERT INTO produto (id_restaurante, nome, descricao, preco, categoria)
                 VALUES (%s, %s, %s, %s, %s)"""
        cursor.execute(sql, (id_restaurante, nome, descricao, preco, categoria))
        conn.commit()
        print(f"\n✅ Produto '{nome}' cadastrado com ID {cursor.lastrowid}.")
    except Error as e:
        print(f"\n[ERRO] {e}")
    finally:
        cursor.close()
        conn.close()


def listar_produtos(id_restaurante=None):
    """
    READ – Lista produtos, opcionalmente por restaurante.
    SQL: SELECT p.id_produto, r.nome AS restaurante, p.nome, p.categoria, p.preco, p.disponivel
         FROM produto p JOIN restaurante r ON r.id_restaurante = p.id_restaurante
         [WHERE p.id_restaurante = %s]
         ORDER BY r.nome, p.categoria, p.nome
    """
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor(dictionary=True)
        sql = """SELECT p.id_produto, r.nome AS restaurante, p.nome, p.categoria,
                        p.preco, p.disponivel
                 FROM produto p
                 JOIN restaurante r ON r.id_restaurante = p.id_restaurante"""
        params = ()
        if id_restaurante:
            sql += " WHERE p.id_restaurante = %s"
            params = (id_restaurante,)
        sql += " ORDER BY r.nome, p.categoria, p.nome"
        cursor.execute(sql, params)
        rows = cursor.fetchall()
        if not rows:
            print("\n  Nenhum produto encontrado.")
            return
        print(f"\n{'ID':<6} {'Restaurante':<22} {'Produto':<28} {'Categoria':<18} {'Preço':<10} {'Disp.'}")
        print("─" * 100)
        for r in rows:
            disp = "✅" if r['disponivel'] else "❌"
            print(f"{r['id_produto']:<6} {r['restaurante']:<22} {r['nome']:<28} "
                  f"{r['categoria']:<18} R${r['preco']:<8.2f} {disp}")
    except Error as e:
        print(f"\n[ERRO] {e}")
    finally:
        cursor.close()
        conn.close()


def atualizar_produto(id_produto, preco=None, disponivel=None):
    """
    UPDATE – Atualiza preço ou disponibilidade de um produto.
    SQL: UPDATE produto SET preco=%s, disponivel=%s WHERE id_produto=%s
    """
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM produto WHERE id_produto=%s", (id_produto,))
        atual = cursor.fetchone()
        if not atual:
            print(f"\n[ERRO] Produto ID {id_produto} não encontrado.")
            return
        preco      = preco      if preco      is not None else float(atual['preco'])
        disponivel = disponivel if disponivel is not None else atual['disponivel']
        cursor.execute("UPDATE produto SET preco=%s, disponivel=%s WHERE id_produto=%s",
                       (preco, disponivel, id_produto))
        conn.commit()
        print(f"\n✅ Produto ID {id_produto} atualizado.")
    except Error as e:
        print(f"\n[ERRO] {e}")
    finally:
        cursor.close()
        conn.close()


def deletar_produto(id_produto):
    """
    DELETE (soft delete) – Marca produto como indisponível.
    SQL: UPDATE produto SET disponivel=0 WHERE id_produto=%s
    """
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor()
        cursor.execute("UPDATE produto SET disponivel=0 WHERE id_produto=%s", (id_produto,))
        conn.commit()
        if cursor.rowcount:
            print(f"\n✅ Produto ID {id_produto} marcado como indisponível.")
        else:
            print(f"\n[AVISO] Produto ID {id_produto} não encontrado.")
    except Error as e:
        print(f"\n[ERRO] {e}")
    finally:
        cursor.close()
        conn.close()


# ═════════════════════════════════════════════════════════════
#  MENU INTERATIVO
# ═════════════════════════════════════════════════════════════

def menu_clientes():
    while True:
        print("""
╔══════════════════════════════╗
║       GERENCIAR CLIENTES     ║
╠══════════════════════════════╣
║ 1. Listar clientes           ║
║ 2. Cadastrar cliente         ║
║ 3. Atualizar cliente         ║
║ 4. Remover cliente           ║
║ 0. Voltar                    ║
╚══════════════════════════════╝""")
        op = input("Opção: ").strip()
        if op == '1':
            listar_clientes()
        elif op == '2':
            nome     = input("Nome: ")
            email    = input("E-mail: ")
            telefone = input("Telefone: ")
            cpf      = input("CPF: ")
            criar_cliente(nome, email, telefone, cpf)
        elif op == '3':
            id_c     = int(input("ID do cliente: "))
            nome     = input("Novo nome (Enter para manter): ").strip() or None
            email    = input("Novo e-mail (Enter para manter): ").strip() or None
            telefone = input("Novo telefone (Enter para manter): ").strip() or None
            atualizar_cliente(id_c, nome, email, telefone)
        elif op == '4':
            id_c = int(input("ID do cliente a remover: "))
            conf = input(f"Confirma remoção do cliente {id_c}? (s/N): ")
            if conf.lower() == 's':
                deletar_cliente(id_c)
        elif op == '0':
            break


def menu_restaurantes():
    while True:
        print("""
╔══════════════════════════════╗
║    GERENCIAR RESTAURANTES    ║
╠══════════════════════════════╣
║ 1. Listar restaurantes       ║
║ 2. Cadastrar restaurante     ║
║ 3. Atualizar restaurante     ║
║ 4. Desativar restaurante     ║
║ 0. Voltar                    ║
╚══════════════════════════════╝""")
        op = input("Opção: ").strip()
        if op == '1':
            listar_restaurantes()
        elif op == '2':
            nome      = input("Nome: ")
            cnpj      = input("CNPJ: ")
            telefone  = input("Telefone: ")
            categoria = input("Categoria: ")
            taxa      = float(input("Taxa de entrega: "))
            tempo     = int(input("Tempo estimado (min): "))
            criar_restaurante(nome, cnpj, telefone, categoria, taxa, tempo)
        elif op == '3':
            id_r  = int(input("ID do restaurante: "))
            taxa  = input("Nova taxa de entrega (Enter para manter): ").strip()
            tempo = input("Novo tempo estimado (Enter para manter): ").strip()
            atualizar_restaurante(
                id_r,
                taxa_entrega=float(taxa) if taxa else None,
                tempo_entrega_min=int(tempo) if tempo else None
            )
        elif op == '4':
            id_r = int(input("ID do restaurante a desativar: "))
            deletar_restaurante(id_r)
        elif op == '0':
            break


def menu_pedidos():
    while True:
        print("""
╔══════════════════════════════╗
║       GERENCIAR PEDIDOS      ║
╠══════════════════════════════╣
║ 1. Listar todos os pedidos   ║
║ 2. Pedidos por cliente       ║
║ 3. Criar novo pedido         ║
║ 4. Atualizar status          ║
║ 5. Cancelar pedido           ║
║ 0. Voltar                    ║
╚══════════════════════════════╝""")
        op = input("Opção: ").strip()
        if op == '1':
            listar_pedidos()
        elif op == '2':
            id_c = int(input("ID do cliente: "))
            listar_pedidos(id_c)
        elif op == '3':
            id_cliente      = int(input("ID do cliente: "))
            id_restaurante  = int(input("ID do restaurante: "))
            id_endereco     = int(input("ID do endereço de entrega: "))
            observacao      = input("Observação (opcional): ")
            itens = []
            print("Adicione os itens (0 para finalizar):")
            while True:
                id_prod = input("  ID do produto (0 para parar): ").strip()
                if id_prod == '0':
                    break
                qtd   = int(input("  Quantidade: "))
                preco = float(input("  Preço unitário: "))
                itens.append({'id_produto': int(id_prod), 'quantidade': qtd, 'preco_unitario': preco})
            if itens:
                criar_pedido(id_cliente, id_restaurante, id_endereco, itens, observacao)
            else:
                print("\n[AVISO] Nenhum item adicionado.")
        elif op == '4':
            id_p   = int(input("ID do pedido: "))
            status = input("Novo status (PENDENTE/CONFIRMADO/EM_PREPARO/EM_ENTREGA/ENTREGUE/CANCELADO): ")
            atualizar_status_pedido(id_p, status)
        elif op == '5':
            id_p = int(input("ID do pedido a cancelar: "))
            cancelar_pedido(id_p)
        elif op == '0':
            break


def menu_produtos():
    while True:
        print("""
╔══════════════════════════════╗
║       GERENCIAR PRODUTOS     ║
╠══════════════════════════════╣
║ 1. Listar todos os produtos  ║
║ 2. Produtos por restaurante  ║
║ 3. Cadastrar produto         ║
║ 4. Atualizar preço/disp.     ║
║ 5. Desativar produto         ║
║ 0. Voltar                    ║
╚══════════════════════════════╝""")
        op = input("Opção: ").strip()
        if op == '1':
            listar_produtos()
        elif op == '2':
            id_r = int(input("ID do restaurante: "))
            listar_produtos(id_r)
        elif op == '3':
            id_r      = int(input("ID do restaurante: "))
            nome      = input("Nome do produto: ")
            descricao = input("Descrição: ")
            preco     = float(input("Preço: "))
            categoria = input("Categoria: ")
            criar_produto(id_r, nome, descricao, preco, categoria)
        elif op == '4':
            id_p = int(input("ID do produto: "))
            preco = input("Novo preço (Enter para manter): ").strip()
            disp  = input("Disponível? (1=Sim / 0=Não / Enter para manter): ").strip()
            atualizar_produto(
                id_p,
                preco=float(preco) if preco else None,
                disponivel=int(disp) if disp else None
            )
        elif op == '5':
            id_p = int(input("ID do produto a desativar: "))
            deletar_produto(id_p)
        elif op == '0':
            break


def main():
    print("""
╔══════════════════════════════════════════╗
║     🍔  iFood — Sistema de Gestão  🍕   ║
║   UNIVALI | Banco de Dados | Prof. MPF  ║
╚══════════════════════════════════════════╝""")

    # Testa conexão ao iniciar
    conn = conectar()
    if conn:
        conn.close()
        print("  Conexão com MySQL estabelecida ✅")
    else:
        print("  ❌ Falha na conexão. Verifique DB_CONFIG no início do arquivo.")
        return

    while True:
        print("""
╔══════════════════════════════╗
║          MENU PRINCIPAL      ║
╠══════════════════════════════╣
║ 1. Clientes                  ║
║ 2. Restaurantes              ║
║ 3. Pedidos                   ║
║ 4. Produtos                  ║
║ 0. Sair                      ║
╚══════════════════════════════╝""")
        op = input("Opção: ").strip()
        if op == '1':
            menu_clientes()
        elif op == '2':
            menu_restaurantes()
        elif op == '3':
            menu_pedidos()
        elif op == '4':
            menu_produtos()
        elif op == '0':
            print("\nAté logo! 👋\n")
            break
        else:
            print("\n[AVISO] Opção inválida.")


if __name__ == "__main__":
    main()