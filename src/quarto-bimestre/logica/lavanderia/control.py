from cliente import Cliente
from credito import Credito
class Control:
    def __init__(self):
        self.clientes = []
        self.banco_credito = []
    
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
    
    def cria_credito(self, cpf, saldo):
        cliente = self.busca_cliente(cpf)
        credito = Credito(cliente.get_cpf(), saldo)
        self.banco_credito.append(credito)
    
    def buscar_credito(self, cpf):
        for credito in self.banco_credito:
            if cpf == credito.get_cpf():
                return credito
        return 0
        
    def depositar(self, cpf, saldo):
        credito = self.buscar_credito(cpf)
        credito.set_saldo(credito.get_saldo() + saldo)
        
    def mostrar_saldo(self, cpf):
        credito = self.buscar_credito(cpf)
        print(f"Saldo atual = {credito.get_saldo()}")