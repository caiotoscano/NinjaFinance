#arquivo que vai receber a requisição de login
from flask import request
from app.services.auth_service import AuthService

class AuthController:
    def __init__(self):
        self.auth_service = AuthService()
    def login(self):
        data = request.get_json()
        resultado = self.auth_service.login(data)
        return {
            "status": "success",
            "data": resultado
        }, 200