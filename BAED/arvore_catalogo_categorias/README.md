# Banco de Aplicações de Estruturas de Dados (BAED) — Árvore

## Problema
Organizar as categorias e subcategorias de produtos de uma loja (por exemplo: *Loja -> Eletrônicos -> Celulares -> Acessórios*), permitindo cadastrar novos ramos, buscar categorias específicas, remover seções e visualizar toda a hierarquia de forma clara.

## Estrutura utilizada
**Árvore (Estrutura Hierárquica / Árvore N-ária)**.

## Justificativa
Categorias e subcategorias possuem uma relação natural de "pai e filho", em que cada nó pode conter zero ou mais filhos. Diferente de estruturas lineares (como listas, filas ou pilhas), a Árvore representa essa hierarquia diretamente, facilitando a organização dos dados, a navegação por níveis e a manutenção de subgrupos de produtos.

## Implementação
Código-fonte desenvolvido em **Python 3** (arquivo `arvore_categorias.py`), contendo:
- Classe `NoCategoria`, representando cada nó da árvore com seu nome e lista de nós filhos.
- Classe `ArvoreCategorias`, com os métodos `esta_vazia`, `buscar`, `inserir`, `remover`, `contar_categorias` e `exibir`.
- Função `executar_testes()` com asserções (`assert`) e `menu_interativo()` para demonstração no terminal.

## Complexidade (Notação Big-O)
Na implementação de árvore geral (não ordenada), percorrer os nós para localizar um item pode exigir visitar toda a estrutura no pior caso:
- **Busca:** $O(n)$ na árvore geral (ou $O(\log n)$ em uma Árvore Binária de Busca balanceada).
- **Inserção:** $O(n)$ para localizar o nó pai na árvore geral — $O(1)$ após localizar o pai (ou $O(\log n)$ em árvore balanceada).
- **Remoção:** $O(n)$ na árvore geral (ou $O(\log n)$ em árvore balanceada).
- **Exibição / Contagem completa:** $O(n)$.

## Testes
Cenários validados na função `executar_testes()`:
1. Operações em árvore vazia (verificação, busca e remoção segura sem erro).
2. Criação da raiz (`Loja`) e inserção de múltiplos níveis de categorias e subcategorias.
3. Busca por categoria existente (`Acessórios`) e inexistente (`Móveis`).
4. Tentativa de inserção em categoria pai inexistente.
5. Remoção de um ramo intermediário (`Celulares`) e validação de que o nó e seus filhos foram removidos corretamente.

## Autores
- [Nome do Integrante 1]
- [Nome do Integrante 2]

## Referências
- CORMEN, Thomas H. et al. *Algoritmos: Teoria e Prática*. 3. ed. Rio de Janeiro: Elsevier, 2012.
- GOODRICH, Michael T.; TAMASSIA, Roberto; GOLDWASSER, Michael H. *Estruturas de Dados e Algoritmos em Python*. Porto Alegre: Bookman, 2013.
- Documentação Oficial do Python (`docs.python.org/3/`).
