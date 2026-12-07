import sys


class Musica:
    """Dados de uma música."""

    def __init__(self, titulo, artista, duracao_seg):
        self.titulo = titulo
        self.artista = artista
        self.duracao_seg = duracao_seg

    def duracao_formatada(self):
        return f"{self.duracao_seg // 60}:{self.duracao_seg % 60:02d}"

    def __str__(self):
        return f"{self.titulo} - {self.artista} ({self.duracao_formatada()})"


class No:
    """Nó da lista dupla: guarda uma música e os ponteiros ant/prox."""

    def __init__(self, musica):
        self.musica = musica
        self.ant = None
        self.prox = None


class Playlist:
    """Lista duplamente encadeada circular de músicas."""

    def __init__(self, nome):
        self.nome = nome
        self.inicio = None   # primeira música da lista
        self.atual = None    # música que está tocando
        self.tamanho = 0

    # ---------- consultas ----------
    def vazia(self):
        return self.inicio is None

    def __len__(self):
        return self.tamanho

    # ---------- inserção ----------
    def adicionar_fim(self, musica):
        """Insere no fim da playlist. O(1) graças ao ponteiro circular."""
        novo = No(musica)
        if self.vazia():
            novo.prox = novo
            novo.ant = novo
            self.inicio = novo
            self.atual = novo
        else:
            ultimo = self.inicio.ant
            novo.prox = self.inicio
            novo.ant = ultimo
            ultimo.prox = novo
            self.inicio.ant = novo
        self.tamanho += 1

    def adicionar_inicio(self, musica):
        """Insere no início da playlist. O(1)."""
        self.adicionar_fim(musica)
        # o nó recém-criado é o último; basta girar o início para ele
        if self.tamanho > 1:
            self.inicio = self.inicio.ant

    def inserir_na_posicao(self, posicao, musica):
        """Insere na posição (começando em 1). Posição > tamanho vai para o fim."""
        if posicao < 1:
            raise ValueError("A posição deve ser maior ou igual a 1.")
        if posicao == 1:
            self.adicionar_inicio(musica)
            return
        if posicao > self.tamanho:
            self.adicionar_fim(musica)
            return
        ref = self.inicio
        for _ in range(posicao - 1):
            ref = ref.prox
        # 'ref' é quem vai ficar logo depois do novo nó
        novo = No(musica)
        novo.prox = ref
        novo.ant = ref.ant
        ref.ant.prox = novo
        ref.ant = novo
        self.tamanho += 1

    # ---------- remoção ----------
    def remover(self, titulo):
        """Remove a primeira música com o título informado. Retorna True/False."""
        no = self._buscar_no(titulo)
        if no is None:
            return False

        if self.tamanho == 1:
            self.inicio = None
            self.atual = None
        else:
            no.ant.prox = no.prox
            no.prox.ant = no.ant
            if no is self.inicio:
                self.inicio = no.prox
            if no is self.atual:
                self.atual = no.prox
        self.tamanho -= 1
        return True

    # ---------- busca ----------
    def _buscar_no(self, titulo):
        if self.vazia():
            return None
        no = self.inicio
        for _ in range(self.tamanho):
            if no.musica.titulo.lower() == titulo.lower():
                return no
            no = no.prox
        return None

    def buscar(self, titulo):
        no = self._buscar_no(titulo)
        return no.musica if no else None

    # ---------- reprodução ----------
    def tocar_atual(self):
        return self.atual.musica if self.atual else None

    def proxima(self):
        """Avança para a próxima música; depois da última volta à primeira."""
        if self.vazia():
            return None
        self.atual = self.atual.prox
        return self.atual.musica

    def anterior(self):
        """Volta uma música; antes da primeira vai para a última."""
        if self.vazia():
            return None
        self.atual = self.atual.ant
        return self.atual.musica

    def tocar_musica(self, titulo):
        """Move o ponteiro 'atual' para a música pedida."""
        no = self._buscar_no(titulo)
        if no is None:
            return None
        self.atual = no
        return no.musica

    # ---------- exibição ----------
    def duracao_total(self):
        total = 0
        if self.vazia():
            return total
        no = self.inicio
        for _ in range(self.tamanho):
            total += no.musica.duracao_seg
            no = no.prox
        return total

    def listar(self):
        print(f"\n=== Playlist: {self.nome} ({self.tamanho} músicas) ===")
        if self.vazia():
            print("  (vazia)")
            return
        no = self.inicio
        for i in range(1, self.tamanho + 1):
            marcador = "▶" if no is self.atual else " "
            print(f" {marcador} {i:>2}. {no.musica}")
            no = no.prox
        total = self.duracao_total()
        print(f"  Duração total: {total // 60}:{total % 60:02d}")


# ======================= interface =======================
def ler_inteiro(msg):
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("Digite um número inteiro.")


def ler_musica():
    titulo = input("Título: ").strip()
    artista = input("Artista: ").strip()
    duracao = ler_inteiro("Duração em segundos: ")
    return Musica(titulo, artista, duracao)


def menu():
    pl = Playlist("Minha Playlist")
    opcoes = """
--- PLAYLIST ---
1 - Adicionar música no fim
2 - Adicionar música no início
3 - Inserir música em uma posição
4 - Remover música
5 - Listar playlist
6 - Tocar música atual
7 - Próxima música
8 - Música anterior
9 - Tocar uma música específica
10 - Buscar música
0 - Sair"""
    while True:
        print(opcoes)
        op = input("Escolha: ").strip()
        if op == "1":
            pl.adicionar_fim(ler_musica())
        elif op == "2":
            pl.adicionar_inicio(ler_musica())
        elif op == "3":
            pos = ler_inteiro("Posição: ")
            try:
                pl.inserir_na_posicao(pos, ler_musica())
            except ValueError as e:
                print(e)
        elif op == "4":
            ok = pl.remover(input("Título a remover: ").strip())
            print("Removida." if ok else "Música não encontrada.")
        elif op == "5":
            pl.listar()
        elif op == "6":
            m = pl.tocar_atual()
            print(f"Tocando: {m}" if m else "Playlist vazia.")
        elif op == "7":
            m = pl.proxima()
            print(f"Tocando: {m}" if m else "Playlist vazia.")
        elif op == "8":
            m = pl.anterior()
            print(f"Tocando: {m}" if m else "Playlist vazia.")
        elif op == "9":
            m = pl.tocar_musica(input("Título: ").strip())
            print(f"Tocando: {m}" if m else "Música não encontrada.")
        elif op == "10":
            m = pl.buscar(input("Título: ").strip())
            print(f"Encontrada: {m}" if m else "Música não encontrada.")
        elif op == "0":
            print("Até logo!")
            break
        else:
            print("Opção inválida.")


def demo():
    pl = Playlist("Favoritas")
    pl.adicionar_fim(Musica("Garota de Ipanema", "Tom Jobim", 185))
    pl.adicionar_fim(Musica("Águas de Março", "Elis Regina", 215))
    pl.adicionar_fim(Musica("Aquarela do Brasil", "Ary Barroso", 170))
    pl.adicionar_inicio(Musica("Mas Que Nada", "Jorge Ben Jor", 160))
    pl.inserir_na_posicao(3, Musica("Chega de Saudade", "João Gilberto", 125))
    pl.listar()

    print("\n-- Avançando 6 vezes (mostra a volta circular) --")
    for _ in range(6):
        print("Próxima:", pl.proxima())

    print("\n-- Voltando 2 vezes --")
    for _ in range(2):
        print("Anterior:", pl.anterior())

    print("\n-- Removendo 'Águas de Março' --")
    print("Removida:", pl.remover("Águas de Março"))
    print("Removendo inexistente:", pl.remover("Não Existe"))
    pl.listar()

    print("\n-- Buscar 'chega de saudade' --")
    print(pl.buscar("chega de saudade"))


if __name__ == "__main__":
    if "--demo" in sys.argv:
        demo()
    else:
        menu()
