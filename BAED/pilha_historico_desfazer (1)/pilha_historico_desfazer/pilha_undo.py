"""
Banco de Aplicações de Estruturas de Dados (BAED)
Aplicação: Histórico de "Desfazer" (Undo) em Editor de Texto
Estrutura utilizada: Pilha (Stack - LIFO)
"""


class Pilha:
    """Implementação explícita de uma Pilha (LIFO - Last In, First Out)."""

    def __init__(self):
        self._itens = []

    def push(self, item):
        """Insere um elemento no topo da pilha. Complexidade: O(1)."""
        self._itens.append(item)

    def pop(self):
        """Remove e retorna o elemento do topo da pilha. Complexidade: O(1)."""
        if self.esta_vazia():
            raise IndexError("Erro: Não é possível desfazer. A pilha está vazia.")
        return self._itens.pop()

    def top(self):
        """Retorna o elemento do topo sem removê-lo. Complexidade: O(1)."""
        if self.esta_vazia():
            return None
        return self._itens[-1]

    def esta_vazia(self):
        """Verifica se a pilha está vazia. Complexidade: O(1)."""
        return len(self._itens) == 0

    def tamanho(self):
        """Retorna a quantidade de elementos na pilha. Complexidade: O(1)."""
        return len(self._itens)

    def exibir(self):
        """Exibe os elementos da pilha do topo para a base. Complexidade: O(n)."""
        if self.esta_vazia():
            return "[Pilha vazia]"
        return " -> ".join(reversed([str(item) for item in self._itens]))


class EditorTextoComUndo:
    """Simulador de editor de texto utilizando Pilha para a função Desfazer."""

    def __init__(self):
        self.historico_acoes = Pilha()
        self.linhas_documento = []

    def escrever_linha(self, texto):
        self.linhas_documento.append(texto)
        self.historico_acoes.push(("ESCREVER", texto))
        print(f"[Ação registrada] Linha adicionada: '{texto}'")

    def desfazer(self):
        if self.historico_acoes.esta_vazia():
            print("[Aviso] Nada para desfazer! O histórico está vazio.")
            return None

        tipo_acao, conteudo = self.historico_acoes.pop()
        if tipo_acao == "ESCREVER" and self.linhas_documento:
            self.linhas_documento.pop()
        print(f"[Desfazer] Última ação revertida: {tipo_acao} ('{conteudo}')")
        return (tipo_acao, conteudo)

    def mostrar_documento(self):
        print("
--- Documento Atual ---")
        if not self.linhas_documento:
            print("(Documento em branco)")
        else:
            for idx, linha in enumerate(self.linhas_documento, start=1):
                print(f"{idx}: {linha}")
        print(f"Topo do histórico (próximo a desfazer): {self.historico_acoes.top()}")
        print("-----------------------
")


def executar_testes():
    """Casos de teste automatizados para validar a aplicação."""
    print("=== INICIANDO TESTES AUTOMATIZADOS (PILHA - UNDO) ===
")
    editor = EditorTextoComUndo()

    # Teste 1: Verificar pilha inicialmente vazia e tentar desfazer
    assert editor.historico_acoes.esta_vazia() is True
    assert editor.desfazer() is None

    # Teste 2: Inserir 3 ações (push)
    editor.escrever_linha("Título: Trabalho de Estruturas de Dados")
    editor.escrever_linha("Integrantes: Preencher nomes do grupo")
    editor.escrever_linha("Rascunho temporário que será apagado")
    assert editor.historico_acoes.tamanho() == 3
    assert editor.historico_acoes.top() == ("ESCREVER", "Rascunho temporário que será apagado")
    editor.mostrar_documento()

    # Teste 3: Desfazer duas ações (pop - LIFO)
    acao1 = editor.desfazer()
    assert acao1 == ("ESCREVER", "Rascunho temporário que será apagado")
    acao2 = editor.desfazer()
    assert acao2 == ("ESCREVER", "Integrantes: Preencher nomes do grupo")
    assert editor.historico_acoes.tamanho() == 1
    assert len(editor.linhas_documento) == 1
    editor.mostrar_documento()

    # Teste 4: Desfazer última ação restante e validar pilha vazia novamente
    editor.desfazer()
    assert editor.historico_acoes.esta_vazia() is True
    assert len(editor.linhas_documento) == 0

    print("=== TODOS OS TESTES PASSARAM COM SUCESSO! ===
")


def menu_interativo():
    """Menu opcional no terminal para demonstração ao vivo."""
    editor = EditorTextoComUndo()
    while True:
        print("1 - Escrever nova linha")
        print("2 - Desfazer última ação (Undo)")
        print("3 - Mostrar documento e topo da pilha")
        print("4 - Rodar testes automatizados")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            texto = input("Digite o texto da linha: ")
            editor.escrever_linha(texto)
        elif opcao == "2":
            editor.desfazer()
        elif opcao == "3":
            editor.mostrar_documento()
        elif opcao == "4":
            executar_testes()
        elif opcao == "0":
            print("Encerrando...")
            break
        else:
            print("Opção inválida.
")


if __name__ == "__main__":
    executar_testes()
    # Descomente a linha abaixo se quiser usar o menu interativo no terminal:
    # menu_interativo()
