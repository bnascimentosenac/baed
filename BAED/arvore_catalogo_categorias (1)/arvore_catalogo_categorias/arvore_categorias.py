"""
Banco de Aplicações de Estruturas de Dados (BAED)
Aplicação: Catálogo de Categorias de Produtos
Estrutura utilizada: Árvore (Estrutura Hierárquica / N-ária)
"""


class NoCategoria:
    """Representa um nó (categoria) na árvore do catálogo."""

    def __init__(self, nome):
        self.nome = nome
        self.filhos = []

    def adicionar_filho(self, no_filho):
        self.filhos.append(no_filho)

    def __repr__(self):
        return f"NoCategoria('{self.nome}')"


class ArvoreCategorias:
    """Implementação de uma Árvore Hierárquica para organizar categorias de produtos."""

    def __init__(self, nome_raiz=None):
        self.raiz = NoCategoria(nome_raiz) if nome_raiz else None

    def esta_vazia(self):
        """Verifica se a árvore está vazia. Complexidade: O(1)."""
        return self.raiz is None

    def buscar(self, nome, no_atual=None):
        """Busca uma categoria pelo nome (busca em profundidade). Complexidade: O(n)."""
        if self.esta_vazia():
            return None

        if no_atual is None:
            no_atual = self.raiz

        if no_atual.nome.lower() == nome.lower():
            return no_atual

        for filho in no_atual.filhos:
            encontrado = self.buscar(nome, filho)
            if encontrado is not None:
                return encontrado

        return None

    def inserir(self, nome_pai, nome_nova_categoria):
        """
        Insere uma nova subcategoria abaixo de uma categoria pai existente.
        Complexidade: O(n) devido à busca pelo nó pai (O(1) após localizar o pai).
        """
        if self.esta_vazia():
            print("[Aviso] A árvore está vazia. Defina uma categoria raiz primeiro.")
            return False

        if self.buscar(nome_nova_categoria) is not None:
            print(f"[Aviso] A categoria '{nome_nova_categoria}' já existe no catálogo.")
            return False

        no_pai = self.buscar(nome_pai)
        if no_pai is None:
            print(f"[Erro] Categoria pai '{nome_pai}' não encontrada.")
            return False

        no_pai.adicionar_filho(NoCategoria(nome_nova_categoria))
        print(f"[Inserção] Categoria '{nome_nova_categoria}' adicionada em '{no_pai.nome}'.")
        return True

    def remover(self, nome):
        """
        Remove uma categoria (e suas subcategorias) da árvore.
        Complexidade: O(n).
        """
        if self.esta_vazia():
            print("[Aviso] A árvore está vazia. Nada para remover.")
            return False

        if self.raiz.nome.lower() == nome.lower():
            self.raiz = None
            print(f"[Remoção] Raiz '{nome}' removida. A árvore agora está vazia.")
            return True

        removido = self._remover_recursivo(self.raiz, nome)
        if removido:
            print(f"[Remoção] Categoria '{nome}' removida com sucesso.")
        else:
            print(f"[Aviso] Categoria '{nome}' não encontrada para remoção.")
        return removido

    def _remover_recursivo(self, no_atual, nome):
        for idx, filho in enumerate(no_atual.filhos):
            if filho.nome.lower() == nome.lower():
                no_atual.filhos.pop(idx)
                return True
            if self._remover_recursivo(filho, nome):
                return True
        return False

    def contar_categorias(self, no_atual=None):
        """Conta o total de categorias cadastradas na árvore. Complexidade: O(n)."""
        if self.esta_vazia():
            return 0
        if no_atual is None:
            no_atual = self.raiz
        return 1 + sum(self.contar_categorias(filho) for filho in no_atual.filhos)

    def exibir(self, no_atual=None, nivel=0):
        """Exibe a hierarquia completa da árvore de forma indentada. Complexidade: O(n)."""
        if self.esta_vazia():
            print("(Catálogo vazio)")
            return

        if no_atual is None:
            no_atual = self.raiz

        prefixo = "    " * nivel + ("|-- " if nivel > 0 else "")
        print(f"{prefixo}{no_atual.nome}")
        for filho in no_atual.filhos:
            self.exibir(filho, nivel + 1)


def executar_testes():
    """Casos de teste automatizados para validar a aplicação."""
    print("=== INICIANDO TESTES AUTOMATIZADOS (ÁRVORE - CATÁLOGO) ===\n")

    # Teste 1: Árvore vazia
    catalogo_vazio = ArvoreCategorias()
    assert catalogo_vazio.esta_vazia() is True
    assert catalogo_vazio.buscar("Eletrônicos") is None
    assert catalogo_vazio.remover("Eletrônicos") is False

    # Teste 2: Montar a raiz e os ramos da hierarquia
    catalogo = ArvoreCategorias("Loja")
    assert catalogo.esta_vazia() is False
    assert catalogo.inserir("Loja", "Eletrônicos") is True
    assert catalogo.inserir("Loja", "Informática") is True
    assert catalogo.inserir("Eletrônicos", "Celulares") is True
    assert catalogo.inserir("Celulares", "Acessórios") is True
    assert catalogo.inserir("Informática", "Notebooks") is True
    assert catalogo.contar_categorias() == 6

    print("\n--- Hierarquia Atual do Catálogo ---")
    catalogo.exibir()
    print("------------------------------------\n")

    # Teste 3: Busca por categoria existente e inexistente
    assert catalogo.buscar("Acessórios") is not None
    assert catalogo.buscar("Móveis") is None

    # Teste 4: Tentativa de inserir em categoria pai inexistente
    assert catalogo.inserir("Móveis", "Cadeiras") is False

    # Teste 5: Remoção de categoria (e suas subcategorias)
    assert catalogo.remover("Celulares") is True
    assert catalogo.buscar("Celulares") is None
    assert catalogo.buscar("Acessórios") is None
    assert catalogo.contar_categorias() == 4

    print("\n--- Hierarquia Após Remoção ---")
    catalogo.exibir()
    print("-------------------------------\n")

    print("=== TODOS OS TESTES PASSARAM COM SUCESSO! ===\n")


def menu_interativo():
    """Menu opcional no terminal para demonstração ao vivo."""
    catalogo = ArvoreCategorias("Loja")
    catalogo.inserir("Loja", "Eletrônicos")
    catalogo.inserir("Eletrônicos", "Celulares")
    catalogo.inserir("Celulares", "Acessórios")

    while True:
        print("\n1 - Inserir nova categoria")
        print("2 - Buscar categoria")
        print("3 - Remover categoria")
        print("4 - Exibir catálogo completo")
        print("5 - Rodar testes automatizados")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            pai = input("Digite o nome da categoria pai: ").strip()
            nova = input("Digite o nome da nova categoria: ").strip()
            catalogo.inserir(pai, nova)
        elif opcao == "2":
            nome = input("Digite o nome da categoria para buscar: ").strip()
            resultado = catalogo.buscar(nome)
            if resultado:
                print(f"[Encontrado] Categoria '{resultado.nome}' localizada com {len(resultado.filhos)} subcategoria(s).")
            else:
                print(f"[Não encontrado] Categoria '{nome}' não existe no catálogo.")
        elif opcao == "3":
            nome = input("Digite o nome da categoria para remover: ").strip()
            catalogo.remover(nome)
        elif opcao == "4":
            print("\n--- Catálogo Atual ---")
            catalogo.exibir()
        elif opcao == "5":
            executar_testes()
        elif opcao == "0":
            print("Encerrando...")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    executar_testes()
    # Descomente a linha abaixo se quiser usar o menu interativo no terminal:
    # menu_interativo()
