#arquivo que vai criar a rota de login conectando o endereço da API ao controller
from flask import Blueprint
from app.controllers.auth_controller import AuthController
from app.middlewares.validation_middleware import validate_json

auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix = "/auth"
)

auth_controller = AuthController()

@auth_bp.route("/login", methods = ["POST"])
@validate_json(["email", "senha"])
def login():
    return auth_controller.login()
