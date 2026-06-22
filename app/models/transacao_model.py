class Transacao:
    def __init__(
        self,
        id_transacao = None,
        id_usuario = None,
        id_conta = None,
        id_categoria = None,
        descricao = None,
        tipo = None,
        valor = 0,
        data_transacao = None,
        forma_pagamento = None,
        observacao = None,
        recorrente = False,
        data_criacao = None
    ):
        self.id_transacao = id_transacao
        self.id_usuario = id_usuario
        self.id_conta = id_conta
        self.id_categoria = id_categoria
        self.descricao = descricao
        self.tipo = tipo
        self.valor = valor
        self.data_transacao = data_transacao
        self.forma_pagamento = forma_pagamento
        self.observacao = observacao
        self.recorrente = recorrente
        self.data_criacao = data_criacao
    def to_dict(self):
        return {
            "id_transacao": self.id_transacao,
            "id_usuario": self.id_usuario,
            "id_conta": self.id_conta,
            "id_categoria": self.id_categoria,
            "descricao": self.descricao,
            "tipo": self.tipo,
            "valor": float(self.valor),
            "data_transacao": str(self.data_transacao) if self.data_transacao else None,
            "forma_pagamento": self.forma_pagamento,
            "observacao": self.observacao,
            "recorrente": self.recorrente,
            "data_criacao": str(self.data_criacao) if self.data_criacao else None
                    }