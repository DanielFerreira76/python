from frete import *
from rich.table import Table

def main():
    d = 80
    viagem = [Moto(d), Drone(d), Caminhao(d)]
    tabela = Table(title="Tabela de Fretes")
    tabela.add_column("Distancia")
    tabela.add_column("Tipo")
    tabela.add_column("Frete")
    for i in viagem:
        tabela.add_row(f"{d}Km", f"{type(i).__name__}", f"{i.calc_frete()}")
    print(tabela)

if __name__ == "__main__":
    main()
