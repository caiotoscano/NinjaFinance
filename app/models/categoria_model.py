#representa a entidade Categoria -- como se fosse um molde deixando explicito as informações que as categorias
#representa os dados da tabela usuarios dentro do código Python
class Categoria:
    def __init__(
        self,
        id_categoria = None,
        id_usuario = None,
        nome_categoria = None,
        tipo = None,
        cor = None,
        icone = None,
        ativa = True
    ):
        self.id_categoria = id_categoria
        self.id_usuario = id_usuario
        self.nome_categoria = nome_categoria
        self.tipo = tipo
        self.cor = cor
        self.icone = icone
        self.ativa = ativa
    def to_dict(self):
        return {
            "id_categoria": self.id_categoria,
            "id_usuario": self.id_usuario,
            "nome_categoria": self.nome_categoria,
            "tipo": self.tipo,
            "cor": self.cor,
            "icone": self.icone,
            "ativa": self.ativa
        }