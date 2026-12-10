from veiculo import Veiculo

class Carro(Veiculo):
    def __init__(self, nome, marca, modelo, cor, num_porta=4):
        super().__init__(nome, marca, modelo, cor)
        self.set_num_porta(num_porta)

    def get_num_porta(self):
        return self.__num_porta

    def set_num_porta(self, num_porta):
        self.__num_porta = num_porta
    
    
    def to_string(self):
        super().to_string()
        print(f"Número de portas: {self.get_num_porta()}")
        
    def dirigir(self):
        print(f"Dirigindo o {self.get_nome()}")
        
    def parar(self):
        print(f"Parando o {self.get_nome()}")
    