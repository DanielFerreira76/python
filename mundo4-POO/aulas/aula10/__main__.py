from aula10 import ContaBancaria

def main():
    pessoa1 = ContaBancaria(1, "Daniel", 10000)
    pessoa1.depositar(1000)
    pessoa1.sacar(5000)
    print(pessoa1)

if __name__ == "__main__":
    main()
