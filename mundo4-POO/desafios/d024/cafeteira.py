from abc import ABC, abstractmethod

class BebidaQuente(ABC):
    def preparar(self):
        print("--- Iniciando o Preparo ---")
        self.ferver_agua()
        self.misturar()
        self.servir()
        print("------ Bebida Pronta ------\n")

    def ferver_agua(self):
        print("1. Fervendo água a 100Cº")

    @abstractmethod
    def misturar(self):
        pass

    @abstractmethod
    def servir(self):
        pass


class Cafe(BebidaQuente):
    def misturar(self):
        print("2. Passando água pelo pó de café")

    def servir(self):
        print("3. Servindo em uma xícara pequena")


class Cha(BebidaQuente):
    def misturar(self):
        print("2. Mergulhando o sachê de ervas na água")

    def servir(self):
        print("3. Servindo em uma xícara com limão")


class Leite(BebidaQuente):
    def misturar(self):
        print("2. Passando água no bico do leite")

    def servir(self):
        print("3. Servindo em uma xícara grande com café")
