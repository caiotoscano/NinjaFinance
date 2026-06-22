#esse arquivo é responsável pelas regras de negócio como: validação de nome/email/senha/verificar email duplicado/criptografar a senha/impedir atualização/exclusão de usuário inexistente
from app.interfaces import IService
from app.dao.categoria_dao import CategoriaDAO

class CategoriaService(IService):
    def __init__(self):
        self.categoria_dao = CategoriaDAO()
    def create(self, data):
        if not data.get("id_usuario"):
            raise ValueError("O id_usuario é obrigatório.")
        if not data.get("nome_categoria"):
            raise ValueError("O nome da categoria é obrigatório.")
        if not data.get("tipo"):
            raise ValueError("O tipo da categoria é obrigatório.")
        
        tipos_validos = ["receita", "despesa"]

        if data["tipo"].lower() not in tipos_validos:
            raise ValueError("O tipo deve ser 'receita' ou 'despesa'.")

        nova_categoria = {
            "id_usuario": data["id_usuario"],
            "nome_categoria": data["nome_categoria"],
            "tipo": data["tipo"].lower(),
            "cor": data.get("cor"),
            "icone": data.get("icone")
        }

        id_categoria = self.categoria_dao.create(nova_categoria)
        return {
            "id_categoria": id_categoria,
            "mensagem": "Categoria criada com sucesso"
        }

    def find_all(self):
        return self.categoria_dao.find_all()

    def find_by_id(self, entity_id):
        categoria = self.categoria_dao.find_by_id(entity_id)
        if not categoria:
            raise ValueError("Categoria não encontrada.")
        return categoria

    def update(self, entity_id, data):
        categoria = self.categoria_dao.find_by_id(entity_id)
        if not categoria:
            raise ValueError("Categoria não encontrado.")
        if not data.get("nome_categoria"):
            raise ValueError("O nome da categoria é obrigatório.")
        if not data.get("tipo"):
            raise ValueError("O tipo da categoria é obrigatório.")

        tipos_validos = ["receita", "despesa"]

        if data["tipo"].lower() not in tipos_validos:
            raise ValueError("O tipo deve ser 'receita' ou 'despesa'.")       

        dados_atualizados = {
            "nome_categoria": data["nome_categoria"],
            "tipo": data["tipo"].lower(),
            "cor": data.get("cor"),
            "icone": data.get("icone"),
            "ativa": data.get("ativa", categoria["ativa"])
        }

        linhas_afetadas = self.categoria_dao.update(entity_id, dados_atualizados)
        return {
            "linhas_afetadas": linhas_afetadas,
            "mensagem": "Categoria atualizada com sucesso."
        }
    def delete(self, entity_id):
        categoria = self.categoria_dao.find_by_id(entity_id)
        if not categoria:
            raise ValueError("Categoria não encontrado.")
        linhas_afetadas = self.categoria_dao.delete(entity_id)
        return {
            "linhas_afetadas": linhas_afetadas,
            "mensagem": "Categoria excluída com sucesso."
        }