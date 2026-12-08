Estruturas de Dados em Python

Coleção de pequenos projetos em Python que aplicam estruturas de dados clássicas (árvore binária de busca, pilha, lista e fila) a problemas do dia a dia. Todos rodam no terminal, sem dependências externas, e um deles tem interface gráfica em Tkinter.

Projetos
Arquivo	Estrutura de dados	O que faz
arvore_validade.py	Árvore binária de busca	Controle de produtos por data de validade
calculadora_rpn.py	Pilha	Calculadora em Notação Polonesa Reversa
gerenciadorTarefas.py	Lista	Gerenciador de tarefas com prioridades
Roteadores.py	Fila (FIFO)	Simulação de buffers de saída de roteadores
main.py	Fila (FIFO)	Interface gráfica (Tkinter) para Roteadores.py
Requisitos
Python 3.8 ou superior
Nenhuma biblioteca externa
Para o main.py: Tkinter (já vem com o Python no Windows e no macOS; no Linux pode ser preciso instalar, por exemplo sudo apt install python3-tk)
Como executar
bash
python arvore_validade.py
python calculadora_rpn.py
python gerenciadorTarefas.py
python Roteadores.py
python main.py

main.py importa Roteadores.py, então os dois arquivos precisam estar na mesma pasta.

1. Árvore de validade (arvore_validade.py)

Árvore binária de busca de produtos, ordenada pela data de vencimento. Produtos com a mesma data ficam agrupados no mesmo nó.

Funcionalidades

Cadastro de produtos com nome e data de vencimento (dd/mm/aaaa)
Busca por intervalo de datas, percorrendo apenas os ramos que podem conter resultados
Classificação automática em três grupos:
Vencidos: data anterior a hoje
Próximos do vencimento: vencem de hoje até o fim do mês atual
Dentro da validade: vencem a partir do próximo mês

O programa já inicia com cinco produtos de exemplo (Leite, Iogurte, Arroz, Queijo e Feijão), com datas calculadas a partir do dia em que você executa.

Menu

1 - Cadastrar produto
2 - Listar produtos por validade
0 - Sair
2. Calculadora RPN (calculadora_rpn.py)

Calculadora em Notação Polonesa Reversa, em que os operandos vêm antes do operador. Usa uma pilha (LIFO) para guardar os valores.

Exemplo

rpn> 3 4 + 5 *
[ 35 ]

Isso equivale a (3 + 4) * 5.

Recursos

Categoria	Tokens
Operadores	+ - * / // % ^
Funções	raiz neg abs inv ln log sen cos tan (ângulos em radianos)
Constantes	pi e
Pilha	dup troca pop limpar
Comandos	ajuda sair

Detalhes

Aceita vírgula ou ponto como separador decimal (2,5 e 2.5).
Se algum token da linha falhar (pilha insuficiente, divisão por zero, token desconhecido), a pilha volta ao estado anterior à linha.
Os erros são tratados com mensagens claras, sem derrubar o programa.
3. Gerenciador de tarefas (gerenciadorTarefas.py)

Gerenciador de tarefas no terminal, com prioridade (baixa, media ou alta) e marcação de conclusão.

Funcionalidades

Adicionar tarefa
Listar tarefas
Buscar tarefas por texto (sem diferenciar maiúsculas e minúsculas)
Concluir tarefa
Remover tarefa
Limpar tarefas concluídas
Sair

As tarefas ficam apenas em memória e são perdidas ao fechar o programa.

Exemplo de listagem

1. [x] Estudar árvores (prioridade: alta)
2. [ ] Lavar o carro (prioridade: baixa)
4. Fila de roteadores (Roteadores.py)

Aplicação de fila (FIFO) aos buffers de saída de roteadores e switches.

O problema: cada porta de saída tem um buffer onde os pacotes esperam para ser transmitidos. Eles precisam sair na mesma ordem em que chegaram, para não haver reordenamento na rede. Como o buffer tem capacidade limitada, quando está cheio os novos pacotes são descartados (política tail drop).

Classes

Pacote: id, origem, destino e tamanho em bytes
FilaDePorta: fila FIFO com capacidade máxima e contadores de pacotes transmitidos e descartados. Permite também descartar um pacote específico, em qualquer posição da fila (custo O(n))
Roteador: um conjunto de portas, cada uma com sua FilaDePorta

Transmissão: a cada ciclo, cada porta que tiver pacote transmite um (round-robin entre as portas), para que nenhuma monopolize o enlace.

Modo interativo (executando o arquivo)

1. Enviar pacote
2. Transmitir um ciclo (round-robin)
3. Ver relatório
4. Descartar um pacote já enviado (cancelar)
5. Sair

O arquivo também traz a função simulacao(), uma demonstração pronta com sete pacotes em que o buffer da eth0 enche e um pacote é descartado. Para vê-la, chame simulacao() no lugar de simulacao_interativa() no final do arquivo.

5. Interface gráfica (main.py)

Janela Tkinter que reaproveita as classes de Roteadores.py sem alterá-las. As mensagens que elas imprimem no console são capturadas e exibidas na área de log.

Recursos

Escolha da capacidade do buffer e criação/reinício do roteador
Envio de pacotes (origem, destino, tamanho e porta de saída), com ID gerado automaticamente
Botão para transmitir um ciclo (round-robin)
Descarte manual de um pacote que ainda esteja na fila, informando ID e porta
Tabela de status das portas: na fila, transmitidos e descartados
Relatório e log de eventos
Estrutura do repositório
.
├── arvore_validade.py
├── calculadora_rpn.py
├── gerenciadorTarefas.py
├── Roteadores.py
├── main.py
└── README.md