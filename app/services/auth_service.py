#esse arquivo é responsável pela validação do usuário no sistema
import bcrypt
from app.dao.usuario_dao import UsuarioDAO
from app.utils.jwt_utils import generate_token

class AuthService:
    def __init__(self):
        self.usuario_dao = UsuarioDAO()

    def login(self, data):
        if not data.get("email"):
            raise ValueError("O campo email é obrigatório.")
        if not data.get("senha"):
            raise ValueError("O campo senha é obrigatório.")
        usuario = self.usuario_dao.find_by_email(data["email"])
        if not usuario:
            raise ValueError("Email ou senha inválidos.")
        senha_valida = bcrypt.checkpw(
            data["senha"].encode("utf-8"),
            usuario["senha_hash"].encode("utf-8")
        )

        if not senha_valida:
            raise ValueError("Email ou senha inválidos.")
        if not usuario["ativo"]:
            raise ValueError("Usuário desativado, validar com administrador.")
        token = generate_token(usuario)
    
        return {
            "token": token,
            "usuario": {
                "id_usuario": usuario["id_usuario"],
                "nome": usuario["nome"],
                "email": usuario["email"]
            }
        }