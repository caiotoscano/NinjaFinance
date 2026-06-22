from flask import g
from app.services.dashboard_service import DashboardService

class DashboardController:
    def __init__(self):
        self.dashboard_service = DashboardService()
    def resumo_financeiro(self):
        id_usuario = g.usuario_autenticado["id_usuario"]
        resultado = self.dashboard_service.resumo_financeiro(id_usuario)
        return {
            "status": "success",
            "data": resultado
        }, 200
    
    def gastos_por_categoria(self):
        id_usuario = g.usuario_autenticado["id_usuario"]
        resultado = self.dashboard_service.gastos_por_categoria(id_usuario)

        return {
            "status": "success",
            "data": resultado
        }, 200
    def receitas_despesas_mensais(self):
        id_usuario = g.usuario_autenticado["id_usuario"]
        resultado = self.dashboard_service.receitas_despesas_mensais(id_usuario)
        return {
            "status": "success",
            "data": resultado
        }, 200