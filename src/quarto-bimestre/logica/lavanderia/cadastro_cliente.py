from cliente import Cliente
class Cadastro_Cliente:
    def __init__(self, cliente: Cliente):
        self.set_cliente(cliente)
        
    def set_cliente(self, cliente: Cliente):
        self.__clientes = []
        self.__clientes.append(cliente)