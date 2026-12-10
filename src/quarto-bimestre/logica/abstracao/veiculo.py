from abc import ABC, abstractmethod

class Veiculo(ABC):
    def __init__(self, nome, marca, modelo, cor):
        self.set_nome(nome)
        self.set_marca(marca)
        self.set_modelo(modelo)
        self.set_cor(cor)
    
    def get_nome(self):
        return self.__nome  
      
    def set_nome(self, nome):
        self.__nome = nome
        
    def get_marca(self):
        return self.__marca  
      
    def set_marca(self, marca):
        self.__marca = marca
        
    def get_modelo(self):
        return self.__modelo
    
    def set_modelo(self, modelo):
        self.__modelo = modelo
        
    def get_cor(self):
        return self.__cor
    
    def set_cor(self, cor):
        self.__cor = cor    
    
    @abstractmethod
    def to_string(self):
        print(f"Nome: {self.get_nome()}")
        print(f"Marca: {self.get_marca()}")
        print(f"Modelo: {self.get_modelo()}")
        print(f"Cor: {self.get_cor()}")

    