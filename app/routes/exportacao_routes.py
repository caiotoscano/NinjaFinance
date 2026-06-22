import json
from datetime import date, datetime
from decimal import Decimal

from flask import Blueprint, Response
from app.database.mysql_connection import get_mysql_connection
from app.middlewares.auth_middleware import token_required

exportacao_bp = Blueprint(
    "exportacao",
    __name__,
    url_prefix = "/exportar-json"
)

def converter_valores(obj):
    if isinstance(obj, Decimal):
        return float(obj)

    if isinstance(obj, (date, datetime)):
        return obj.isoformat()
    raise TypeError(f"Tipo não serializável: {type(obj)}")

@exportacao_bp.route("/<string:tabela>", methods = ["GET"])
@token_required
def exportar_tabela_json(tabela):
    tabelas_permitidas = [
        "usuarios",
        "contas",
        "categorias",
        "transacoes",
        "metas_financeiras",
        "cartoes_credito",
        "faturas_cartao",
        "parcelas_transacao",
        "orcamentos_mensais",
        "anexos_transacao"
    ]

    if tabela not in tabelas_permitidas:
        raise ValueError("Tabela não permitida para exportação.")

    connection = get_mysql_connection()
    try:
        with connection.cursor() as cursor:
            sql = f"SELECT * FROM {tabela}"
            cursor.execute(sql)
            dados = cursor.fetchall()

    finally:
        connection.close()

    json_formatado = json.dumps(
        dados,
        ensure_ascii = False,
        indent = 4,
        default = converter_valores
    )
    return Response(
        json_formatado,
        mimetype = "application/json",
        headers = {
            "Content-Disposition": f"attachment;filename={tabela}.json"
        }
    )
