class NoProduto:
    def __init__(self, codigo, nome):
        self.codigo = codigo
        self.nome = nome
        self.esquerda = None
        self.direita = None


class CatalogoProdutos:
    def __init__(self):
        self.raiz = None

    def inserir(self, codigo, nome):
        self.raiz = self._inserir_rec(self.raiz, codigo, nome)

    def _inserir_rec(self, atual, codigo, nome):
        if atual is None:
            return NoProduto(codigo, nome)
        if codigo < atual.codigo:
            atual.esquerda = self._inserir_rec(atual.esquerda, codigo, nome)
        elif codigo > atual.codigo:
            atual.direita = self._inserir_rec(atual.direita, codigo, nome)
        return atual

    def buscar(self, codigo):
        return self._buscar_rec(self.raiz, codigo)

    def _buscar_rec(self, atual, codigo):
        if atual is None:
            return None
        if codigo == atual.codigo:
            return atual.nome
        if codigo < atual.codigo:
            return self._buscar_rec(atual.esquerda, codigo)
        return self._buscar_rec(atual.direita, codigo)

    def exibir_ordenado(self):
        print("Catálogo ordenado por código:")
        self._in_order(self.raiz)

    def _in_order(self, atual):
        if atual:
            self._in_order(atual.esquerda)
            print(f"  Código {atual.codigo}: {atual.nome}")
            self._in_order(atual.direita)
