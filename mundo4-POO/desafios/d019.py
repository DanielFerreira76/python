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
                c += 1
                print(f"Pág. {self.pagina_atual} :arrow_foward: ", end='')

    def fim(self) -> bool:
        if self.pagina_atual == self.numero_de_paginas:
            return True
        else:
            return False

livro1 = Livro('A História do Marnhão', 2)
livro1.avancar_paginas()
