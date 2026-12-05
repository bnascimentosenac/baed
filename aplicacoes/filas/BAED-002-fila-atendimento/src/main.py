class No:
    def __init__(self, senha):
        self.senha = senha
        self.proximo = None


class FilaAtendimento:
    def __init__(self):
        self.inicio = None
        self.fim = None

    def enqueue(self, senha):
        novo_no = No(senha)
        if not self.fim:
            self.inicio = self.fim = novo_no
            return
        self.fim.proximo = novo_no
        self.fim = novo_no

    def dequeue(self):
        if not self.inicio:
            print("Fila vazia! Ninguém para atender.")
            return None
        atendido = self.inicio.senha
        self.inicio = self.inicio.proximo
        if not self.inicio:
            self.fim = None
        print(f"Chamando para atendimento: {atendido}")
        return atendido

    def exibir(self):
        fila = []
        atual = self.inicio
        while atual:
            fila.append(atual.senha)
            atual = atual.proximo
        print("Aguardando na fila:", fila if fila else "Ninguém")
