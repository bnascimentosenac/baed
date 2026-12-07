# Banco de Aplicações de Estruturas de Dados (BAED) — Pilha (Stack)

## Problema
Implementar um mecanismo de histórico de **"Desfazer" (Undo)** para um editor de texto simples, permitindo registrar cada linha escrita pelo usuário e reverter, a qualquer momento, a última ação realizada.

## Estrutura utilizada
**Pilha (Stack — LIFO: *Last In, First Out*)**.

## Justificativa
Na funcionalidade de "Desfazer", a última operação executada pelo usuário deve ser sempre a primeira a ser revertida. A Pilha atende exatamente a essa regra de negócio por meio das operações de empilhar (`push`) no topo a cada nova ação e desempilhar (`pop`) do topo quando o usuário solicita o cancelamento da última alteração, mantendo a ordem cronológica inversa de forma natural e eficiente.

## Implementação
Código-fonte desenvolvido em **Python 3** (arquivo `pilha_undo.py`), contendo:
- Classe `Pilha` com os métodos `push`, `pop`, `top`, `esta_vazia`, `tamanho` e `exibir`.
- Classe `EditorTextoComUndo` aplicando a pilha para controlar as alterações de um documento.
- Função `executar_testes()` com asserções (`assert`) e `menu_interativo()` para demonstração no terminal.

## Complexidade (Notação Big-O)
- **Push (inserção no topo):** $O(1)$
- **Pop (remoção do topo):** $O(1)$
- **Top / Peek (consulta ao topo):** $O(1)$
- **Acesso / Busca por elemento específico:** $O(n)$

## Testes
Cenários validados na função `executar_testes()`:
1. Tentativa de desfazer (`pop`) com a pilha inicialmente vazia (tratamento seguro sem quebra).
2. Inserção sequencial de 3 linhas no editor (`push`) e verificação do elemento no topo (`top`).
3. Execução de 2 operações consecutivas de "Desfazer" (`pop`), confirmando o comportamento LIFO.
4. Esvaziamento completo da pilha e validação do estado final do documento.

## Autores
- [Nome do Integrante 1]
- [Nome do Integrante 2]

## Referências
- CORMEN, Thomas H. et al. *Algoritmos: Teoria e Prática*. 3. ed. Rio de Janeiro: Elsevier, 2012.
- GOODRICH, Michael T.; TAMASSIA, Roberto; GOLDWASSER, Michael H. *Estruturas de Dados e Algoritmos em Python*. Porto Alegre: Bookman, 2013.
- Documentação Oficial do Python (`docs.python.org/3/`).
