import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))
from main import ListaCompras


if __name__ == "__main__":
    lista = ListaCompras()
    lista.adicionar("Arroz")
    lista.adicionar("Feijão")
    lista.adicionar("Café")
    lista.exibir()

    lista.remover("Feijão")
    lista.remover("Açúcar")
    lista.exibir()
