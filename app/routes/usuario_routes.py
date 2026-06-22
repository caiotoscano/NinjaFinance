#rotas possíveis para usuário
from flask import Blueprint
from app.controllers.usuario_controller import UsuarioController
from app.middlewares.validation_middleware import validate_json
usuario_bp = Blueprint(
    "usuario",
    __name__,
    url_prefix = "/usuarios"
)

usuario_controller = UsuarioController()

@usuario_bp.route("", methods = ["POST"])
@validate_json(["nome", "email", "senha"])
def criar_usuario():
    return usuario_controller.create()

@usuario_bp.route("", methods = ["GET"])
def listar_usuarios():
    return usuario_controller.find_all()

@usuario_bp.route("/<int:id_usuario>", methods = ["GET"])
def buscar_usuarios(id_usuario):
    return usuario_controller.find_by_id(id_usuario)

@usuario_bp.route("/<int:id_usuario>", methods = ["PUT"])
@validate_json(["nome", "email"])
def atualizar_usuarios(id_usuario):
    return usuario_controller.update(id_usuario)

@usuario_bp.route("/<int:id_usuario>", methods = ["DELETE"])
def excluir_usuarios(id_usuario):
    return usuario_controller.delete(id_usuario)

