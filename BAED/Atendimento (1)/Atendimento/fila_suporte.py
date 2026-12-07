import sys
from datetime import datetime


class Chamado:
    """Um cliente aguardando atendimento."""

    def __init__(self, senha, cliente, assunto):
        self.senha = senha
        self.cliente = cliente
        self.assunto = assunto
        self.chegada = datetime.now()

    def __str__(self):
        return f"Senha {self.senha:03d} | {self.cliente} | {self.assunto}"


class No:
    def __init__(self, chamado):
        self.chamado = chamado
        self.prox = None


class FilaAtendimento:
    """Fila FIFO de chamados de suporte."""

    def __init__(self):
        self.inicio = None   # próximo a ser atendido
        self.fim = None      # último que chegou
        self.tamanho = 0
        self._proxima_senha = 1
        self.atendidos = 0

    def vazia(self):
        return self.inicio is None

    def __len__(self):
        return self.tamanho

    def enfileirar(self, cliente, assunto):
        """Cliente chega e entra no fim da fila. Retorna o chamado criado."""
        chamado = Chamado(self._proxima_senha, cliente, assunto)
        self._proxima_senha += 1
        novo = No(chamado)
        if self.vazia():
            self.inicio = novo
        else:
            self.fim.prox = novo
        self.fim = novo
        self.tamanho += 1
        return chamado

    def desenfileirar(self):
        """Atende o primeiro da fila. Retorna o chamado ou None se vazia."""
        if self.vazia():
            return None
        no = self.inicio
        self.inicio = no.prox
        if self.inicio is None:   # a fila esvaziou
            self.fim = None
        self.tamanho -= 1
        self.atendidos += 1
        return no.chamado

    def proximo(self):
        """Espia quem é o próximo sem retirar da fila."""
        return self.inicio.chamado if self.inicio else None

    def posicao_de(self, senha):
        """Posição do cliente na fila (1 = próximo). None se não estiver."""
        no, pos = self.inicio, 1
        while no:
            if no.chamado.senha == senha:
                return pos
            no = no.prox
            pos += 1
        return None

    def cancelar(self, senha):
        """Remove da fila um cliente que desistiu. Retorna o chamado ou None."""
        anterior, no = None, self.inicio
        while no:
            if no.chamado.senha == senha:
                if anterior is None:
                    self.inicio = no.prox
                else:
                    anterior.prox = no.prox
                if no is self.fim:
                    self.fim = anterior
                self.tamanho -= 1
                return no.chamado
            anterior, no = no, no.prox
        return None

    def listar(self):
        print(f"\n=== Fila de atendimento ({self.tamanho} aguardando) ===")
        if self.vazia():
            print("  (ninguém na fila)")
            return
        no, pos = self.inicio, 1
        while no:
            print(f"  {pos:>2}º  {no.chamado}")
            no = no.prox
            pos += 1


# ======================= interface =======================
def ler_inteiro(msg):
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("Digite um número inteiro.")


def menu():
    fila = FilaAtendimento()
    opcoes = """
--- SUPORTE ---
1 - Novo cliente (entrar na fila)
2 - Chamar próximo cliente
3 - Ver próximo da fila
4 - Listar fila
5 - Consultar posição pela senha
6 - Cancelar atendimento (desistência)
7 - Estatísticas
0 - Sair"""
    while True:
        print(opcoes)
        op = input("Escolha: ").strip()
        if op == "1":
            cliente = input("Nome do cliente: ").strip()
            assunto = input("Assunto: ").strip()
            c = fila.enfileirar(cliente, assunto)
            print(f"Cliente na fila. Senha: {c.senha:03d} (posição {len(fila)})")
        elif op == "2":
            c = fila.desenfileirar()
            print(f"Atendendo agora: {c}" if c else "Ninguém na fila.")
        elif op == "3":
            c = fila.proximo()
            print(f"Próximo: {c}" if c else "Ninguém na fila.")
        elif op == "4":
            fila.listar()
        elif op == "5":
            pos = fila.posicao_de(ler_inteiro("Senha: "))
            print(f"Posição na fila: {pos}º" if pos else "Senha não está na fila.")
        elif op == "6":
            c = fila.cancelar(ler_inteiro("Senha: "))
            print(f"Cancelado: {c}" if c else "Senha não está na fila.")
        elif op == "7":
            print(f"Aguardando: {len(fila)} | Já atendidos: {fila.atendidos}")
        elif op == "0":
            print("Encerrando atendimento.")
            break
        else:
            print("Opção inválida.")


def demo():
    fila = FilaAtendimento()
    print("-- Chegada dos clientes --")
    for cliente, assunto in [
        ("Ana", "Esqueci a senha"),
        ("Bruno", "Internet lenta"),
        ("Carla", "Erro no pagamento"),
        ("Diego", "Trocar plano"),
    ]:
        c = fila.enfileirar(cliente, assunto)
        print(f"{cliente} recebeu a senha {c.senha:03d}")
    fila.listar()

    print("\n-- Próximo da fila (sem retirar):", fila.proximo())
    print("Posição da senha 003:", fila.posicao_de(3))

    print("\n-- Atendimento --")
    print("Atendendo:", fila.desenfileirar())
    print("Atendendo:", fila.desenfileirar())

    print("\n-- Carla desistiu (senha 003) --")
    print("Cancelado:", fila.cancelar(3))
    fila.listar()

    print("\n-- Novo cliente chega --")
    c = fila.enfileirar("Eva", "Cancelar assinatura")
    print(f"Eva recebeu a senha {c.senha:03d}")
    fila.listar()

    print("\n-- Esvaziando a fila --")
    while not fila.vazia():
        print("Atendendo:", fila.desenfileirar())
    print("Tentando atender com a fila vazia:", fila.desenfileirar())
    print(f"Total atendidos: {fila.atendidos}")


if __name__ == "__main__":
    if "--demo" in sys.argv:
        demo()
    else:
        menu()
