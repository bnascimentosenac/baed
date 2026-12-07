# Playlist de Música — Lista Duplamente Encadeada Circular

Aplicação em Python que simula uma playlist de músicas usando uma **lista duplamente encadeada circular**, desenvolvida para a disciplina de Estrutura de Dados.

Arquivo: `playlist.py`

---

## Objetivo

Mostrar, em um problema do dia a dia, como uma lista encadeada resolve bem a navegação entre elementos: ao ouvir música, o usuário avança, volta e, ao chegar ao fim, a playlist recomeça sozinha.

## Por que essa estrutura?

| Característica | Como ajuda na playlist |
|---|---|
| **Encadeada** | Inserir e remover músicas não exige deslocar os demais elementos, como aconteceria em um vetor. |
| **Dupla** (ponteiros `ant` e `prox`) | Permite o botão "música anterior", além do "próxima". |
| **Circular** | O último nó aponta para o primeiro e o primeiro para o último, então a playlist nunca "acaba": depois da última música vem a primeira, e antes da primeira vem a última. |

## Como a estrutura foi montada

```
        ┌──────────────────────────────────────────┐
        ▼                                          │
   ┌─────────┐ ◄──► ┌─────────┐ ◄──► ┌─────────┐ ◄─┘
   │ Música 1│      │ Música 2│      │ Música 3│
   └─────────┘      └─────────┘      └─────────┘
     (início)                          (último)
        │                                  ▲
        └──────────────────────────────────┘
```

O código tem três classes:

- **`Musica`**: guarda título, artista e duração (em segundos) e formata a duração como `m:ss`.
- **`No`**: nó da lista. Contém uma `Musica` e os ponteiros `ant` (anterior) e `prox` (próximo).
- **`Playlist`**: a lista em si. Guarda três informações:
  - `inicio`: primeiro nó da lista;
  - `atual`: nó da música que está tocando;
  - `tamanho`: quantidade de músicas.

Como a lista é circular, o último nó é sempre `inicio.ant`. Isso permite inserir no fim sem percorrer a lista.

## Operações implementadas

| Operação | Método | Complexidade |
|---|---|---|
| Adicionar no fim | `adicionar_fim` | O(1) |
| Adicionar no início | `adicionar_inicio` | O(1) |
| Inserir em uma posição | `inserir_na_posicao` | O(n) |
| Remover pelo título | `remover` | O(n) |
| Buscar pelo título | `buscar` | O(n) |
| Tocar música atual | `tocar_atual` | O(1) |
| Próxima música | `proxima` | O(1) |
| Música anterior | `anterior` | O(1) |
| Tocar uma música específica | `tocar_musica` | O(n) |
| Listar playlist | `listar` | O(n) |
| Duração total | `duracao_total` | O(n) |

### Detalhes de funcionamento

- **Primeira inserção:** o nó aponta para si mesmo (`prox` e `ant`), formando uma lista circular de um elemento. Esse nó vira o `inicio` e o `atual`.
- **Inserção no fim:** o novo nó é colocado entre o último nó e o `inicio`, ajustando quatro ponteiros.
- **Inserção no início:** insere no fim e depois move o `inicio` para esse novo nó.
- **Remoção:** os vizinhos do nó removido passam a apontar um para o outro. Se o nó removido era o `inicio` ou o `atual`, esses ponteiros avançam para o próximo nó. Se era o único nó, a playlist fica vazia.
- **Busca:** percorre no máximo `tamanho` nós, sem diferenciar maiúsculas de minúsculas. É esse limite que impede um loop infinito em uma lista circular.

## Como executar

Requisito: Python 3.

```bash
# Menu interativo
python playlist.py

# Demonstração automática (sem digitar nada)
python playlist.py --demo
```

### Menu interativo

```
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
0 - Sair
```

Na listagem, o símbolo `▶` marca a música que está tocando.

## Exemplo de saída (modo `--demo`)

```
=== Playlist: Favoritas (5 músicas) ===
    1. Mas Que Nada - Jorge Ben Jor (2:40)
 ▶  2. Garota de Ipanema - Tom Jobim (3:05)
    3. Chega de Saudade - João Gilberto (2:05)
    4. Águas de Março - Elis Regina (3:35)
    5. Aquarela do Brasil - Ary Barroso (2:50)
  Duração total: 14:15

-- Avançando 6 vezes (mostra a volta circular) --
Próxima: Chega de Saudade - João Gilberto (2:05)
Próxima: Águas de Março - Elis Regina (3:35)
Próxima: Aquarela do Brasil - Ary Barroso (2:50)
Próxima: Mas Que Nada - Jorge Ben Jor (2:40)    <- voltou ao início
...
```

A demonstração cobre inserção no início, no fim e no meio, navegação circular nos dois sentidos, remoção (de uma música existente e de uma inexistente) e busca.
