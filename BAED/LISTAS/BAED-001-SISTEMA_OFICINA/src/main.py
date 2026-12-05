# Importa as 4 estruturas criadas pelos integrantes na pasta 'structures'
from lista_orcamento import ListaOrcamento
from fila_box import FilaBox
from pilha_garagem import PilhaGaragem
from arvore_busca_de_placas import ArvoreVeiculos


def menu():
    # Instancia cada uma das estruturas de dados em memória
    orcamento = ListaOrcamento()
    fila = FilaBox()
    garagem = PilhaGaragem(capacidade=5)
    arvore = ArvoreVeiculos()

    # Pré-carrega alguns registros para facilitar a demonstração na apresentação
    fila.enfileirar("ABC1D23", "Honda Civic", "Troca de óleo e filtros")
    fila.enfileirar("XYZ9K88", "VW Gol", "Revisão de freios")
    garagem.estacionar("ABC1D23", "Honda Civic")
    garagem.estacionar("XYZ9K88", "VW Gol")
    arvore.registrar_revisao("ABC1D23", "Honda Civic", "2025-10: Alinhamento")

    # Loop principal do menu interativo no terminal
    while True:
        print("\n=== SISTEMA OFICINA MECÂNICA (BAED) ===")
        print("1. [Lista]  Gerenciar Orçamento de Peças/Serviços")
        print("2. [Fila]   Gerenciar Fila do Box de Atendimento")
        print("3. [Pilha]  Gerenciar Estacionamento de Gaveta")
        print("4. [Árvore] Consultar/Registrar Histórico por Placa")
        print("0. Sair")
        opcao = input("Escolha uma opção: ")

        # --- MÓDULO 1: LISTA ENCADEADA ---
        if opcao == "1":
            print("\n1-Adicionar Item | 2-Remover Item | 3-Ver Orçamento")
            sub = input("Opção: ")
            if sub == "1":
                cod = int(input("Código do item: "))
                desc = input("Descrição: ")
                val = float(input("Valor (R$): "))
                orcamento.adicionar_item(cod, desc, val)
            elif sub == "2":
                cod = int(input("Código para remover: "))
                print("Removido!" if orcamento.remover_item(cod) else "Código não encontrado.")
            elif sub == "3":
                orcamento.exibir_orcamento()

        # --- MÓDULO 2: FILA (FIFO) ---
        elif opcao == "2":
            print("\n1-Chegada de Carro | 2-Chamar Próximo para o Box | 3-Ver Fila")
            sub = input("Opção: ")
            if sub == "1":
                placa = input("Placa: ").upper()
                modelo = input("Modelo: ")
                serv = input("Serviço: ")
                fila.enfileirar(placa, modelo, serv)
            elif sub == "2":
                carro = fila.chamar_proximo()
                if carro:
                    print(f"Chamando para o box: {carro.placa} ({carro.modelo})")
                else:
                    print("Fila vazia!")
            elif sub == "3":
                fila.listar_fila()

        # --- MÓDULO 3: PILHA (LIFO) ---
        elif opcao == "3":
            print("\n1-Estacionar Carro | 2-Manobrar para Retirar Placa | 3-Ver Vaga")
            sub = input("Opção: ")
            if sub == "1":
                placa = input("Placa: ").upper()
                modelo = input("Modelo: ")
                print("Estacionado!" if garagem.estacionar(placa, modelo) else "Corredor lotado!")
            elif sub == "2":
                placa = input("Placa que precisa sair: ").upper()
                liberado, manobrados = garagem.manobrar_ate_placa(placa)
                if liberado:
                    print(f"Veículo {liberado.placa} liberado!")
                    if manobrados:
                        nomes = ", ".join(c.placa for c in manobrados)
                        print(f"Carros manobrados temporariamente (topo -> fundo): {nomes}")
                else:
                    print("Veículo não encontrado no corredor.")
            elif sub == "3":
                garagem.exibir_vaga()

        # --- MÓDULO 4: ÁRVORE BINÁRIA DE BUSCA ---
        elif opcao == "4":
            print("\n1-Registrar Revisão | 2-Buscar Placa | 3-Listar Todos (A-Z)")
            sub = input("Opção: ")
            if sub == "1":
                placa = input("Placa: ").upper()
                modelo = input("Modelo: ")
                rev = input("Descrição da revisão: ")
                arvore.registrar_revisao(placa, modelo, rev)
            elif sub == "2":
                placa = input("Placa para busca: ").upper()
                veiculo = arvore.buscar_por_placa(placa)
                if veiculo:
                    print(f"{veiculo.placa} ({veiculo.modelo}) -> Histórico: {veiculo.revisoes}")
                else:
                    print("Placa não encontrada na árvore.")
            elif sub == "3":
                arvore.listar_em_ordem()

        # --- ENCERRAR PROGRAMA ---
        elif opcao == "0":
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida. Tente novamente.")


# Ponto de entrada padrão do Python
if __name__ == "__main__":
    menu()