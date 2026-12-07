class Credito():
    def __init__(self, cpf, saldo=0):
        self.cpf = cpf
        self.set_saldo(saldo)
        
    def get_saldo(self):
        return self.__saldo

    def set_saldo(self, saldo):
        self.__saldo = saldo

    def get_cpf(self):
        return self.cpf
    
        
    