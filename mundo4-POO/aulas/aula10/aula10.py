class ContaBancaria:
    def __init__(self, id, titular, saldo=0):
        self.id = id
        self._titular = titular
        self.__saldo = saldo
        print(f"Conta {self.id} de {self._titular} tem R${self.__saldo:,.2f} de saldo.")
    
    def depositar(self, valor):
        valor = abs(valor)
        self.__saldo += valor
        print(f"Depósito de R$ {valor:.2f} autorizado na conta {self.id}.")

    def sacar(self, valor):
        valor = abs(valor)
        if valor > self.__saldo:
            print(f"Saque negado de R${valor:,.2f} na conta {self.id}. Saldo insuficiente.")
        else:
            self.__saldo -= valor
            print(f"Saque de R${valor:,.2f} autorizado na conta {self.id}.")

    def __str__(self):
        return f"Estado atual da conta: {self.__dict__}"
