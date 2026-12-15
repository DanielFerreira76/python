from rich import inspect
from aluno import Aluno
from professor import Professor
from funcionario import Funcionario

def main():
    a1 = Aluno("Daniel", 18, "Engenharia de Software", "2B")
    a1.fazer_aniversario()
    a1.fazer_matricula()
    a1.estudar()

    p1 = Professor("Maranhão", 1000, "Cabelos", "Mestre Supremo")
    p1.dar_aula()
    p1.estudar()

    f1 = Funcionario("Marioca", 102, "Escravo", "Administrativo")
    f1.bater_ponto()
    f1.fazer_aniversario()
    f1.estudar()

    inspect(a1, methods=True)
    inspect(p1, methods=True)
    inspect(f1, methods=True)

if __name__ == "__main__":
    main()
