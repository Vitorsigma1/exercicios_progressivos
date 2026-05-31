# 01. Gorjeta por Avaliação - Leia o valor da conta e a nota de satisfação
# de 1 à 5. Calcule e exiba a gorjeta sugerida: 5% para a notas menores ou
# iguais a 2, 10% para notas iguais a 3, 15% para notas maiores ou iguais a 4.

# Variáveis de Entrada - Aparecem no texto.
valor_da_conta = float(input("Digite o valor da conta: R$ ")) # A variável
# valor_da_conta recebe um número decimal digitado pelo usuário.
nota_de_satisfacao = float(input("Digite a nota de satisfação de 1 à 5: ")) # A
# variável nota_de_satisfacao recebe um número decimal digitado pelo usuário.

# Processamento.
if nota_de_satisfacao <= 2: # Se a vatiável nota_de_satisfacao for menor ou
    # igual a 2.
    valor_da_conta = valor_da_conta * (5 / 100) # A variável valor_da_conta
    # recebe ela mesma vezes 5 dividido por 100 que indica porcentagem de 5%.

if nota_de_satisfacao == 3: # Se a variável nota_de_satisfacao for igual a 3.
    valor_da_conta = valor_da_conta * (10 / 100) # A variável valor_da_conta
    # recebe ela mesma vezes 10 dividido por 100 que indica porcentagem de 10%. 

if nota_de_satisfacao >= 4: # Se a variável nota_de_satisfacao for maior ou
    # igual a 4.
    valor_da_conta = valor_da_conta * (15 / 100) # A variável valor_da_conta
    # recebe ela mesma vezes 15 dividido por 100 que indica porcentagem de 15%.

gorjeta = valor_da_conta # A variável gorjeta recebe a variável valor_da_conta.

print(f"O valor da gorjeta é: R${gorjeta:.2f}") # Imprime na tela o valor da
# gorjeta com duas casa decimais após a vírgula.

        
