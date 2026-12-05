class CarroEstacionado:
    """Representa um nó da Pilha (um veículo estacionado no corredor estreito)."""
    def __init__(self, placa: str, modelo: str):
        self.placa = placa
        self.modelo = modelo
        self.abaixo = None  # Ponteiro para o carro que está logo atrás/abaixo dele


class PilhaGaragem:
    """Implementa uma Pilha (LIFO: Last-In, First-Out / Último a entrar, primeiro a sair)."""
    def __init__(self, capacidade: int = 5):
        self.topo = None              # Ponteiro para o carro mais próximo da saída (top)
        self.capacidade = capacidade  # Limite físico de vagas no corredor
        self.tamanho = 0              # Contador atual de carros estacionados

    def estacionar(self, placa: str, modelo: str) -> bool:
        """Operação Push: coloca um veículo no topo da pilha (entrada da vaga)."""
        if self.tamanho >= self.capacidade:
            return False  # Corredor cheio (Stack Overflow evitado)
            
        novo = CarroEstacionado(placa, modelo)
        novo.abaixo = self.topo  # O novo carro fica na frente do antigo topo
        self.topo = novo         # Atualiza o topo para ser o novo carro
        self.tamanho += 1
        return True

    def retirar_do_topo(self):
        """Operação Pop: retira e retorna o veículo que está na boca da vaga (topo)."""
        if not self.topo:
            return None  # Garagem vazia (Stack Underflow evitado)
            
        removido = self.topo           # Salva o carro do topo
        self.topo = self.topo.abaixo   # O carro de trás assume o topo
        self.tamanho -= 1
        return removido

    def manobrar_ate_placa(self, placa_alvo: str):
        """Desempilha carros temporariamente até liberar o veículo desejado."""
        manobrados = []  # Lista auxiliar para guardar os carros retirados do caminho
        
        # Enquanto houver carros e o topo não for a placa procurada, vai desempilhando
        while self.topo and self.topo.placa != placa_alvo:
            manobrados.append(self.retirar_do_topo())
        
        # Se esvaziou a pilha e não achou a placa, devolve todos os carros manobrados
        if not self.topo:
            while manobrados:
                carro = manobrados.pop()
                self.estacionar(carro.placa, carro.modelo)
            return None, []
        
        # Remove o carro alvo que agora está livre no topo
        carro_liberado = self.retirar_do_topo()
        return carro_liberado, manobrados

    def exibir_vaga(self):
        """Mostra a disposição física dos carros da saída (topo) até o fundo."""
        atual = self.topo
        if not atual:
            print("Corredor de vagas vazio.")
            return
            
        print("--- SAÍDA (TOPO) ---")
        while atual:
            print(f"[{atual.placa} - {atual.modelo}]")
            atual = atual.abaixo
        print("--- FUNDO DA GARAGEM ---")