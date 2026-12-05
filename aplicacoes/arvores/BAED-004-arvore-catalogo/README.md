# BAED-004 — Árvore Binária de Busca (BST) — Catálogo de Produtos

* **Problema:** Cadastrar produtos por código numérico único, buscar códigos rapidamente e listá-los em ordem.
* **Estrutura utilizada:** Árvore Binária de Busca (*Binary Search Tree* - BST).
* **Justificativa:** Organiza códigos menores à esquerda e maiores à direita, acelerando a busca e permitindo listagem ordenada (*in-order*).
* **Implementação:** `src/main.py` e testes em `test/test.py` (Python 3).
* **Complexidade (Big-O):** Busca, inserção e remoção em $O(\log n)$ (médio) ou $O(n)$ (pior caso).
* **Testes:** Inserção de 5 códigos fora de ordem (`50, 30, 70, 20, 40`), listagem ordenada e busca por código existente (`40`) e inexistente (`99`).
* **Autor:** Caio Nogueira
* **Referências:** CORMEN, T. H. et al. *Algoritmos: Teoria e Prática*; Documentação Python 3.
