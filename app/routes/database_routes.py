#configurando conexão flask->MySQL
from flask import Blueprint
from app.database.mysql_connection import get_mysql_connection

database_bp = Blueprint("database", __name__, url_prefix = "/database")

@database_bp.route("/test", methods = ["GET"])
def test_database():
    connection = get_mysql_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT DATABASE() AS banco_atual;")
            result = cursor.fetchone()
        return {
            "status": "ok",
            "message": "Conexao com MySQL estabelecida!",
            "database": result["banco_atual"]
        }, 200
    finally: connection.close()