"""Calculadora RPN (Notação Polonesa Reversa) baseada em pilha."""

import math
import operator


class ErroRPN(Exception):
    """Erro de uso da calculadora (pilha insuficiente, token inválido etc.)."""


class Pilha:
    """Pilha LIFO: o último a entrar é o primeiro a sair."""

    def __init__(self):
        self._itens = []

    def empilhar(self, valor):
        self._itens.append(valor)

    def desempilhar(self):
        if not self._itens:
            raise ErroRPN("pilha vazia")
        return self._itens.pop()

    def topo(self):
        if not self._itens:
            raise ErroRPN("pilha vazia")
        return self._itens[-1]

    def limpar(self):
        self._itens.clear()

    def copiar(self):
        return self._itens.copy()

    def restaurar(self, itens):
        self._itens = itens.copy()

    def __len__(self):
        return len(self._itens)

    def __str__(self):
        if not self._itens:
            return "[ ]"
        return "[ " + "  ".join(f"{v:.12g}" for v in self._itens) + " ]"


class CalculadoraRPN:
    BINARIAS = {
        "+": operator.add,
        "-": operator.sub,
        "*": operator.mul,
        "/": operator.truediv,
        "//": operator.floordiv,
        "%": operator.mod,
        "^": math.pow,
    }

    UNARIAS = {
        "raiz": math.sqrt,
        "neg": operator.neg,
        "abs": abs,
        "inv": lambda x: 1 / x,
        "ln": math.log,
        "log": math.log10,
        "sen": math.sin,  # ângulos em radianos
        "cos": math.cos,
        "tan": math.tan,
    }

    CONSTANTES = {"pi": math.pi, "e": math.e}

    def __init__(self):
        self.pilha = Pilha()

    def avaliar(self, expressao):
        """Processa os tokens da expressão.

        Se algum token falhar, a pilha volta ao estado anterior à linha.
        """
        copia = self.pilha.copiar()
        try:
            for token in expressao.lower().split():
                self._processar(token)
        except ErroRPN:
            self.pilha.restaurar(copia)
            raise

    def _processar(self, token):
        if token in self.BINARIAS:
            self._exigir(2, token)
            b = self.pilha.desempilhar()  # topo é o segundo operando
            a = self.pilha.desempilhar()
            self._calcular(self.BINARIAS[token], a, b)
        elif token in self.UNARIAS:
            self._exigir(1, token)
            self._calcular(self.UNARIAS[token], self.pilha.desempilhar())
        elif token in self.CONSTANTES:
            self.pilha.empilhar(self.CONSTANTES[token])
        elif token == "dup":
            self._exigir(1, token)
            self.pilha.empilhar(self.pilha.topo())
        elif token == "troca":
            self._exigir(2, token)
            b = self.pilha.desempilhar()
            a = self.pilha.desempilhar()
            self.pilha.empilhar(b)
            self.pilha.empilhar(a)
        elif token == "pop":
            self._exigir(1, token)
            self.pilha.desempilhar()
        elif token == "limpar":
            self.pilha.limpar()
        else:
            self.pilha.empilhar(self._numero(token))

    def _exigir(self, quantidade, token):
        if len(self.pilha) < quantidade:
            raise ErroRPN(f"'{token}' precisa de {quantidade} valor(es) na pilha")

    def _calcular(self, funcao, *args):
        try:
            resultado = funcao(*args)
        except ZeroDivisionError:
            raise ErroRPN("divisão por zero") from None
        except ValueError:
            raise ErroRPN("operação inválida para esses valores") from None
        except OverflowError:
            raise ErroRPN("resultado grande demais") from None
        self.pilha.empilhar(resultado)

    @staticmethod
    def _numero(token):
        try:
            valor = float(token.replace(",", "."))
        except ValueError:
            raise ErroRPN(f"token desconhecido: '{token}'") from None
        if not math.isfinite(valor):
            raise ErroRPN(f"número inválido: '{token}'")
        return valor


AJUDA = """
Operadores : +  -  *  /  //  %  ^
Funções    : raiz  neg  abs  inv  ln  log  sen  cos  tan (radianos)
Constantes : pi  e
Pilha      : dup  troca  pop  limpar
Outros     : ajuda  sair

Exemplo: 3 4 + 5 *    ->  (3 + 4) * 5 = 35
"""


def main():
    calc = CalculadoraRPN()
    print("=== Calculadora RPN ===")
    print(AJUDA)

    while True:
        try:
            linha = input("rpn> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if linha.lower() == "sair":
            break
        if linha.lower() == "ajuda":
            print(AJUDA)
            continue

        try:
            calc.avaliar(linha)
        except ErroRPN as erro:
            print(f"Erro: {erro}")
        print(calc.pilha)


if __name__ == "__main__":
    main()
