from rich import print
from rich.panel import  Panel

class Produto:
    def __init__(self, nome, valor):
        self.nome = nome
        self.valor = valor

    def etiqueta(self):
        conteudo = f"{self.nome.center(30)}"
        conteudo += "─" * 30
        preco = f"R${self.valor:,.2f}"
        conteudo += f"{preco.center(30, '.')}"
        etiqueta = Panel(conteudo, title="Produto", width=34)
        return etiqueta

prod1 = Produto('Pc Gamer', 5_000)
prod2 = Produto('Mouse', 100)
print(prod1.etiqueta())
print(prod2.etiqueta())
