from flask import request
from app.interfaces import IController
from app.services.conta_service import ContaService

class ContaController(IController):
    def __init__(self):
        self.conta_service = ContaService()
    def create(self):
        data = request.get_json()
        resultado = self.conta_service.create(data)
        return {
            "status": "success",
            "data": resultado
        }, 201
    def find_all(self):
        contas = self.conta_service.find_all()
        return {
            "status": "success",
            "data": contas
        }, 200
    def find_by_id(self, entity_id):
        conta = self.conta_service.find_by_id(entity_id)

        return {
            "status": "success",
            "data": conta
        }, 200
    def update(self, entity_id):

        data = request.get_json()
        resultado = self.conta_service.update(entity_id, data)
        return {
            "status": "success",
            "data": resultado
        }, 200
    def delete(self, entity_id):
        resultado = self.conta_service.delete(entity_id)
        return {
            "status": "success",
            "data": resultado
        }, 200