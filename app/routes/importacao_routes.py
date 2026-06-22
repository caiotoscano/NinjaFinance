import json

from flask import Blueprint, request
from app.database.mysql_connection import get_mysql_connection
from app.middlewares.auth_middleware import token_required

importacao_bp = Blueprint(
    "importacao",
    __name__,
    url_prefix = "/importar-json"
)


@importacao_bp.route("/<string:tabela>", methods = ["POST"])
@token_required
def importar_tabela_json(tabela):
    tabelas_permitidas = {
        "categorias": {
            "colunas": ["id_usuario", "nome_categoria", "tipo", "cor", "icone"],
            "obrigatorios": ["id_usuario", "nome_categoria", "tipo"]
        },
        "contas": {
            "colunas": ["id_usuario", "nome_conta", "tipo_conta", "saldo_inicial", "saldo_atual", "moeda"],
            "obrigatorios": ["id_usuario", "nome_conta", "tipo_conta"]
        },
        "transacoes": {
            "colunas": ["id_usuario", "id_conta", "id_categoria", "descricao", "tipo", "valor", "data_transacao", "forma_pagamento", "observacao", "recorrente"],
            "obrigatorios": ["id_usuario", "id_conta", "id_categoria", "descricao", "tipo", "valor", "data_transacao", "forma_pagamento"]
        }
    }

    if tabela not in tabelas_permitidas:
        raise ValueError("Tabela não permitida para importação.")
    if "arquivo" not in request.files:
        raise ValueError("Nenhum arquivo foi encontrado.")
    arquivo = request.files["arquivo"]

    if arquivo.filename == "":
        raise ValueError("Nome do arquivo inválido.")

    try:
        dados = json.load(arquivo)
    except Exception:
        raise ValueError("Arquivo JSON inválido.")
    if not isinstance(dados, list):
        raise ValueError("O JSON deve conter uma lista de registros.")

    configuracao = tabelas_permitidas[tabela]
    colunas_permitidas = configuracao["colunas"]
    campos_obrigatorios = configuracao["obrigatorios"]

    connection = get_mysql_connection()

    try:
        with connection.cursor() as cursor:
            for item in dados:
                if not isinstance(item, dict):
                    raise ValueError("Cada registro do JSON deve ser um objeto.")

                campos_ausentes = [
                    campo for campo in campos_obrigatorios
                    if campo not in item
                ]

                if campos_ausentes:
                    raise ValueError(
                        "Campos obrigatórios ausentes: "
                        + ", ".join(campos_ausentes)
                    )

                registro = dict(item)

                if (
                    tabela == "contas"
                    and "saldo_inicial" in registro
                    and "saldo_atual" not in registro
                ):
                    registro["saldo_atual"] = registro["saldo_inicial"]

                colunas = [
                    coluna for coluna in colunas_permitidas
                    if coluna in registro
                ]

                placeholders = ", ".join(["%s"] * len(colunas))
                nome_colunas = ", ".join(colunas)

                sql = f"""
                    INSERT INTO {tabela} ({nome_colunas})
                    VALUES ({placeholders})
                """

                valores = [registro[coluna] for coluna in colunas]

                cursor.execute(sql, valores)

            connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
    return {
        "status": "success",
        "message": f"Importação para {tabela} concluída com sucesso.",
        "total_importado": len(dados)
    }, 201
