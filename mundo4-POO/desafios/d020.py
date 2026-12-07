from rich import print
from rich.panel import Panel

class Gamer:
    def __init__(self, nome, nickname):
        self.nome = nome
        self.nickname = nickname
        self.favoritos = []

    def add_favorito(self, jogo):
        self.favoritos.append(jogo)
        self.favoritos.sort()

    def ficha(self):
        conteudo = f"Nome real: [green]{self.nome}[/]\nJogos favoritos:"
        for a in self.favoritos:
            conteudo += f"\n:video_game: [blue]{a}[/]"
        tabela = Panel(conteudo, title=f"[bold green]Jogador: {self.nickname}[/]", width=50)
        print(tabela)

p1 = Gamer("Daniel", "Chico Rato")
p1.add_favorito("The Legend of Zelda: Ocarina of Time")
p1.add_favorito("Metal Gear Rising: Revengeance")
p1.add_favorito("Super Mario 64")
p1.add_favorito("The Legend of Zelda: Majora's Mask")
p1.add_favorito("LEGO Marvel Super Heroes")
p1.ficha()

p2 = Gamer("Maranhão", "Marioca Assada")
p2.add_favorito("The Legend of Zelda: The Minish Cap")
p2.add_favorito("Metal Gear Solid 3: Snake Eater")
p2.add_favorito("Super Mario Odyssey")
p2.add_favorito("The Legend of Zelda: A Link to the Past")
p2.add_favorito("Devil May Cry")
p2.add_favorito("Resident Evil 4")
p2.ficha()
