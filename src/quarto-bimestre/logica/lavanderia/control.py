from cliente import Cliente
class Control:
    def __init__(self):
        self.clientes = []
    
    def cria_cliente(self, nome, cpf, email, num_tel):
        cliente = Cliente(nome, cpf, email, num_tel)
        self.clientes.append(cliente)
        return cliente
        
    def informacoes(self):
        for cliente in self.clientes:
            cliente.informacoes()
        
    def busca_cliente(self, cpf):
        for cliente in self.clientes:
            if cliente.get_cpf() == cpf:
                return cliente
        return 0