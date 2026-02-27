def alo():
    print("-----SIMULADOR DE SAQUE BANCÁRIO-----")
    print("-----LEMBRANDO QUE O LIMITE DE SAQUE É DE R$ 1000,00-----")
    val=int(input("Digite o valor do saque: "))
    cont_esp=str(input("É um client especial? (S/N): ")).upper()
    limite = 1000

    if cont_esp != "S" and cont_esp != "N":
        print("Opção inválida. Por favor, responda com 'S' para sim ou 'N' para não.")
        return alo()
    
    if cont_esp == "N": #limite para clientes comuns
        if val < limite:
            print("Saque autorizado.")
        else:
            print("Saque negado.")
        
        return alo()
    elif cont_esp == "S": #sem limite para clientes especiais
        print("Saque autorizado.")

alo() #chama def