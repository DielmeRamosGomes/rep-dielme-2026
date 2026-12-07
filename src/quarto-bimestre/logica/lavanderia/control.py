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
        credito = Credito(cliente.get_cpf(), 0)
        self.banco_credito.append({
            "cpf": cpf,
            "saldo": 0
        })
    
    def buscar_credito(self, cpf):
        for credito in self.banco_credito:
            if cpf == credito.get_cpf():
                return credito
        return 0
        
    def depositar(self, cpf, saldo):
        credito = self.buscar_credito(cpf)
        credito['saldo'] += saldo
        
    def mostrar_saldo(self, cpf):
        credito = self.buscar_credito(cpf)
        credito.get_saldo()