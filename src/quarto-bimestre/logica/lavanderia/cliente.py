class Cliente:
    def __init__(self, nome, cpf, email, num_tel):
        self.set_nome(nome)
        self.set_cpf(cpf)
        self.set_email(email)
        self.set_num_tel(num_tel)

    def get_nome(self):
        return self.__nome

    def set_nome(self, nome):
        self.__nome = nome
        
    def get_cpf(self):
        return self.__cpf

    def set_cpf(self, cpf):
        self.__cpf = cpf

    def get_email(self):
        return self.__email

    def set_email(self, email):
        self.__email = email
        
    def get_num_tel(self):
        return self.__num_tel

    def set_num_tel(self, num_tel):
        self.__num_tel = num_tel
    
    def informacoes(self):
        print(f"\nNome: {self.get_nome()}")
        print(f"CPF: {self.get_cpf()}")
        print(f"E-mail: {self.get_email()}")
        print(f"Número de Telefone: {self.get_num_tel()}")