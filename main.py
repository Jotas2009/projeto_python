from funcoes import Passageiro, Voo

meu_voo = Voo("5678", "Rio de Janeiro", "Belo Horizonte", [], 5)
passageiro1 = Passageiro("Lucas", "111.222.333-44", True)

if meu_voo.adicionar_passageiro(passageiro1):
    print(f"Passageiro {passageiro1.nome} adicionado com sucesso ao voo {meu_voo.numero_voo}.")

while True:
    print("\nMenu:")
    print("1. Adicionar Passageiro")
    print("2. Exibir Passageiros")
    print("3. Exibir Assentos Disponíveis")
    print("4. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite o nome do passageiro: ")
        cpf = input("Digite o CPF do passageiro: ")
        bagagem_despachada = input("Bagagem despachada? (Sim/Não): ").strip().lower() == "sim"
        novo_passageiro = Passageiro(nome, cpf, bagagem_despachada)
        try:
            if meu_voo.adicionar_passageiro(novo_passageiro):
                print(f"Passageiro {novo_passageiro.nome} adicionado com sucesso ao voo {meu_voo.numero_voo}.")
        except ValueError as e:
            print(e)

    elif opcao == "2":
        print(f"Passageiros no voo {meu_voo.numero_voo}:")
        for passageiro in meu_voo.passageiros:
            print(passageiro)

    elif opcao == "3":
        print(f"Assentos disponíveis: {meu_voo.assentos_disponiveis()}")

    elif opcao == "4":
        print("Saindo do programa.")
        break

    else:
        print("Opção inválida. Tente novamente.")
