import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))
from main import FilaAtendimento


if __name__ == "__main__":
    fila = FilaAtendimento()
    fila.enqueue("S01 - Ana")
    fila.enqueue("S02 - Carlos")
    fila.enqueue("S03 - Beatriz")
    fila.exibir()

    fila.dequeue()
    fila.dequeue()
    fila.exibir()

    fila.dequeue()
    fila.dequeue()
