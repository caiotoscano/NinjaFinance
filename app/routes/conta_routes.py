from flask import Blueprint
from app.controllers.conta_controller import ContaController
from app.middlewares.auth_middleware import token_required
from app.middlewares.validation_middleware import validate_json


conta_bp = Blueprint(
    "conta",
    __name__,
    url_prefix = "/contas"
)

conta_controller = ContaController()

@conta_bp.route("", methods = ["POST"])
@token_required
@validate_json(["id_usuario", "nome_conta", "tipo_conta"])
def criar_conta():
    return conta_controller.create()

@conta_bp.route("", methods = ["GET"])
@token_required
def listar_contas():
    return conta_controller.find_all()

@conta_bp.route("/<int:id_conta>", methods = ["GET"])
@token_required
def buscar_conta(id_conta):
    return conta_controller.find_by_id(id_conta)

@conta_bp.route("/<int:id_conta>", methods = ["PUT"])
@token_required
@validate_json(["nome_conta", "tipo_conta"])
def atualizar_conta(id_conta):
    return conta_controller.update(id_conta)

@conta_bp.route("/<int:id_conta>", methods = ["DELETE"])
@token_required
def excluir_conta(id_conta):
    return conta_controller.delete(id_conta)
