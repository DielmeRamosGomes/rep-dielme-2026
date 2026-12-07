from control import Control 


if __name__=='__main__': 
    control = Control()
    def menu():
        print("1- Cadastre-se")
        print("Login")
    
    def cadastro():
        nome = input("Digite o Nome: ")
        cpf = input("Digite o CPF: ")
        email = input("Digite o E-mail: ")
        telefone = input("Digite o Telefone: ")
        cliente = control.cria_cliente(nome, cpf, email, telefone)
        return cliente
    
    def login(cpf):
        cliente = control.busca_cliente(cpf)
        if cliente == 0:
            return "\nCliente não encontrado!"
        return cliente
    
    def menu_acao(opcao):
        match opcao:
            case "1":
                cliente = cadastro()
                print(f"\nBem-vindo {cliente.get_nome()}")
            case "2":
                cliente = login()
                print(f"\nBem-vindo {cliente.get_nome()}")