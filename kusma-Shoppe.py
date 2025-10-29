

print("Bem-vindo ao Kusma-Shoppe")


nome = input("Digite seu nome para se cadastrar: ")
email = input("Digite seu e-mail: ")


print()
print("Cadastro concluído! Bem-vindo(a),", nome, "!")
print()


print("Temos os seguintes produtos disponíveis:")
print("1 - Camisa (R$50,00)")
print("2 - Calça  (R$100,00)")
print("3 - Tênis  (R$200,00)")


escolha = input("\nDigite o número do produto que deseja comprar: ")


produto = ""
preco = 0.0
produto_valido = True


if escolha == "1":
    produto = "Camisa"
    preco = 50.0
elif escolha == "2":
    produto = "Calça"
    preco = 100.0
elif escolha == "3":
    produto = "Tênis"
    preco = 200.0
else:
    produto_valido = False
    print("\nOpção inválida!")


if produto_valido == True:
    print("\nVocê escolheu:", produto)
    quantidade = int(input("Digite a quantidade desejada: "))
    total = preco * quantidade

    print("Valor total da compra: R$", total)

    pagar = input("Deseja pagar agora? (s/n): ")

    if pagar == "s" or pagar == "S":
        print("\nPagamento realizado com sucesso!")
        print("Obrigado por comprar conosco,", nome, "!")
    elif pagar == "n" or pagar == "N":
        print("\nCompra não finalizada. Você pode voltar quando quiser.")
    else:
        print("\nOpção inválida de pagamento.")
