from app.interfaces import IService
from app.dao.conta_dao import ContaDAO

class ContaService(IService):
    def __init__(self):
        self.conta_dao = ContaDAO()
    def create(self, data):
        if not data.get("id_usuario"):
            raise ValueError("O id_usuario é obrigatório.")
        if not data.get("nome_conta"):
            raise ValueError("O nome da conta é obrigatório.")
        if not data.get("tipo_conta"):
            raise ValueError("O tipo da conta é obrigatório.")
        tipos_validos = [
            "Corrente",
            "Poupanca",
            "Dinheiro",
            "Investimento",
            "Outro"
        ]

        if data["tipo_conta"] not in tipos_validos:
            raise ValueError("Tipo de conta inválido.")
        saldo_inicial = float(data.get("saldo_inicial", 0))
        nova_conta = {
            "id_usuario": data["id_usuario"],
            "nome_conta": data["nome_conta"],
            "tipo_conta": data["tipo_conta"],
            "saldo_inicial": saldo_inicial,
            "saldo_atual": saldo_inicial,
            "moeda": data.get("moeda", "BRL")
        }
        id_conta = self.conta_dao.create(nova_conta)
        return {
            "id_conta": id_conta,
            "mensagem": "Conta criada com sucesso."
        }
    def find_all(self):
        return self.conta_dao.find_all()
    def find_by_id(self, entity_id):
        conta = self.conta_dao.find_by_id(entity_id)

        if not conta:
            raise ValueError("Conta não encontrada.")
        return conta
    def update(self, entity_id, data):
        conta = self.conta_dao.find_by_id(entity_id)
        if not conta:
            raise ValueError("Conta não encontrada.")

        if not data.get("nome_conta"):
            raise ValueError("O nome da conta é obrigatório.")
        
        if not data.get("tipo_conta"):
            raise ValueError("O tipo da conta é obrigatório.")

        tipos_validos = [
            "Corrente",
            "Poupanca",
            "Dinheiro",
            "Investimento",
            "Outro"
        ]

        if data["tipo_conta"] not in tipos_validos:
            raise ValueError("Tipo de conta inválido.")

        dados_atualizados = {
            "nome_conta": data["nome_conta"],
            "tipo_conta": data["tipo_conta"],
            "saldo_inicial": float(data.get("saldo_inicial", conta["saldo_inicial"])),
            "saldo_atual": float(data.get("saldo_atual", conta["saldo_atual"])),
            "moeda": data.get("moeda", conta["moeda"]),
            "ativo": data.get("ativo", conta["ativo"])
        }

        linhas_afetadas = self.conta_dao.update(entity_id, dados_atualizados)

        return {
            "linhas_afetadas": linhas_afetadas,
            "mensagem": "Conta atualizada com sucesso."
        }
    def delete(self, entity_id):
        conta = self.conta_dao.find_by_id(entity_id)
        if not conta:
            raise ValueError("Conta não encontrada.")
        
        linhas_afetadas = self.conta_dao.delete(entity_id)

        return {
            "linhas_afetadas": linhas_afetadas,
            "mensagem": "Conta excluída com sucesso."
        }
