from rich import print
from rich import inspect

class Funcionario:
    empresa = 'Curso em Vídeo'
    def __init__(self, nome, setor, cargo):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentacao(self) -> str:
        return f":handshake: Olá, me chamo [blue]{self.nome}[/blue] e sou {self.cargo} do setor {self.setor} da empresa {self.__class__.empresa}"

p1 = Funcionario('Daniel', 'web', 'programador')
print(p1.apresentacao())
p2 = Funcionario('Chico', 'administrativo', 'chefe')
print(p2.apresentacao())
