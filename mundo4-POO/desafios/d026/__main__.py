from salarios import *

def main():
    f1 = Horista("Daniel", 200, 180)
    f1.calc_sal()
    f1.analisar_sal()
    f2 = Mensalista("José", 20000)
    f2.calc_sal()
    f2.analisar_sal()

if __name__ == "__main__":
    main()
