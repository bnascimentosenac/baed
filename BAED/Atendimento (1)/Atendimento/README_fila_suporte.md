# Atendimento em Suporte — Fila (FIFO)

Aplicação em Python que simula a fila de atendimento de um setor de suporte usando uma **fila implementada com lista encadeada**, desenvolvida para a disciplina de Estrutura de Dados.

Arquivo: `fila_suporte.py`

---

## Objetivo

Representar o funcionamento de uma fila real de atendimento: os clientes chegam, recebem uma senha e são atendidos na ordem de chegada.

## Por que essa estrutura?

A fila segue o princípio **FIFO** (*First In, First Out*): o primeiro a chegar é o primeiro a ser atendido. É exatamente a regra de um atendimento justo, em que ninguém "fura a fila".

- **Entrada:** sempre pelo **fim** da fila (`enfileirar`).
- **Saída:** sempre pelo **início** da fila (`desenfileirar`).

A fila foi implementada com nós encadeados e **dois ponteiros** (`inicio` e `fim`). Assim, tanto entrar quanto sair da fila custam O(1), sem precisar percorrer nada.


O código tem três classes:

- **`Chamado`**: representa o cliente na fila. Guarda senha, nome do cliente, assunto e o horário de chegada.
- **`No`**: nó da fila. Contém um `Chamado` e o ponteiro `prox`.
- **`FilaAtendimento`**: a fila em si, com `inicio`, `fim`, `tamanho`, o contador de senhas e o total de clientes já atendidos.

## Operações implementadas

| Operação | Método | Complexidade |
|---|---|---|
| Cliente entra na fila (gera senha) | `enfileirar` | O(1) |
| Chamar o próximo cliente | `desenfileirar` | O(1) |
| Ver o próximo sem retirar | `proximo` | O(1) |
| Consultar posição pela senha | `posicao_de` | O(n) |
| Cancelar (cliente desistiu) | `cancelar` | O(n) |
| Listar a fila | `listar` | O(n) |
| Verificar se está vazia | `vazia` | O(1) |

### Detalhes de funcionamento

- **Enfileirar:** cria o chamado com a próxima senha (001, 002, ...). Se a fila estava vazia, o novo nó é ao mesmo tempo `inicio` e `fim`; caso contrário, é ligado depois do antigo `fim`.
- **Desenfileirar:** retira o nó do `inicio`. Se a fila ficou vazia, o ponteiro `fim` também volta a `None`. Com a fila vazia, o método devolve `None` em vez de dar erro.
- **Cancelar:** percorre a fila procurando a senha e "religa" o nó anterior ao seguinte. Trata os três casos: remover o primeiro, o do meio e o último (ajustando o `fim`).
- **Senhas:** nunca se repetem. Uma senha cancelada ou já atendida não é reaproveitada.

## Como executar

Requisito: Python 3.

```bash
# Menu interativo
python fila_suporte.py

# Demonstração automática (sem digitar nada)
python fila_suporte.py --demo
```

### Menu interativo

```
1 - Novo cliente (entrar na fila)
2 - Chamar próximo cliente
3 - Ver próximo da fila
4 - Listar fila
5 - Consultar posição pela senha
6 - Cancelar atendimento (desistência)
7 - Estatísticas
0 - Sair
```

## Exemplo de saída (modo `--demo`)

```
-- Chegada dos clientes --
Ana recebeu a senha 001
Bruno recebeu a senha 002
Carla recebeu a senha 003
Diego recebeu a senha 004

=== Fila de atendimento (4 aguardando) ===
   1º  Senha 001 | Ana | Esqueci a senha
   2º  Senha 002 | Bruno | Internet lenta
   3º  Senha 003 | Carla | Erro no pagamento
   4º  Senha 004 | Diego | Trocar plano

-- Atendimento --
Atendendo: Senha 001 | Ana | Esqueci a senha
Atendendo: Senha 002 | Bruno | Internet lenta

-- Carla desistiu (senha 003) --
Cancelado: Senha 003 | Carla | Erro no pagamento
```

A demonstração cobre a chegada de clientes, consulta do próximo e da posição, atendimento, cancelamento no meio da fila, nova chegada depois de cancelamentos e o esvaziamento completo da fila (incluindo a tentativa de atender com a fila vazia).
