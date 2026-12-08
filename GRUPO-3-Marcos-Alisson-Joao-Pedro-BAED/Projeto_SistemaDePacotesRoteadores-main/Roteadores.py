"""
BAED - Banco de Aplicacoes de Estruturas de Dados
Aplicacao: Fila (Queue) aplicada a buffers de saida de roteadores/switches

Problema:
Em um roteador ou switch, cada porta de saida possui um buffer (fila) onde
os pacotes aguardam para serem transmitidos. Os pacotes devem ser
encaminhados na MESMA ordem em que chegaram (para nao causar reordenamento
na rede), e o buffer tem capacidade limitada: quando esta cheio, novos
pacotes sao descartados (politica "tail drop").
"""

from collections import deque


class Pacote:
    """Representa um pacote de rede."""

    def __init__(self, id_pacote, origem, destino, tamanho_bytes):
        self.id_pacote = id_pacote
        self.origem = origem
        self.destino = destino
        self.tamanho_bytes = tamanho_bytes

    def __repr__(self):
        return f"Pacote(#{self.id_pacote} {self.origem}->{self.destino}, {self.tamanho_bytes}B)"


class FilaDePorta:
    """Fila FIFO (buffer) de uma porta de saida de um roteador/switch."""

    def __init__(self, capacidade_maxima):
        self._fila = deque()
        self.capacidade_maxima = capacidade_maxima
        self.pacotes_descartados = 0
        self.pacotes_processados = 0

    def enfileirar(self, pacote):
        """Adiciona um pacote no final da fila. Retorna False se descartado (buffer cheio)."""
        if len(self._fila) >= self.capacidade_maxima:
            self.pacotes_descartados += 1
            return False
        self._fila.append(pacote)
        return True

    def desenfileirar(self):
        """Remove e retorna o pacote do inicio da fila (proximo a ser transmitido)."""
        if self.esta_vazia():
            return None
        pacote = self._fila.popleft()
        self.pacotes_processados += 1
        return pacote

    def esta_vazia(self):
        return len(self._fila) == 0

    def esta_cheia(self):
        return len(self._fila) >= self.capacidade_maxima

    def tamanho(self):
        return len(self._fila)

    def descartar_pacote(self, id_pacote):
        """
        Remove da fila um pacote especifico pelo id, mesmo que ele nao
        esteja no inicio (ex.: cancelamento manual, antes de ser transmitido).
        Retorna True se encontrou e removeu, False se o id nao estava na fila.
        Custo O(n), pois pode estar em qualquer posicao da fila.
        """
        for pacote in self._fila:
            if pacote.id_pacote == id_pacote:
                self._fila.remove(pacote)
                self.pacotes_descartados += 1
                return True
        return False


class Roteador:
    """Roteador/switch com uma fila (buffer) por porta de saida."""

    def __init__(self, nome, portas, capacidade_por_porta=5):
        self.nome = nome
        self.portas = {p: FilaDePorta(capacidade_por_porta) for p in portas}

    def encaminhar(self, pacote, porta_saida):
        """Recebe um pacote e o coloca na fila da porta de saida escolhida."""
        if porta_saida not in self.portas:
            raise ValueError(f"Porta {porta_saida} nao existe neste roteador.")
        aceito = self.portas[porta_saida].enfileirar(pacote)
        status = "enfileirado" if aceito else "DESCARTADO (buffer cheio)"
        print(f"[{self.nome}] {pacote} -> porta {porta_saida}: {status}")
        return aceito

    def descartar(self, id_pacote, porta):
        """Cancela manualmente um pacote que ja esta na fila daquela porta (antes de ser transmitido)."""
        if porta not in self.portas:
            raise ValueError(f"Porta {porta} nao existe neste roteador.")
        removido = self.portas[porta].descartar_pacote(id_pacote)
        status = "descartado manualmente" if removido else "nao encontrado na fila"
        print(f"[{self.nome}] pacote #{id_pacote} na porta {porta}: {status}")
        return removido

    def transmitir_ciclo(self):
        """
        Um ciclo de transmissao: cada porta que tiver pacote na fila
        transmite UM pacote (politica round-robin entre as portas,
        garantindo que nenhuma porta monopolize o enlace).
        """
        for porta, fila in self.portas.items():
            pacote = fila.desenfileirar()
            if pacote is not None:
                print(f"[{self.nome}] porta {porta} transmitiu: {pacote}")

    def relatorio(self):
        print(f"\n--- Relatorio do roteador {self.nome} ---")
        for porta, fila in self.portas.items():
            print(f"Porta {porta}: {fila.tamanho()} na fila | "
                  f"{fila.pacotes_processados} transmitidos | "
                  f"{fila.pacotes_descartados} descartados")


def simulacao():
    roteador = Roteador("R1", portas=["eth0", "eth1", "eth2"], capacidade_por_porta=3)

    chegada = [
        Pacote(1, "10.0.0.1", "192.168.1.5", 512, ),
        Pacote(2, "10.0.0.2", "192.168.1.5", 1500),
        Pacote(3, "10.0.0.3", "8.8.8.8", 64),
        Pacote(4, "10.0.0.4", "192.168.1.5", 512),
        Pacote(5, "10.0.0.5", "192.168.1.5", 512),  # eth0 vai encher aqui
        Pacote(6, "10.0.0.6", "192.168.1.5", 512),  # este sera descartado em eth0
        Pacote(7, "10.0.0.7", "1.1.1.1", 128),
    ]
    destino_da_porta = {
        "192.168.1.5": "eth0",
        "8.8.8.8": "eth1",
        "1.1.1.1": "eth2",
    }

    print("=== Chegada de pacotes (encaminhamento para as filas de saida) ===")
    for pacote in chegada:
        porta = destino_da_porta[pacote.destino]
        roteador.encaminhar(pacote, porta)

    roteador.relatorio()

    print("\n=== Transmissao (round-robin entre as portas) ===")
    for ciclo in range(1, 4):
        print(f"-- ciclo {ciclo} --")
        roteador.transmitir_ciclo()

    roteador.relatorio()
    return roteador


def simulacao_interativa():
    """Menu interativo: o usuário digita os pacotes e manda transmitir."""
    portas = ["eth0", "eth1", "eth2"]
    try:
        capacidade = int(input("Capacidade do buffer de cada porta (ex.: 3): ").strip())
    except ValueError:
        capacidade = 3
        print("Valor inválido, usando capacidade 3.")

    roteador = Roteador("R1", portas, capacidade_por_porta=capacidade)
    proximo_id = 1

    while True:
        print(f"\nPortas disponíveis: {', '.join(portas)}")
        print("1. Enviar pacote")
        print("2. Transmitir um ciclo (round-robin)")
        print("3. Ver relatório")
        print("4. Descartar um pacote já enviado (cancelar)")
        print("5. Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            origem = input("Origem (ex.: 10.0.0.1): ").strip()
            destino = input("Destino (ex.: 192.168.1.5): ").strip()
            try:
                tamanho = int(input("Tamanho do pacote (bytes): ").strip())
            except ValueError:
                print("Tamanho inválido. Pacote não enviado.")
                continue
            porta = input(f"Porta de saída ({'/'.join(portas)}): ").strip()
            if porta not in portas:
                print("Porta inválida.")
                continue
            pacote = Pacote(proximo_id, origem, destino, tamanho)
            proximo_id += 1
            roteador.encaminhar(pacote, porta)

        elif opcao == "2":
            roteador.transmitir_ciclo()

        elif opcao == "3":
            roteador.relatorio()

        elif opcao == "4":
            try:
                id_pacote = int(input("ID do pacote a descartar: ").strip())
            except ValueError:
                print("ID inválido.")
                continue
            porta = input(f"Em qual porta ele está ({'/'.join(portas)}): ").strip()
            if porta not in portas:
                print("Porta inválida.")
                continue
            roteador.descartar(id_pacote, porta)

        elif opcao == "5":
            print("Encerrando simulação.")
            break

        else:
            print("Opção inválida. Escolha um valor de 1 a 5.")


if __name__ == "__main__":
    simulacao_interativa()