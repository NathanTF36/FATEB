titular = input("Informe o nome do correntista: ")
saldo_conta = 0
cheque_especial = 100


while True:
    print("\n1 - Fazer depósito")
    print("2 - Realizar saque")
    print("3 - Consultar saldo")
    print("4 - Encerrar atendimento")


    escolha = int(input("Digite a opção desejada: "))


    if escolha == 1:
        valor_operacao = float(input("Digite o valor para depósito: "))
        saldo_conta += valor_operacao


    elif escolha == 2:
        valor_operacao = float(input("Digite o valor para saque: "))


        if saldo_conta + cheque_especial >= valor_operacao:
            saldo_conta -= valor_operacao
        else:
            print("Saldo insuficiente para realizar o saque.")


    elif escolha == 3:
        print("Saldo disponível:", saldo_conta)
        print("Limite do cheque especial:", cheque_especial)


    elif escolha == 4:
        print("Atendimento finalizado.")
        break


    else:
        print("Opção inválida. Tente novamente.")
