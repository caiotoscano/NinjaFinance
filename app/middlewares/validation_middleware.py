from functools import wraps
from flask import jsonify, request


def validate_json(required_fields):
    def decorator(f):
        @wraps(f)
        def decorated(*args, **kwargs):
            if not request.is_json:
                return jsonify({
                    "status": "error",
                    "message": "O corpo da requisição deve ser JSON."
                }), 400

            data = request.get_json(silent = True)

            if not isinstance(data, dict):
                return jsonify({
                    "status": "error",
                    "message": "JSON inválido ou vazio."
                }), 400

            campos_ausentes = [
                campo for campo in required_fields
                if campo not in data
            ]

            if campos_ausentes:
                return jsonify({
                    "status": "error",
                    "message": (
                        "Campos obrigatórios ausentes: "
                        + ", ".join(campos_ausentes)
                    )
                }), 400

            return f(*args, **kwargs)
        return decorated
    return decorator
