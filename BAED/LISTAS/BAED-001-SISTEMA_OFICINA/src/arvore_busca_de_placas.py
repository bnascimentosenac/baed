class NoVeiculo:
    """Representa um nó da Árvore Binária de Busca (BST) indexado pela placa."""
    def __init__(self, placa: str, modelo: str, historico_revisao: str):
        self.placa = placa.upper()             # Chave de ordenação da árvore
        self.modelo = modelo
        self.revisoes = [historico_revisao]    # Lista de serviços já realizados neste carro
        self.esquerda = None                   # Subárvore com placas alfabeticamente menores
        self.direita = None                    # Subárvore com placas alfabeticamente maiores


class ArvoreVeiculos:
    """Gerencia a Árvore Binária de Busca para consulta rápida de histórico por placa."""
    def __init__(self):
        self.raiz = None  # Nó inicial (root) da árvore

    def registrar_revisao(self, placa: str, modelo: str, revisao: str):
        """Método público que inicia a inserção recursiva a partir da raiz."""
        placa = placa.upper()
        self.raiz = self._inserir(self.raiz, placa, modelo, revisao)

    def _inserir(self, no, placa: str, modelo: str, revisao: str):
        """Insere um novo veículo ou adiciona uma revisão se a placa já existir."""
        # Caso base: encontrou uma posição vazia, cria o novo nó
        if no is None:
            return NoVeiculo(placa, modelo, revisao)
            
        # Comparação alfabética para decidir o lado da árvore
        if placa < no.placa:
            no.esquerda = self._inserir(no.esquerda, placa, modelo, revisao)
        elif placa > no.placa:
            no.direita = self._inserir(no.direita, placa, modelo, revisao)
        else:
            # Placa já cadastrada: apenas anexa a nova revisão ao histórico existente
            no.revisoes.append(revisao)
            
        return no

    def buscar_por_placa(self, placa: str):
        """Busca um veículo pela placa em tempo médio O(log n)."""
        return self._buscar(self.raiz, placa.upper())

    def _buscar(self, no, placa: str):
        """Percorre esquerda ou direita descartando metade da árvore a cada passo."""
        if no is None or no.placa == placa:
            return no
        if placa < no.placa:
            return self._buscar(no.esquerda, placa)
        return self._buscar(no.direita, placa)

    def listar_em_ordem(self):
        """Exibe todos os veículos cadastrados em ordem alfabética (Percurso In-Order)."""
        self._in_order(self.raiz)

    def _in_order(self, no):
        """Percurso Em-Ordem: Esquerda -> Raiz -> Direita."""
        if no:
            self._in_order(no.esquerda)
            print(f"Placa: {no.placa} ({no.modelo}) | Revisões: {', '.join(no.revisoes)}")
            self._in_order(no.direita)