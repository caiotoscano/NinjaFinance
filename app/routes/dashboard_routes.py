from flask import Blueprint
from app.controllers.dashboard_controller import DashboardController
from app.middlewares.auth_middleware import token_required

dashboard_bp = Blueprint(
    "dashboard",
    __name__,
    url_prefix = "/dashboard"
)

dashboard_controller = DashboardController()

@dashboard_bp.route("/resumo", methods = ["GET"])
@token_required
def resumo_financeiro():
    return dashboard_controller.resumo_financeiro()

@dashboard_bp.route("/gastos-categoria", methods = ["GET"])
@token_required
def gastos_por_categoria():
    return dashboard_controller.gastos_por_categoria()

@dashboard_bp.route("/receitas-despesas-mensais", methods = ["GET"])
@token_required
def receitas_despesas_mensais():
    return dashboard_controller.receitas_despesas_mensais()
