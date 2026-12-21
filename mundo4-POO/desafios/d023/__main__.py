from rich import print
from poligono import *

def main():
    print("[bold bright_blue] ---- [bold bright_green]Quadrado[/] ---- [/]")
    p1 = Circulo(10)
    print(f"Raio: [green]{p1.raio}[/]")
    print(f"Perímetro: [green]{p1.perimetro():.2f}[/]")
    print(f"Área: [green]{p1.area():.2f}[/]")

    print("[bold bright_blue] ---- [bold bright_green]Círculo[/] ---- [/]")
    p2 = Quadrado(15)
    print(f"Lado: [green]{p2.lado}[/]")
    print(f"Perímetro: [green]{p2.perimetro()}[/]")
    print(f"Área: [green]{p2.area()}[/]")

if __name__ == "__main__":
    main()
