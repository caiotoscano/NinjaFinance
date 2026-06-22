from app.database.mysql_connection import get_mysql_connection


class DashboardService:
    def resumo_financeiro(self, id_usuario):
        connection = get_mysql_connection()
        try:
            with connection.cursor() as cursor:
                sql_receitas = """
                    SELECT COALESCE(SUM(valor), 0) AS total_receitas
                    FROM transacoes
                    WHERE id_usuario = %s
                    AND tipo = 'Receita'
                """
                cursor.execute(sql_receitas, (id_usuario,))
                receitas = cursor.fetchone()["total_receitas"]

                sql_despesas = """
                    SELECT COALESCE(SUM(valor), 0) AS total_despesas
                    FROM transacoes
                    WHERE id_usuario = %s
                    AND tipo = 'Despesa'
                """
                cursor.execute(sql_despesas, (id_usuario,))
                despesas = cursor.fetchone()["total_despesas"]
                sql_saldo = """
                    SELECT COALESCE(SUM(saldo_atual), 0) AS saldo_total
                    FROM contas
                    WHERE id_usuario = %s
                    AND ativo = TRUE
                """

                cursor.execute(sql_saldo, (id_usuario,))
                saldo_total = cursor.fetchone()["saldo_total"]

                sql_transacoes = """
                    SELECT COUNT(*) AS quantidade_transacoes
                    from transacoes
                    WHERE id_usuario = %s
                """
                cursor.execute(sql_transacoes, (id_usuario,))
                quantidade_transacoes = cursor.fetchone()["quantidade_transacoes"]
                return {
                    "saldo_total": float(saldo_total),
                    "total_receitas": float(receitas),
                    "total_despesas": float(despesas),
                    "quantidade_transacoes": quantidade_transacoes
                }
        finally:
            connection.close()

    def gastos_por_categoria(self, id_usuario):
        connection = get_mysql_connection()
        try:
            with connection.cursor() as cursor:
                sql = """
                    SELECT
                        c.nome_categoria,
                        COALESCE(SUM(t.valor), 0) AS total_gasto
                    FROM transacoes t
                    INNER JOIN categorias c
                        ON t.id_categoria = c.id_categoria
                    WHERE t.id_usuario = %s
                    AND t.tipo = 'Despesa'
                    GROUP BY c.nome_categoria
                    ORDER BY total_gasto DESC
                """
                cursor.execute(sql, (id_usuario,))
                resultado = cursor.fetchall()
                return [
                    {
                        "categoria": item["nome_categoria"],
                        "total": float(item["total_gasto"])
                    }
                    for item in resultado
                ]
        finally:
            connection.close()

    def receitas_despesas_mensais(self, id_usuario):
        connection = get_mysql_connection()

        try:
            with connection.cursor() as cursor:
                sql = """
                    SELECT
                        MONTH(data_transacao) AS mes,
                        YEAR(data_transacao) AS ano,
                        SUM(CASE WHEN tipo = 'Receita' THEN valor ELSE 0 END) AS total_receitas,
                        SUM(CASE WHEN tipo = 'Despesa' THEN valor ELSE 0 END) AS total_despesas
                    FROM transacoes
                    WHERE id_usuario = %s
                    GROUP BY YEAR(data_transacao), MONTH(data_transacao)
                    ORDER BY ano, mes
                """
                cursor.execute(sql, (id_usuario,))
                resultado = cursor.fetchall()

                return [
                    {
                        "mes": item["mes"],
                        "ano": item["ano"],
                        "total_receitas": float(item["total_receitas"]),
                        "total_despesas": float(item["total_despesas"])
                    }
                    for item in resultado
                ]
        finally:
            connection.close()
            
