class Conta:
    def __init__(
        self,
        id_conta = None,
        id_usuario = None,
        nome_conta = None,
        tipo_conta = None,
        saldo_inicial = 0,
        saldo_atual = 0,
        banco = None,
        cor = None,
        ativa = True
    ):
        self.id_conta = id_conta
        self.id_usuario = id_usuario
        self.nome_conta = nome_conta
        self.tipo_conta = tipo_conta
        self.saldo_inicial = saldo_inicial
        self.saldo_atual = saldo_atual
        self.banco = banco
        self.cor = cor
        self.ativa = ativa

    def to_dict(self):
        return {
            "id_conta": self.id_conta,
            "id_usuario": self.id_usuario,
            "nome_conta": self.nome_conta,
            "tipo_conta": self.tipo_conta,
            "saldo_inicial": float(self.saldo_inicial),
            "saldo_atual": float(self.saldo_atual),
            "banco": self.banco,
            "cor": self.cor,
            "ativa": self.ativa
        }
