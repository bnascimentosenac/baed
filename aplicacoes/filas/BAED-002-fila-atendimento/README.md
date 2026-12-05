# BAED-002 — Fila (Queue) — Senha de Atendimento

* **Problema:** Controlar a chamada de pacientes/clientes respeitando rigorosamente a ordem de chegada.
* **Estrutura utilizada:** Fila (*Queue* - FIFO).
* **Justificativa:** O princípio FIFO (*First In, First Out*) garante que a primeira senha gerada seja sempre a primeira atendida.
* **Implementação:** `src/main.py` e testes em `test/test.py` (Python 3).
* **Complexidade (Big-O):** `enqueue` e `dequeue` em $O(1)$; exibição em $O(n)$.
* **Testes:** Entrada de 3 senhas (`S01`, `S02`, `S03`), chamada de 2 atendimentos (`dequeue`), listagem restante e teste com fila vazia.
* **Autor:** Reinaldo José
* **Referências:** CORMEN, T. H. et al. *Algoritmos: Teoria e Prática*; Documentação Python 3.
