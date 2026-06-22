import os 
from werkzeug.utils import secure_filename
from flask import Blueprint, request
from app.database.mysql_connection import get_mysql_connection
from app.middlewares.auth_middleware import token_required

anexo_bp = Blueprint(
    "anexo",
    __name__,
    url_prefix = "/anexos"
)

UPLOAD_FOLDER = "app/static/uploads"
EXTENSOES_PERMITIDAS = {"png", "jpg", "jpeg", "pdf"}


def extensao_permitida(nome_arquivo):
    return (
        "." in nome_arquivo
        and nome_arquivo.rsplit(".", 1)[1].lower() in EXTENSOES_PERMITIDAS
    )

@anexo_bp.route("/transacao/<int:id_transacao>", methods = ["POST"])
@token_required
def upload_anexo_transacao(id_transacao):
    if "arquivo" not in request.files:
        raise ValueError("Nenhum arquivo foi enviado.")
    arquivo = request.files["arquivo"]
    if arquivo.filename == "":
        raise ValueError("Nome do arquivo inválido.")
    if not extensao_permitida(arquivo.filename):
        raise ValueError("Extensão não permitida. Use png, jpg, jpeg ou pdf.")
    nome_seguro = secure_filename(arquivo.filename)
    if not nome_seguro:
        raise ValueError("Nome do arquivo inválido.")

    os.makedirs(UPLOAD_FOLDER, exist_ok = True)
    caminho_arquivo = os.path.join(UPLOAD_FOLDER, nome_seguro)
    arquivo.save(caminho_arquivo)
    connection = get_mysql_connection()

    try:
        with connection.cursor() as cursor:
            sql = """
                INSERT INTO anexos_transacao (
                    id_transacao,
                    nome_arquivo,
                    caminho_arquivo,
                    tipo_arquivo
                )
                VALUES (%s, %s, %s, %s)
            """

            cursor.execute(sql, (
                id_transacao,
                nome_seguro,
                caminho_arquivo,
                arquivo.content_type
            ))

            connection.commit()
            id_anexo = cursor.lastrowid

    finally:
        connection.close()

    return {
        "status": "success",
        "data": {
            "id_anexo": id_anexo,
            "nome_arquivo": nome_seguro,
            "caminho_arquivo": caminho_arquivo,
            "mensagem": "Anexo enviado com sucesso."                
        }
    }, 201


@anexo_bp.route("/transacao/<int:id_transacao>", methods = ["GET"])
@token_required
def listar_anexos_transacao(id_transacao):
    connection = get_mysql_connection()

    try:
        with connection.cursor() as cursor:
            sql = """
                SELECT
                    id_anexo,
                    id_transacao,
                    nome_arquivo,
                    caminho_arquivo,
                    tipo_arquivo,
                    data_upload
                FROM anexos_transacao
                WHERE id_transacao = %s
                ORDER BY data_upload DESC
            """
            cursor.execute(sql, (id_transacao,))
            anexos = cursor.fetchall()
    finally:
        connection.close()

    return {
        "status": "success",
        "data": anexos
    }, 200
