#arquivo usado para criar o token de login e validar o token recebeido
import os
import jwt
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")

def generate_token(usuario):
    payload = {
        "id_usuario": usuario["id_usuario"],
        "email": usuario["email"],
        "exp": datetime.utcnow() + timedelta(hours = 12)
    }
    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm = "HS256"
    )
    return token

def decode_token(token):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms = ["HS256"]
        )
        return payload
    except jwt.ExpiredSignatureError:
        raise ValueError("Token Expirado.")
    except jwt.InvalidTokenError:
        raise ValueError("Token Inválido")