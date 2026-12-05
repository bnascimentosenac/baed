import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))
from main import CatalogoProdutos


if __name__ == "__main__":
    catalogo = CatalogoProdutos()
    catalogo.inserir(50, "Teclado Mecânico")
    catalogo.inserir(30, "Mouse Sem Fio")
    catalogo.inserir(70, "Monitor 24''")
    catalogo.inserir(20, "Cabo HDMI")
    catalogo.inserir(40, "Headset USB")

    catalogo.exibir_ordenado()
    print("Busca código 40:", catalogo.buscar(40) or "Não encontrado")
    print("Busca código 99:", catalogo.buscar(99) or "Não encontrado")
