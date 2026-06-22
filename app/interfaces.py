from abc import ABC, abstractmethod

class IDAO(ABC): #força DAOs a terem CRUD / Camada de acesso ao banco
    @abstractmethod
    def create(self, data):
        pass
    @abstractmethod
    def find_all(self):
        pass
    @abstractmethod
    def find_by_id(self, entity_id):
        pass
    @abstractmethod
    def update(self, entity_id, data):
        pass
    @abstractmethod
    def delete(self, entity_id):
        pass
class IService(ABC): #obriga Services a terem regras de negócio padronizadas
    @abstractmethod
    def create(self, data):
        pass
    @abstractmethod
    def find_all(self):
        pass
    @abstractmethod
    def find_by_id(self, entity_id):
        pass
    @abstractmethod
    def update(self, entity_id, data):
        pass
    @abstractmethod
    def delete(self, entity_id):
        pass
class IController(ABC): #obriga Controllers a terem regras de negócio padronizadas
    @abstractmethod
    def create(self, data):
        pass
    @abstractmethod
    def find_all(self):
        pass
    @abstractmethod
    def find_by_id(self, entity_id):
        pass
    @abstractmethod
    def update(self, entity_id, data):
        pass
    @abstractmethod
    def delete(self, entity_id):
        pass