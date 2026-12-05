class No:
    def __init__(self, url):
        self.url = url
        self.proximo = None


class HistoricoNavegacao:
    def __init__(self):
        self.topo = None

    def push(self, url):
        novo_no = No(url)
        novo_no.proximo = self.topo
        self.topo = novo_no
        print(f"Acessando: {url}")

    def pop(self):
        if not self.topo:
            print("Histórico vazio! Não há página anterior.")
            return None
        pagina_saida = self.topo.url
        self.topo = self.topo.proximo
        print(f"Voltando de: {pagina_saida}")
        return pagina_saida

    def top(self):
        if not self.topo:
            print("Nenhuma página aberta.")
        else:
            print(f"Página atual: {self.topo.url}")
