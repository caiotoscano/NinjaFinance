from app.interfaces import IService
from app.dao.transacao_dao import TransacaoDAO
from app.dao.conta_dao import ContaDAO
from app.dao.categoria_dao import CategoriaDAO

class TransacaoService(IService):
    def __init__(self):
        self.transacao_dao = TransacaoDAO()
        self.conta_dao = ContaDAO()
        self.categoria_dao = CategoriaDAO()
    def create(self, data):
        if not data.get("id_usuario"):
            raise ValueError("O id_usuario é obrigatório.")
        if not data.get("id_conta"):
            raise ValueError("O id_conta é obrigatório.")
        if not data.get("id_categoria"):
            raise ValueError("O id_categoria é obrigatório.")
        if not data.get("descricao"):
            raise ValueError("A descrição é obrigatória.")
        if not data.get("tipo"):
            raise ValueError("O tipo é obrigatório.")
        if not data.get("valor"):
            raise ValueError("O valor é obrigatório.")
        if not data.get("data_transacao"):
            raise ValueError("A data da transação é obrigatória.")
        if not data.get("forma_pagamento"):
            raise ValueError ("A forma de pagamento é obrigatória.")

        tipos_validos = ["Receita", "Despesa", "Transferencia"]

        if data["tipo"] not in tipos_validos:
            raise ValueError("Tipo de transação inválido.")

        formas_validas = ["Dinheiro", "Pix", "Debito", "Credito", "Boleto", "Transferencia"]

        if data["forma_pagamento"] not in formas_validas:
            raise ValueError("Forma de pagamento inválida.")

        conta = self.conta_dao.find_by_id(data["id_conta"])

        if not conta:
            raise ValueError("Conta não encontrada.")
        
        categoria = self.categoria_dao.find_by_id(data["id_categoria"])

        if not categoria:
            raise ValueError("Categoria não encontrada.")

        nova_transacao = {
            "id_usuario": data["id_usuario"],
            "id_conta": data["id_conta"],
            "id_categoria": data["id_categoria"],
            "descricao": data["descricao"],
            "tipo": data["tipo"],
            "valor": float(data["valor"]),
            "data_transacao": data["data_transacao"],
            "forma_pagamento": data["forma_pagamento"],
            "observacao": data.get("observacao"),
            "recorrente": data.get("recorrente", False)
        }
        id_transacao = self.transacao_dao.create(nova_transacao)
        saldo_atual = float(conta["saldo_atual"])
        valor = float(data["valor"])
        if data["tipo"] == "Receita":
            novo_saldo = saldo_atual + valor
        elif data["tipo"] == "Despesa":
            novo_saldo = saldo_atual - valor
        else:
            novo_saldo = saldo_atual
        self.conta_dao.atualizar_saldo(data["id_conta"], novo_saldo)

        return {
            "id_transacao": id_transacao,
            "mensagem": "Transação criada com sucesso."
        }
    def find_all(self):
        return self.transacao_dao.find_all()
    def find_by_id(self, entity_id):
        transacao = self.transacao_dao.find_by_id(entity_id)
        if not transacao:
            raise ValueError("Transação não encontrada.")
        return transacao
    def update(self, entity_id, data):
        transacao = self.transacao_dao.find_by_id(entity_id)
        if not transacao:
            raise ValueError("Transação não encontrada.")
        if not data.get("id_conta"):
            raise ValueError("O id_conta é obrigatório.")
        if not data.get("id_categoria"):
            raise ValueError("O id_categoria é obrigatório.")
        if not data.get("descricao"):
            raise ValueError("A descrição é obrigatória.")
        if not data.get("tipo"):
            raise ValueError("O tipo é obrigatório.")
        if not data.get("valor"):
            raise ValueError("O valor é obrigatório.")
        if not data.get("data_transacao"):
            raise ValueError("A data da transação é obrigatória.")
        if not data.get("forma_pagamento"):
            raise ValueError("A forma de pagamento é obrigatória.")
        tipos_validos = ["Receita", "Despesa", "Transferencia"]
        if data["tipo"] not in tipos_validos:
            raise ValueError("Tipo de transação inválido.")
            
        formas_validas = ["Dinheiro", "Pix", "Debito", "Credito", "Boleto", "Transferencia"]

        if data["forma_pagamento"] not in formas_validas:
            raise ValueError("Forma de pagamento inválida.")

        conta = self.conta_dao.find_by_id(data["id_conta"])

        if not conta:
            raise ValueError("Conta não encontrada.")
        categoria = self.categoria_dao.find_by_id(data["id_categoria"])
        if not categoria:
            raise ValueError("Categoria não encontrada.")

        dados_atualizados = {
            "id_conta": data["id_conta"],
            "id_categoria": data["id_categoria"],
            "descricao": data["descricao"],
            "tipo": data["tipo"],
            "valor": float(data["valor"]),
            "data_transacao": data["data_transacao"],
            "forma_pagamento": data["forma_pagamento"],
            "observacao": data.get("observacao"),
            "recorrente": data.get("recorrente", transacao["recorrente"])
        }
        linhas_afetadas = self.transacao_dao.update(entity_id, dados_atualizados)
        return {
            "linhas_afetadas": linhas_afetadas,
            "mensagem": "Transação atualizada com sucesso."
        }

    def delete(self, entity_id):
        transacao = self.transacao_dao.find_by_id(entity_id)

        if not transacao:
            raise ValueError("Transação não encontrada.")

        conta = self.conta_dao.find_by_id(transacao["id_conta"])
        if not conta:
            raise ValueError("Conta não encontrada.")
        saldo_atual = float(conta["saldo_atual"])
        valor = float(transacao["valor"])
        if transacao["tipo"] == "Receita":
            novo_saldo = saldo_atual - valor
        elif transacao["tipo"] == "Despesa":
            novo_saldo = saldo_atual + valor
        else:
            novo_saldo = saldo_atual
        linhas_afetadas = self.transacao_dao.delete(entity_id)
        self.conta_dao.atualizar_saldo(transacao["id_conta"], novo_saldo)

        return {
            "linhas_afetadas": linhas_afetadas,
            "mensagem": "Transação excluída com sucesso."
        }
