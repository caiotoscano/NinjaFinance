#representa a entidade Usuario -- como se fosse um molde deixando explicito as informações que um usuário tem
#representa os dados da tabela usuarios dentro do código Python
class Usuario:
    def __init__(
        self,
        id_usuario = None,
        nome = None,
        email = None,
        senha_hash = None,
        data_criacao = None,
        ultimo_login = None,
        ativo = True
    ):
        self.id_usuario = id_usuario
        self.nome = nome
        self.email = email
        self.senha_hash = senha_hash
        self.data_criacao = data_criacao
        self.ultimo_login = ultimo_login
        self.ativo = ativo
    def to_dict(self):
        return {
            "id_usuario": self.id_usuario,
            "nome": self.nome,
            "email": self.email,
            "data_criacao": str(self.data_criacao) if self.data_criacao else None,
            "ultimo_login": str(self.ultimo_login) if self.ultimo_login else None,
            "ativo": self.ativo
        }
