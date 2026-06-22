#arquivo que recebe as requisições da API, não mexe no SQL integralmente e não tem regra de negócio pesada, somente organiza a comunicação entre rota e serviço
from flask import request
from app.interfaces import IController
from app.services.usuario_service import UsuarioService

class UsuarioController(IController):
    def __init__(self):
        self.usuario_service = UsuarioService()
    def create(self):
        data = request.get_json()
        resultado = self.usuario_service.create(data)
        return {
            "status":"success",
            "data": resultado
        }, 201
    def find_all(self):
        usuarios = self.usuario_service.find_all()
        return {
            "status": "success",
            "data": usuarios
        }, 200
    def find_by_id(self, entity_id):
        usuario = self.usuario_service.find_by_id(entity_id)
        return {
            "status":"success",
            "data": usuario
        }, 200
    def update(self, entity_id):
        data = request.get_json()
        resultado = self.usuario_service.update(entity_id, data)
        return {
            "status":"success",
            "data": resultado
        }, 200
    def delete(self, entity_id):
        resultado = self.usuario_service.delete(entity_id)
        return {
            "status":"success",
            "data": resultado
        }, 200