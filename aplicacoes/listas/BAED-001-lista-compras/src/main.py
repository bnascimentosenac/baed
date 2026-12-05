class No:
    def __init__(self, item):
        self.item = item
        self.proximo = None


class ListaCompras:
    def __init__(self):
        self.inicio = None

    def adicionar(self, item):
        novo_no = No(item)
        if not self.inicio:
            self.inicio = novo_no
            return
        atual = self.inicio
        while atual.proximo:
            atual = atual.proximo
        atual.proximo = novo_no

    def remover(self, item):
        atual = self.inicio
        anterior = None
        while atual:
            if atual.item == item:
                if anterior:
                    anterior.proximo = atual.proximo
                else:
                    self.inicio = atual.proximo
                print(f"Removido: {item}")
                return
            anterior = atual
            atual = atual.proximo
        print(f"Item '{item}' não encontrado.")

    def exibir(self):
        itens = []
        atual = self.inicio
        while atual:
            itens.append(atual.item)
            atual = atual.proximo
        print("Lista de Compras:", " -> ".join(itens) if itens else "Vazia")
