"""Árvore binária de busca de produtos, ordenada pela data de vencimento."""

import calendar
from datetime import date, datetime, timedelta


class Produto:
    def __init__(self, nome, validade):
        self.nome = nome
        self.validade = validade

    def __str__(self):
        return f"{self.nome} - vence em {self.validade:%d/%m/%Y}"


class No:
    def __init__(self, produto):
        self.validade = produto.validade  # chave da árvore
        self.produtos = [produto]         # produtos com a mesma data
        self.esquerda = None              # datas anteriores
        self.direita = None               # datas posteriores


class ArvoreValidade:
    def __init__(self):
        self.raiz = None

    def inserir(self, produto):
        self.raiz = self._inserir(self.raiz, produto)

    def _inserir(self, no, produto):
        if no is None:
            return No(produto)
        if produto.validade < no.validade:
            no.esquerda = self._inserir(no.esquerda, produto)
        elif produto.validade > no.validade:
            no.direita = self._inserir(no.direita, produto)
        else:
            no.produtos.append(produto)
        return no

    def buscar_intervalo(self, inicio, fim):
        """Retorna, em ordem de data, os produtos que vencem entre inicio e fim."""
        resultado = []
        self._buscar_intervalo(self.raiz, inicio, fim, resultado)
        return resultado

    def _buscar_intervalo(self, no, inicio, fim, resultado):
        if no is None:
            return
        if no.validade > inicio:  # só desce à esquerda se puder haver algo lá
            self._buscar_intervalo(no.esquerda, inicio, fim, resultado)
        if inicio <= no.validade <= fim:
            resultado.extend(no.produtos)
        if no.validade < fim:     # só desce à direita se puder haver algo lá
            self._buscar_intervalo(no.direita, inicio, fim, resultado)

    def classificar(self, hoje=None):
        """Separa os produtos em vencidos, próximos do vencimento e válidos."""
        hoje = hoje or date.today()
        ultimo_dia = calendar.monthrange(hoje.year, hoje.month)[1]
        fim_do_mes = date(hoje.year, hoje.month, ultimo_dia)
        um_dia = timedelta(days=1)

        return {
            "PRODUTOS VENCIDOS": self.buscar_intervalo(date.min, hoje - um_dia),
            "PRÓXIMOS DO VENCIMENTO (vencem neste mês)":
                self.buscar_intervalo(hoje, fim_do_mes),
            "DENTRO DA VALIDADE": self.buscar_intervalo(fim_do_mes + um_dia, date.max),
        }


def listar(arvore):
    print(f"\nData de hoje: {date.today():%d/%m/%Y}")
    for categoria, produtos in arvore.classificar().items():
        print(f"\n=== {categoria} ===")
        if not produtos:
            print("  Nenhum produto.")
        for produto in produtos:
            print(f"  {produto}")


def cadastrar(arvore):
    nome = input("Nome do produto: ").strip()
    if not nome:
        print("O nome não pode ficar vazio.")
        return
    try:
        texto = input("Data de vencimento (dd/mm/aaaa): ").strip()
        validade = datetime.strptime(texto, "%d/%m/%Y").date()
    except ValueError:
        print("Data inválida. Use o formato dd/mm/aaaa.")
        return
    arvore.inserir(Produto(nome, validade))
    print("Produto cadastrado!")


def main():
    arvore = ArvoreValidade()

    # Produtos de exemplo, com datas relativas ao dia de hoje
    hoje = date.today()
    exemplos = [
        ("Leite", 0),
        ("Iogurte", -10),
        ("Arroz", 180),
        ("Queijo", -45),
        ("Feijão", 90),
    ]
    for nome, dias in exemplos:
        arvore.inserir(Produto(nome, hoje + timedelta(days=dias)))

    while True:
        print("\n1 - Cadastrar produto")
        print("2 - Listar produtos por validade")
        print("0 - Sair")
        opcao = input("Opção: ").strip()

        if opcao == "1":
            cadastrar(arvore)
        elif opcao == "2":
            listar(arvore)
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
