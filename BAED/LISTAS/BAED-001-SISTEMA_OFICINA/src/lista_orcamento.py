class ItemOrcamento:
    """Representa um nó da Lista Encadeada (uma peça ou serviço do orçamento)."""
    def __init__(self, codigo: int, descricao: str, valor: float):
        self.codigo = codigo          # Identificador único do item
        self.descricao = descricao    # Nome da peça ou serviço
        self.valor = valor            # Preço em reais
        self.proximo = None           # Ponteiro para o próximo nó da lista (inicia vazio)


class ListaOrcamento:
    """Gerencia a Lista Simplesmente Encadeada de itens do orçamento."""
    def __init__(self):
        self.cabeca = None            # Ponteiro para o primeiro item da lista (head)

    def adicionar_item(self, codigo: int, descricao: str, valor: float):
        """Insere um novo item no final da lista encadeada."""
        novo = ItemOrcamento(codigo, descricao, valor)
        
        # Caso 1: Se a lista estiver vazia, o novo item se torna a cabeça
        if not self.cabeca:
            self.cabeca = novo
            return
        
        # Caso 2: Percorre a lista até encontrar o último nó (onde proximo é None)
        atual = self.cabeca
        while atual.proximo:
            atual = atual.proximo
        
        # Liga o último nó existente ao novo nó criado
        atual.proximo = novo

    def remover_item(self, codigo: int) -> bool:
        """Busca um item pelo código e o remove ajustando os ponteiros."""
        atual = self.cabeca
        anterior = None
        
        while atual:
            if atual.codigo == codigo:
                # Se existe um nó anterior, ele passa a apontar para o nó seguinte ao removido
                if anterior:
                    anterior.proximo = atual.proximo
                # Se não existe anterior, o item removido era a cabeça da lista
                else:
                    self.cabeca = atual.proximo
                return True  # Remoção concluída com sucesso
            
            # Avança os dois ponteiros pela lista
            anterior = atual
            atual = atual.proximo
            
        return False  # Código não encontrado na lista

    def exibir_orcamento(self):
        """Percorre todos os nós da lista exibindo os dados e somando o total."""
        atual = self.cabeca
        total = 0.0
        
        if not atual:
            print("Nenhum item no orçamento.")
            return
            
        while atual:
            print(f"[{atual.codigo}] {atual.descricao} - R$ {atual.valor:.2f}")
            total += atual.valor
            atual = atual.proximo  # Avança para o próximo nó
            
        print(f"Total do Orçamento: R$ {total:.2f}")