class Funcionario:
    def __init__(self, nome, setor, cargo, empresa='Curso em Vídeo'):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo
        self.empresa = empresa

    def apresentacao(self):
        return f"Olá, me chamo {self.nome} e sou {self.cargo} do setor {self.setor} da empresa {self.empresa}"

p1 = Funcionario('Daniel', 'web', 'programador')
print(p1.apresentacao())
p2 = Funcionario('Chico', 'administrativo', 'chefe')
print(p2.apresentacao())
