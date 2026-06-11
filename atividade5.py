vendedores = int(input("Digite o numero de vendedores: "))
dias = int(input("Digite o numero de dias analisados: "))

for v in range(vendedores):
    nome = input(f"Digite o nome do vendedor: ")
    total_vendas = 0

    for dia in range(dias):
        vendas = input("Quanto você vendeu no dia" + str(dia + 1)+ ":")

        total_vendas += float(vendas)
    print(total_vendas) 

for r in range(vendedores):
    print("\n Relatorio de vendas:")
    print(f"Total de vendas de todos os vendedores: {total_vendas:.2f}")
    print(f"O vendedor com o maior numero de vendas foi: {nome}.")
    print(f"O dia com maior numero de vendas foi: {dia + 1}.")
    
    

