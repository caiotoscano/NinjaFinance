#rotas possíveis para categorias
from flask import Blueprint

from app.controllers.categoria_controller import CategoriaController
from app.middlewares.auth_middleware import token_required
from app.middlewares.validation_middleware import validate_json

categoria_bp = Blueprint(
    "categoria",
    __name__,
    url_prefix = "/categorias"
)

categoria_controller = CategoriaController()

@categoria_bp.route("", methods = ["POST"])
@token_required
@validate_json(["id_usuario", "nome_categoria", "tipo"])
def criar_categoria():
    return categoria_controller.create()

@categoria_bp.route("", methods = ["GET"])
@token_required
def listar_categorias():
    return categoria_controller.find_all()

@categoria_bp.route("/<int:id_categoria>", methods = ["GET"])
@token_required
def buscar_categoria(id_categoria):
    return categoria_controller.find_by_id(id_categoria)

@categoria_bp.route("/<int:id_categoria>", methods = ["PUT"])
@token_required
@validate_json(["nome_categoria", "tipo"])
def atualizar_categoria(id_categoria):
    return categoria_controller.update(id_categoria)

@categoria_bp.route("/<int:id_categoria>", methods = ["DELETE"])
@token_required
def excluir_categoria(id_categoria):
    return categoria_controller.delete(id_categoria)
