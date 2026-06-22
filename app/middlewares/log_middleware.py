#arquivo para criar o registro dos logs
from datetime import datetime
from flask import request, g
from app.database.mongo_connection import get_mongo_database

def register_log_middleware(app):
    @app.before_request
    def before_request():
        g.start_time = datetime.utcnow()
    @app.after_request
    def after_request(response):
        try:
            db = get_mongo_database()
            tempo_resposta = datetime.utcnow() - g.start_time
            usuario_autenticado = getattr(g, "usuario_autenticado", {})

            log = {
                "timestamp": datetime.utcnow(),
                "tipo_evento": "acesso_rota",
                "endpoint": request.path,
                "metodo": request.method,
                "status_code": response.status_code,
                "tempo_resposta_ms": round(tempo_resposta.total_seconds() * 1000, 2),
                "ip_origem": request.remote_addr,
                "user_agent": request.headers.get("User-Agent"),
                "usuario": usuario_autenticado.get("email", "anonimo")
            }
            db.logs.insert_one(log)
        except Exception as error:
            print(f"Erro ao registrar log no MongoDB: {error}")
        return response
