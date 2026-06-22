from flask import request
from app.interfaces import IController
from app.services.transacao_service import TransacaoService

class TransacaoController(IController):
    def __init__(self):
        self.transacao_service = TransacaoService()
    def create(self):
        data = request.get_json()
        resultado = self.transacao_service.create(data)

        return {
            "status": "success",
            "data": resultado,
        }, 201
    def find_all(self):
        transacoes = self.transacao_service.find_all()
        return {
            "status": "success",
            "data": transacoes
        }, 200
    def find_by_id(self, entity_id):
        transacao = self.transacao_service.find_by_id(entity_id)
        return {
            "status": "success",
            "data": transacao
        }, 200
    def update(self, entity_id):
        data = request.get_json()
        resultado = self.transacao_service.update(entity_id, data)
        return {
            "status": "success",
            "data": resultado
        }, 200
    def delete(self, entity_id):
        resultado = self.transacao_service.delete(entity_id)
        return {
            "status": "success",
            "data": resultado
        }, 200