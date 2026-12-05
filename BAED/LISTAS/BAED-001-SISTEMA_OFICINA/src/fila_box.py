class CarroBox:
    """Representa um nó da Fila (um veículo aguardando atendimento no box)."""
    def __init__(self, placa: str, modelo: str, servico: str):
        self.placa = placa
        self.modelo = modelo
        self.servico = servico
        self.proximo = None  # Aponta para o veículo que chegou logo atrás


class FilaBox:
    """Implementa uma Fila dinâmica (FIFO: First-In, First-Out / Primeiro a entrar, primeiro a sair)."""
    def __init__(self):
        self.inicio = None   # Ponteiro para o primeiro carro da fila (quem será atendido)
        self.fim = None      # Ponteiro para o último carro da fila (onde novos entram)

    def enfileirar(self, placa: str, modelo: str, servico: str):
        """Operação Enqueue: adiciona um veículo no final da fila."""
        novo = CarroBox(placa, modelo, servico)
        
        # Se a fila estiver vazia, início e fim apontam para o mesmo veículo
        if not self.fim:
            self.inicio = self.fim = novo
            return
            
        # Liga o antigo último veículo ao novo e atualiza o ponteiro 'fim'
        self.fim.proximo = novo
        self.fim = novo

    def chamar_proximo(self):
        """Operação Dequeue: remove e retorna o primeiro veículo da fila para o box."""
        if not self.inicio:
            return None  # Fila vazia
            
        atendido = self.inicio               # Guarda o carro que está na frente
        self.inicio = self.inicio.proximo    # O segundo da fila passa a ser o primeiro
        
        # Se a fila ficou vazia após a remoção, zera também o ponteiro 'fim'
        if not self.inicio:
            self.fim = None
            
        return atendido

    def listar_fila(self):
        """Exibe todos os veículos aguardando atendimento, do início ao fim."""
        atual = self.inicio
        if not atual:
            print("Nenhum veículo aguardando na fila do box.")
            return
            
        posicao = 1
        while atual:
            print(f"{posicao}º - {atual.placa} ({atual.modelo}) | Serviço: {atual.servico}")
            atual = atual.proximo
            posicao += 1