from random import randint, randrange
from abc import ABC, abstractmethod
from rich import print

class Personagem(ABC):
    def __init__(self, nome, vida):
        self.nome = nome
        self.vida = vida
        self.golpes = []

    def atacar(self, alvo, forca = 50):
        if self.vida > 0 and alvo.vida > 0:
            golpe = self.golpes[randrange(0, len(self.golpes))]
            print(f"[bright_green]{self.nome}({self.vida})[/] atacou [red]{alvo.nome}({alvo.vida})[/] com um [blue]{golpe}[/]")
            alvo.receber_dano(forca)
        else:
            print(f"O ataque {self.nome} -> {alvo.nome} não pode acontecer")

    def receber_dano(self, dano):
        fator = randint(0, dano)
        self.vida -= fator
        if self.vida < 0:
            self.vida = 0
        print(f"[bright_blue]{self.nome}[/] recebeu um dano de [red]{fator}[/]")

    @abstractmethod
    def curar(self):
        pass


class Guerreiro(Personagem):
    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Soco", "Chute", "Golpe com Arma Branca"]

    def curar(self):
        fator = randint(0, 100)
        self.vida += fator
        print(f"[bright_blue]{self.nome}[/] fez um curativo e recuperou [bright_green]{fator}[/] pontos de vida")


class Mago(Personagem):
    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Magia de Fogo", "Magia Elétrica", "Magia de Gelo"]

    def curar(self):
        fator = randint(0, 100)
        self.vida += fator
        print(f"[bright_blue]{self.nome}[/] usou uma magia de cura e recuperou [bright_green]{fator}[/] pontos de vida")
