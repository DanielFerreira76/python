from rich import print
from rich.panel import Panel

class ControleRemoto:
    canal_min = 1
    canal_max = 7
    vol_min = 1
    vol_max = 4

    def __init__(self, canal = 1, volume = 1):
        self.canal:int = canal
        self.volume:int = volume
        self.ligada:bool = False

    def liga_desliga(self):
        self.ligada = not self.ligada

    def canal_mais(self):
        if self.ligada:
            if self.canal == ControleRemoto.canal_max:
                self.canal = ControleRemoto.canal_min
            else:
                self.canal += 1

    def canal_menos(self):
        if self.ligada:
            if self.canal == ControleRemoto.canal_min:
                self.canal = ControleRemoto.canal_max
            else:
                self.canal -= 1

    def volume_mais(self):
        if self.ligada:
            if self.volume != ControleRemoto.canal_max:
                self.volume += 1

    def volume_menos(self):
        if self.ligada:
            if self.volume != ControleRemoto.canal_min:
                self.volume -= 1

    def mostrar_tv(self):
        if not self.ligada:
            conteudo = "[red]:prohibited:A TV está desligada[/]"
        else:
            conteudo = "Canal   :arrow_forward:  "
            for c in range(ControleRemoto.canal_min, ControleRemoto.canal_max + 1):
                if c == self.canal:
                    conteudo += f"[green on green] {c} [/]"
                else:
                    conteudo += f" {c} "
            conteudo += "\nVolume  :arrow_forward:  "
            for vol in range(ControleRemoto.vol_min, ControleRemoto.vol_max + 1):
                if vol <= self.volume:
                    conteudo += "[black on cyan]  [/]"
                else:
                    conteudo += "[black on white]  [/]"
        tv = Panel(conteudo, title="| TV |", width=36)
        print(tv)

c = ControleRemoto()
while True:
    c.mostrar_tv()
    comando = str(input(f" < CH{c.canal} >   - VOL{c.volume} + "))
    match comando:
        case '0':
            break
        case '@':
            c.liga_desliga()
        case '<':
            c.canal_menos()
        case '>':
            c.canal_mais()
        case '-':
            c.volume_menos()
        case '+':
            c.volume_mais()
    print("\n" * 10)
