from rich import print

class Caneta:
    def __init__(self, cor = '', tampada = True):
        match cor.lower().strip():
            case "azul":
                self.cor = "[blue]"
            case "vermelho":
                self.cor = "[red]"
            case "amarelo":
                self.cor = "[yellow]"
            case "verde":
                self.cor = "[green]"
            case _:
                self.cor = "[white]"
        self.tampada = tampada

    def tampar(self):
        self.tampada = True

    def destampar(self):
        self.tampada = False

    def escrever(self, texto):
        if self.tampada:
            print(f":prohibited:[red]A caneta está tampada![/]")
        else:
            print(f"{self.cor}{texto}[/]", end="")

def quebrar_linha(n = 0):
    print()
    for c in range(n):
        print()

c1 = Caneta("verde")
c2 = Caneta("azul")
c3 = Caneta("vermelho")
c4 = Caneta("amarelo")
c1.destampar()
c2.destampar()
c3.destampar()
c4.destampar()
c1.escrever("Testando")
quebrar_linha()
c2.escrever("Análise")
c3.tampar()
quebrar_linha(3)
c3.escrever("Testando")
c4.escrever("Maranhão")
