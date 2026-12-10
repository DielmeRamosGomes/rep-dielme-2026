from typing import Protocol

class Acao_Veiculo(Protocol):

    def dirigir(self) -> None:
        ...
        
    def parar(self) -> None:
        ...