from app.interfaces import IDAO
from app.database.mysql_connection import get_mysql_connection

class TransacaoDAO(IDAO):
    def create(self, data):
        connection = get_mysql_connection()
        try:
            with connection.cursor() as cursor:
                sql = """
                    INSERT INTO transacoes (
                        id_usuario,
                        id_conta,
                        id_categoria,
                        descricao,
                        tipo,
                        valor,
                        data_transacao,
                        forma_pagamento,
                        observacao,
                        recorrente
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """
                cursor.execute(sql, (
                    data["id_usuario"],
                    data["id_conta"],
                    data["id_categoria"],
                    data["descricao"],
                    data["tipo"],
                    data["valor"],
                    data["data_transacao"],
                    data["forma_pagamento"],
                    data.get("observacao"),
                    data.get("recorrente", False)
                ))

                id_transacao = cursor.lastrowid
                connection.commit()
                return id_transacao
        finally:
            connection.close()
    
    def find_all(self):
        connection = get_mysql_connection()
        try:
            with connection.cursor() as cursor:
                sql = """
                SELECT
                    t.id_transacao,
                    t.id_usuario,
                    t.id_conta,
                    c.nome_conta,
                    t.id_categoria,
                    cat.nome_categoria,
                    t.descricao,
                    t.tipo,
                    t.valor,
                    t.data_transacao,
                    t.forma_pagamento,
                    t.observacao,
                    t.recorrente,
                    t.data_criacao
                FROM transacoes t
                INNER JOIN contas c ON t.id_conta = c.id_conta
                INNER JOIN categorias cat ON t.id_categoria = cat.id_categoria
                ORDER BY t.data_transacao DESC
            """
                cursor.execute(sql)
                return cursor.fetchall()

        finally:
            connection.close()
    def find_by_id(self, entity_id):
        connection = get_mysql_connection()
        try:
            with connection.cursor() as cursor:
                sql = """
                    SELECT
                        t.id_transacao,
                        t.id_usuario,
                        t.id_conta,
                        c.nome_conta,
                        t.id_categoria,
                        cat.nome_categoria,
                        t.descricao,
                        t.tipo,
                        t.valor,
                        t.data_transacao,
                        t.forma_pagamento,
                        t.observacao,
                        t.recorrente,
                        t.data_criacao
                    FROM transacoes t
                    INNER JOIN contas c ON t.id_conta = c.id_conta
                    INNER JOIN categorias cat ON t.id_categoria = cat.id_categoria
                    WHERE t.id_transacao = %s
                """

                cursor.execute(sql, (entity_id,))
                return cursor.fetchone()
        finally:
            connection.close()
    def find_by_usuario(self, id_usuario):
        connection = get_mysql_connection()
        try:
            with connection.cursor() as cursor:
                sql = """
                    SELECT 
                        t.id_transacao,
                        t.id_usuario,
                        t.id_conta,
                        c.nome_conta,
                        t.id_categoria,
                        cat.nome_categoria,
                        t.descricao,
                        t.tipo,
                        t.valor,
                        t.data_transacao,
                        t.forma_pagamento,
                        t.observacao,
                        t.recorrente,
                        t.data_criacao
                    FROM transacoes t
                    INNER JOIN contas c ON t.id_conta = c.id_conta
                    INNER JOIN categorias cat ON t.id_categoria = cat.id_categoria
                    WHERE t.id_usuario = %s
                    ORDER BY t.data_transacao DESC
                """

                cursor.execute(sql, (id_usuario,))
                return cursor.fetchall()
        finally:
            connection.close()
    def update(self, entity_id, data):
        connection = get_mysql_connection()

        try:
            with connection.cursor() as cursor:
                sql = """
                    UPDATE transacoes
                    SET id_conta = %s,
                        id_categoria = %s,
                        descricao = %s,
                        tipo = %s,
                        valor = %s,
                        data_transacao = %s,
                        forma_pagamento = %s,
                        observacao = %s,
                        recorrente = %s
                    WHERE id_transacao = %s
                """
                cursor.execute(sql, (
                    data["id_conta"],
                    data["id_categoria"],
                    data["descricao"],
                    data["tipo"],
                    data["valor"],
                    data["data_transacao"],
                    data["forma_pagamento"],
                    data.get("observacao"),
                    data.get("recorrente", False),
                    entity_id
                ))
                connection.commit()
                return cursor.rowcount
        finally:
            connection.close()

    def delete(self, entity_id):
        connection = get_mysql_connection()
        try:
            with connection.cursor() as cursor:
                sql = """
                    DELETE from transacoes
                    WHERE id_transacao = %s
                    """
                cursor.execute(sql, (entity_id,))
                connection.commit()
                return cursor.rowcount
        finally:
            connection.close()
            

