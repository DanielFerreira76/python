from rich import print
from rich.panel import  Panel

class Churrasco(Panel):
    def __init__(self, nome, pessoas):
        self.nome = nome
        self.pessoas = pessoas

    def analisar(self):
        conteudo = f"Analisando [green]{self.nome}[/green] com [blue]{self.pessoas} convidadoos[/blue]"
        conteudo += "\nCada participante comerá 0.4Kg e cada Kg custa R$82.40"
        quant = self.pessoas * 0.4
        conteudo += f"\nRecomendo [blue]comprar {quant:.3f}Kg[/blue] de carne"
        custo = quant * 82.40
        conteudo += f"\nO custo total será de [green]R${custo:.2f}[/green]"
        custop = custo / self.pessoas
        conteudo += f"\nCada pessoa pagará [yellow]R${custop:.2f}[/yellow] para participar"
        analise = Panel(conteudo, title=self.nome)
        return analise

c1 = Churrasco('Churras do Mel', 15)
print(c1.analisar())
