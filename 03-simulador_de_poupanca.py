# 03. Simulador de Poupança - Informe um valor inicial, um depósito mensal e a
# taxa de rendimento. Calcule mês a mês até atingir uma meta. Exiba o total de
# meses e o total depositado.

# Variáveis de Entrada (Explícitas) - Aparecem no Texto.
valor_inicial = float(input("Digite o valor inicial à depositar na conta: R$ "))
# A variável 'valor_inicial' recebe um número decimal em Reais digitado pelo
# usuário.
deposito_mensal = float(input("Digite o valor à depositar mensalmente: R$ "))
# A variável 'deposito_mensal' recebe um número decimal em Reais digitado pelo
# usuário.
taxa_de_rendimento = float(input("Digite a taxa de juros (ex: 0,5% = 0.5): "))
# A variável 'taxa_de_rendimeto' recebe um número decimal em porcentagem
# digitado pelo usuário.
meta = float(input("Digite o valor da sua meta desejada: R$ "))
# A variável 'meta' recebe um número decimal em Reais digitado pelo usuário.

# Variáveis Dinâmicas - Mudam conforme o andamento do programa.
mes = 0 # A variável 'mes' inicia com zero!
total_de_meses = mes # A variável 'total_de_meses' recebe a variável 'mes'.
valor_atual = valor_inicial # A variável 'valor_atual' recebe a variável
# 'valor_inical'.
total_depositado = valor_inicial # A variável 'total_depositado' recebe a
# variável 'valor_inicial'.

print("\n---------- Evolução Mês a Mês ----------") # Pule uma linha e imprima na
# tela o título Evolução Mês a Mês.
# Processamento
while valor_atual <= meta: # Enquanto a variável 'valor_atual' for menor ou
    # igual a variável 'meta' contínue o laço.
    mes = mes + 1 # A variável 'mes' recebe ela mesma mais 1.
    juros_do_mes = valor_atual * (taxa_de_rendimento / 100) # A variável
    # 'juros_do-mes' recebe a variável 'valor-atual' vezes a variável
    # 'taxa_de_rendimento' dividido por 100 indicando uma porcentagem.
    valor_atual = valor_atual + juros_do_mes # A variável 'valor_atual' recebe
    # ela mesma mais a variável 'juros_do-mes'.
    valor_atual = valor_atual + deposito_mensal # A variável 'valor_atual'
    # recebe ela mesma mais a variável 'deposito_mensal'.
    total_de_meses = mes # A variável 'total_de_meses' recebe a variável 'mes'.
    total_depositado = valor_atual # A variável 'total_depositado' recebe a
    # variável 'valor_atual'.
    print(f"Mês {mes:02d}: Saldo = R${valor_atual:.2f}(Rendeu: R${juros_do_mes:.2f})")
    # Imprima na tela uma lista com mes correspodente ao valo do saldo e em seguida
    # o valor do juro correspondente ao mes.
    
print("\n" + "=" * 54) # Pule uma linha e imprima na tela 54 sinais de igual.
print("               RESULTADO DA SIMULAÇÃO               ") # Imprima na tela
# 15 espaços em branco o título resultado da simulação e mais 15 espaços em
# branco.
print(f"O total de meses para atingir a meta desejada é de: {total_de_meses}")
# Imprima na tela o total de meses para atingir a meta desejada é de: conforme
# o valor da variável 'total_de_meses'.
print(f"O total depositado nesse investimento é de: R${total_depositado:.2f}")
# Imprima na tela o total depositado nesse investimento é de: conforme o valor
# em Reais da variável 'total_depositado' com duas casas decimais.
print("=" * 54) # Imprima na tela 54 sinais de igual.


