from control import Control 


if __name__=='__main__': 
    control = Control()
    def menu():
        print("\n1 - Cadastre-se")
        print("2 - Login")
    
    def cadastro():
        nome = input("\nDigite o Nome: ")
        cpf = input("Digite o CPF: ")
        email = input("Digite o E-mail: ")
        telefone = input("Digite o Telefone: ")
        cliente = control.cria_cliente(nome, cpf, email, telefone)
        return cliente
    
    def login(cpf):
        cliente = control.busca_cliente(cpf)
        return cliente
    
    def menu_acao(opcao):
        match opcao:
            case "1":
                cliente = cadastro()
                print(f"\nBem-vindo {cliente.get_nome()}")
                control.cria_credito(cliente.get_cpf(), 0)
                menu_credito()
                opcao = input("\nEscolha: ")
                menu_acao_credito(opcao, cliente)
            case "2":
                cpf = input("Digite o CPF: ")
                cliente = login(cpf)
                if cliente == 0:
                     print("\nCliente não encontrado!")
                else: 
                    print(f"\nBem-vindo {cliente.get_nome()}")
                    control.cria_credito(cliente.get_cpf(), saldo=0)
                    menu_credito()
                    opcao = input("\nEscolha: ")
                    menu_acao_credito(opcao, cliente)
            case _:
                print("\nOpção inválida!")

    def menu_credito():
        print("\n1 - Depositar crédito: ")
        print("2 - Mostrar saldo")
        print("3 - Lavar roupa")
        print("4 - secar roupa")
    
    def menu_acao_credito(opcao, cliente):
        match opcao:
            case "1":
                saldo = int(input("Digite o valor do saldo: "))
                control.depositar(cliente.get_cpf(), saldo)
                print("\nCrédito depositado com sucesso!")
            case "2":
                control.mostrar_saldo(cliente.get_cpf())
            case "3":
                print("Lavando!")
            case "4":
                print("Secando!")
            case _:
                print("\nOpção inválida!")
      
      
    def menu_principal():
        while True:
            menu()
            opcao = input("\nEscolha: ")
            menu_acao(opcao)
            continuar = input("Deseja continuar?: [s, n]: ").lower()
            if continuar == "n":
                break              
                
menu_principal()        
                