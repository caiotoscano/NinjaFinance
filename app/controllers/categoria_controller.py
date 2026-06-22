#arquivo que recebe as requisições da API, não mexe no SQL integralmente e não tem regra de negócio pesada, somente organiza a comunicação entre rota e serviço
from flask import request
from app.interfaces import IController
from app.services.categoria_service import CategoriaService

class CategoriaController(IController):
    def __init__(self):
        self.categoria_service = CategoriaService()
    def create(self):
        data = request.get_json()
        resultado = self.categoria_service.create(data)
        return {
            "status": "success",
            "data": resultado
        }, 201

    def find_all(self):
        categorias = self.categoria_service.find_all()
        return {
            "status": "success",
            "data": categorias
        }, 200
    def find_by_id(self, entity_id):
        categoria = self.categoria_service.find_by_id(entity_id)
        return {
            "status": "success",
            "data": categoria
        }, 200
    def update(self, entity_id):
        data = request.get_json()
        resultado = self.categoria_service.update(entity_id, data)
        return {
            "status": "success",
            "data": resultado
        }, 200
    def delete(self, entity_id):
        resultado = self.categoria_service.delete(entity_id)
        return {
            "status": "success",
            "data": resultado
        }, 200