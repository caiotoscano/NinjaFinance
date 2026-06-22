#arquivo para proteger as rotas privadas, para requisitar necessita do token validado
from functools import wraps
from flask import request, g, jsonify
from app.utils.jwt_utils import decode_token

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization")
        if not auth_header:
            return jsonify({
                "status": "error",
                "message": "Token não enviado."
            }), 401

        partes = auth_header.split()
        if len(partes) != 2 or partes[0].lower() != "bearer":
            return jsonify({
                "status": "error",
                "message": "Formato do token inválido."
            }), 401

        try:
            payload = decode_token(partes[1])
        except ValueError as error:
            return jsonify({
                "status": "error",
                "message": str(error)
            }), 401

        g.usuario_autenticado = payload
        return f(*args, **kwargs)
    return decorated
