# BAED-003 — Pilha (Stack) — Histórico de Navegação

* **Problema:** Simular o botão "Voltar" de um navegador web retornando sempre à última página acessada.
* **Estrutura utilizada:** Pilha (*Stack* - LIFO).
* **Justificativa:** O princípio LIFO (*Last In, First Out*) faz com que a última página aberta no topo seja a primeira a sair ao voltar.
* **Implementação:** `src/main.py` e testes em `test/test.py` (Python 3).
* **Complexidade (Big-O):** `push`, `pop` e `top` em $O(1)$.
* **Testes:** Acesso a 3 URLs (`push`), consulta ao topo (`top`), retorno (`pop`) e esvaziamento completo do histórico.
* **Autor:** Nicolas Vidinha
* **Referências:** CORMEN, T. H. et al. *Algoritmos: Teoria e Prática*; Documentação Python 3.
