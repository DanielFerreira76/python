from notas import *

def main():
    a1 = Avaliacao("Daniel", "Cálculo I")
    a1.nota = 10
    print(f"{a1.nome} tirou {a1.nota} em {a1.disciplina}")

if __name__ == "__main__":
    main()
