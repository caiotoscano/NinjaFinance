#esse arquivo é responsável pelas regras de negócio como: validação de nome/email/senha/verificar email duplicado/criptografar a senha/impedir atualização/exclusão de usuário inexistente
import bcrypt
from app.interfaces import IService
from app.dao.usuario_dao import UsuarioDAO

class UsuarioService(IService):
    def __init__(self):
        self.usuario_dao = UsuarioDAO()
    def create(self, data):
        if not data.get("nome"):
            raise ValueError("O campo nome é obrigatório.")
        if not data.get("email"):
            raise ValueError("O campo email é obrigatório.")
        if not data.get("senha"):
            raise ValueError("O campo senha é obrigatório.")

        usuario_existente = self.usuario_dao.find_by_email(data["email"])
        if usuario_existente:
            raise ValueError("Já existe um usuário cadastrado com este email.")
        senha_hash = bcrypt.hashpw(
            data["senha"].encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        novo_usuario = {
            "nome": data["nome"],
            "email": data["email"],
            "senha_hash": senha_hash
        }

        id_usuario = self.usuario_dao.create(novo_usuario)
        return {
            "id_usuario": id_usuario,
            "nome": data["nome"],
            "email": data["email"]
        }
    def find_all(self):
        return self.usuario_dao.find_all()

    def find_by_id(self, entity_id):
        usuario = self.usuario_dao.find_by_id(entity_id)
        if not usuario:
            raise ValueError("Usuário não encontrado.")
        return usuario

    def update(self, entity_id, data):
        usuario = self.usuario_dao.find_by_id(entity_id)
        if not usuario:
            raise ValueError("Usuário não encontrado.")
        if not data.get("nome"):
            raise ValueError("O campo nome é obrigatório.")
        if not data.get("email"):
            raise ValueError("O campo email é obrigatório.")

        dados_atualizados = {
            "nome": data["nome"],
            "email": data["email"],
            "ativo": data.get("ativo", usuario["ativo"])
        }

        linhas_afetadas = self.usuario_dao.update(entity_id, dados_atualizados)
        return {
            "linhas_afetadas": linhas_afetadas,
            "mensagem": "Usuário atualizado com sucesso."
        }
    def delete(self, entity_id):
        usuario = self.usuario_dao.find_by_id(entity_id)
        if not usuario:
            raise ValueError("Usuário não encontrado.")
        linhas_afetadas = self.usuario_dao.delete(entity_id)
        return {
            "linhas_afetadas": linhas_afetadas,
            "mensagem": "Usuário excluído com sucesso."
        }