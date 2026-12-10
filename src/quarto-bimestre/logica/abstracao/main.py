from carro import Carro
from acao_veiculo import Acao_Veiculo

def iniciar_direcao(veiculo: Acao_Veiculo) -> None:
    veiculo.dirigir()

def parar_direcao(veiculo: Acao_Veiculo) -> None:
    veiculo.parar()

if __name__=="__main__":
    carro1 = Carro("Gol", "Chevrolet", "Ret", "Preto", 4)
    carro1.to_string()
    iniciar_direcao(carro1)
    parar_direcao(carro1)
    