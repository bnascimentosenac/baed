
class Tarefa:
    def __init__(self, descricao, prioridade="media"):
        self.descricao = descricao
        self.prioridade = prioridade
        self.concluida = False

    def __str__(self):
        marca = "[x]" if self.concluida else "[ ]"
        return f"{marca} {self.descricao} (prioridade: {self.prioridade})"


class GerenciadorDeTarefas:
    PRIORIDADES = ("baixa", "media", "alta")

    def __init__(self):
        self.tarefas = []  

    def _validar_posicao(self, posicao):
        if not isinstance(posicao, int) or not 0 <= posicao < len(self.tarefas):
            raise IndexError("Posição inválida.")

    def adicionar(self, descricao, prioridade="media"):
        descricao = descricao.strip()
        if not descricao:
            raise ValueError("A descrição não pode ser vazia.")
        if prioridade not in self.PRIORIDADES:
            raise ValueError(f"Prioridade deve ser uma de {self.PRIORIDADES}.")
        tarefa = Tarefa(descricao, prioridade)
        self.tarefas.append(tarefa)
        return tarefa

    def listar(self):
        return list(self.tarefas)

    def buscar(self, texto):
        texto = texto.lower()
        return [t for t in self.tarefas if texto in t.descricao.lower()]

    def concluir(self, posicao):
        self._validar_posicao(posicao)
        self.tarefas[posicao].concluida = True

    def remover(self, posicao):
        self._validar_posicao(posicao)
        return self.tarefas.pop(posicao)

    def remover_concluidas(self):
        antes = len(self.tarefas)
        self.tarefas = [t for t in self.tarefas if not t.concluida]
        return antes - len(self.tarefas)

    def pendentes(self):
        return [t for t in self.tarefas if not t.concluida]

    def __len__(self):
        return len(self.tarefas)


def menu():
    g = GerenciadorDeTarefas()
    while True:
        print("\n=== GERENCIADOR DE TAREFAS ===")
        print("1 - Adicionar  2 - Listar  3 - Buscar")
        print("4 - Concluir   5 - Remover 6 - Limpar concluídas  0 - Sair")
        op = input("Escolha: ").strip()
        try:
            if op == "1":
                d = input("Descrição: ")
                p = input("Prioridade (baixa/media/alta) [media]: ").strip() or "media"
                g.adicionar(d, p)
                print("Tarefa adicionada!")
            elif op == "2":
                if not g:
                    print("Nenhuma tarefa.")
                for i, t in enumerate(g.listar(), 1):
                    print(f"{i}. {t}")
            elif op == "3":
                for t in g.buscar(input("Buscar: ")) or ["Nada encontrado."]:
                    print(t)
            elif op == "4":
                g.concluir(int(input("Número da tarefa: ")) - 1)
                print("Tarefa concluída!")
            elif op == "5":
                t = g.remover(int(input("Número da tarefa: ")) - 1)
                print(f"Removida: {t.descricao}")
            elif op == "6":
                print(f"{g.remover_concluidas()} tarefa(s) removida(s).")
            elif op == "0":
                print("Até mais!")
                break
            else:
                print("Opção inválida.")
        except (ValueError, IndexError) as e:
            print(f"Erro: {e}")


if __name__ == "__main__":
    menu()