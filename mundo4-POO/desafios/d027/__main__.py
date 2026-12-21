from rpg import *

def main():
    p1 = Guerreiro("Maranhão", 9028792348659982)
    p2 = Mago("Darin", 3000)
    p3 = Mago("Joaquim", 100000)
    p1.atacar(p3)
    p2.atacar(p1)
    p3.atacar(p2)
    p1.curar()
    p2.curar()
    p3.curar()

if __name__ == "__main__":
    main()
