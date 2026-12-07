from rich import print

class Livro:
    def __init__(self, titulo, numero_de_paginas):
        self.titulo = titulo
        self.numero_de_paginas = numero_de_paginas
        self.pagina_atual = 1
        print(f":open_book: [blue]Foi aberto o livro [green]{self.titulo}[/] que tem [yellow]{self.numero_de_paginas} páginas[/].\nAtualmente a [yellow]página {self.pagina_atual}[/] está aberta[/blue]")

    def avancar_paginas(self, qtd = 1):
        c = 0
        for p in range(0, qtd):
            if not self.fim():
                self.pagina_atual += 1
                print(f"Pág. {self.pagina_atual} :arrow_forward: ", end='')
                c += 1
        print(f"[blue]Foram passadas {c} páginas, agora a [yellow]página {self.pagina_atual}[/] está aberta[/blue]")
        if self.fim():
            print(f":closed_book: [red]Chegou ao final do livro [green]{self.titulo}[/][/red]")

    def fim(self) -> bool:
        if self.pagina_atual == self.numero_de_paginas:
            return True
        else:
            return False

livro1 = Livro('A História do Maranhão', 20)
livro1.avancar_paginas(4)
livro1.avancar_paginas(10)
livro1.avancar_paginas(7)
