from abc import ABC, abstractmethod

class Funcionario(ABC):
    sal_min = 1612
    inss = 7.5

    def __init__(self, nome = None, sal_bruto, salario):
        self.nome = nome
        self.sal_bruto = sal_bruto
        self.salario = salario

    def analisar_sal(self):
        pass

    @abstractmethod
    def calc_sal(self):
        pass


class Horista(Funcionario):
    pass


class Mensalista(Funcionario):
    pass
