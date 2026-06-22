from flask import Blueprint
from app.controllers.transacao_controller import TransacaoController
from app.middlewares.auth_middleware import token_required
from app.middlewares.validation_middleware import validate_json

transacao_bp = Blueprint(
    "transacao",
    __name__,
    url_prefix = "/transacoes"
)

transacao_controller = TransacaoController()

@transacao_bp.route("", methods = ["POST"])
@token_required
@validate_json([
    "id_usuario",
    "id_conta",
    "id_categoria",
    "descricao",
    "tipo",
    "valor",
    "data_transacao",
    "forma_pagamento"
])
def criar_transacao():
    return transacao_controller.create()

@transacao_bp.route("", methods = ["GET"])
@token_required
def listar_transacoes():
    return transacao_controller.find_all()

@transacao_bp.route("/<int:id_transacao>", methods = ["GET"])
@token_required
def buscar_transacao(id_transacao):
    return transacao_controller.find_by_id(id_transacao)

@transacao_bp.route("/<int:id_transacao>", methods = ["PUT"])
@token_required
@validate_json([
    "id_conta",
    "id_categoria",
    "descricao",
    "tipo",
    "valor",
    "data_transacao",
    "forma_pagamento"
])
def atualizar_transacao(id_transacao):
    return transacao_controller.update(id_transacao)

@transacao_bp.route("/<int:id_transacao>", methods = ["DELETE"])
@token_required
def excluir_transacao(id_transacao):
    return transacao_controller.delete(id_transacao)
