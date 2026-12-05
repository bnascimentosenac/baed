Sistema de Gestão de Oficina Mecânica (BAED)
1. Problema

Gerenciar o fluxo operacional de uma oficina mecânica abrangendo quatro rotinas distintas: montagem dinâmica de orçamentos de peças/serviços, controle da ordem de chegada para entrada nos boxes de atendimento, manobra de veículos em corredor estreito (vaga de gaveta) e consulta rápida do histórico de revisões por placa.
2. Estruturas Utilizadas e Justificativa

    Lista Simplesmente Encadeada (lista_orcamento.py): Escolhida para o checklist de peças e serviços porque permite inserção e remoção dinâmica de itens aprovados ou rejeitados pelo cliente sem necessidade de realocação de memória contígua.
    Fila - FIFO (fila_box.py): Escolhida para a ordem de entrada no box/lava-jato para garantir justiça no atendimento, processando rigorosamente o primeiro veículo que chegou (First-In, First-Out).
    Pilha - LIFO (pilha_garagem.py): Escolhida para modelar uma vaga estreita (fila indiana), onde o último carro estacionado bloqueia os anteriores e precisa ser retirado primeiro (Last-In, First-Out) para liberar os veículos do fundo.
    Árvore Binária de Busca - BST (arvore_busca_de_placas.py): Escolhida para indexar o cadastro histórico de veículos pela placa em ordem alfabética, evitando buscas lineares lentas em grandes volumes de registros.

3. Implementação

Código-fonte modular desenvolvido em Python 3 utilizando classes e alocação dinâmica por referências (ponteiros), integrado via menu interativo no arquivo main.py.
4. Análise de Complexidade (Notação Big-O)
Estrutura 	Operação Principal 	Melhor Caso 	Caso Médio 	Pior Caso 	Justificativa Técnica
Lista Encadeada 	Inserção no final (adicionar_item) 	O ( 1 ) 	O ( n ) 	O ( n ) 	Percorre os n nós até encontrar proximo == None.
Lista Encadeada 	Remoção por código (remover_item) 	O ( 1 ) 	O ( n ) 	O ( n ) 	O ( 1 ) se estiver na cabeça; O ( n ) se estiver no final.
Fila (FIFO) 	Enfileirar (enfileirar) 	O ( 1 ) 	O ( 1 ) 	O ( 1 ) 	Uso de ponteiro direto para o fim da fila.
Fila (FIFO) 	Desenfileirar (chamar_proximo) 	O ( 1 ) 	O ( 1 ) 	O ( 1 ) 	Remoção direta pelo ponteiro inicio.
Pilha (LIFO) 	Empilhar (estacionar) 	O ( 1 ) 	O ( 1 ) 	O ( 1 ) 	Inserção direta no ponteiro topo.
Pilha (LIFO) 	Desempilhar (retirar_do_topo) 	O ( 1 ) 	O ( 1 ) 	O ( 1 ) 	Remoção direta do ponteiro topo ( O ( n ) apenas na manobra de busca até o fundo).
Árvore Binária (BST) 	Busca / Inserção por placa 	O ( 1 ) 	O ( log ⁡ n ) 	O ( n ) 	O ( log ⁡ n ) quando balanceada; degenera para O ( n ) se placas forem inseridas em ordem estritamente alfabética.
5. Testes Realizados

Os casos de teste automatizados estão disponíveis no arquivo testes.py, validando:

    Inserção, remoção no início/meio/fim e tentativa de remoção de código inexistente na Lista.
    Enfileiramento sequencial, chamada FIFO e comportamento com fila vazia na Fila.
    Empilhamento até o limite de capacidade (prevenção de Stack Overflow), retirada do topo e manobra de veículo bloqueado no fundo da Pilha.
    Inserção de placas fora de ordem, adição de múltiplas revisões na mesma placa, busca de placa existente/inexistente e listagem ordenada (In-Order) na Árvore.

6. Autores

    Rodrigo — Árvore
    Lucas — Fila
    Wendell — Pilha
    Rafael — Lista

7. Referências

    CORMEN, Thomas H. et al. Algoritmos: Teoria e Prática. 3. ed. Rio de Janeiro: Elsevier, 2012.
    ZIVIANI, Nivio. Projeto de Algoritmos com Implementações em Pascal e C. 3. ed. São Paulo: Cengage Learning, 2011.
    PYTHON SOFTWARE FOUNDATION. Python 3 Documentation. Disponível em: https://docs.python.org/3/.
