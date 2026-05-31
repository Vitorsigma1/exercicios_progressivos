# 02. Contagem de Cédulas - Dado um valor em reais, calcule quantas cédulas de
# 100, 50, 20, 10, 5, 2 e 1 são necessárias para representarem esse valor.
# (usando o menor número de cédulas possível).

# Variável de entrada(Explícitas) - Aparecem no texto.
valor = float(input("Digite o valor: R$ ")) # A variável 'valor' recebe um
# número decimal em Reais digitado pelo usuário.

# Processamento das notas de 100.
quantidade_de_notas = valor // 100 # O operador no Python '//' é o
# 'DIV' no Pseudocódigo. A variável 'quantidade_de_notas' recebe a variável
# 'valor' numa divisão inteira por 100.
resto = valor % 100 # O operador no Python '%' é o 'MOD' no Pseudocódigo. A
# variável 'resto' recebe a variável 'valor' com o resto da divisão por 100.
print(f"A quantidade de notas de R$100,00 são: {quantidade_de_notas}") # Imprima
# na tela A quantidade de notas de R$100,00 são: conforme o valor da variável
# 'quantidade_de_notas'.
valor = resto # A variável 'valor' recebe o valor da variável 'resto'.

# O mesmo processo se repete para as notas de 50, 20, 10, 5 e 2.

#Processamento das notas de 50.
quantidade_de_notas = valor // 50
resto = valor % 50
print(f"A quantidade de notas de R$50,00 são: {quantidade_de_notas}")
valor = resto

#Processameno das notas de 20.
quantidade_de_notas = valor // 20
resto = valor % 20
print(f"A quantidade de notas de R$20,00 são: {quantidade_de_notas}")
valor = resto

#Processamento das notas de 10.
quantidade_de_notas = valor // 10
resto = valor % 10
print(f"A quantidade de notas de R$10,00 são: {quantidade_de_notas}")
valor = resto

#Processamento das notas de 5.
quantidade_de_notas = valor // 5
resto = valor % 5
print(f"A quantidade de notas de R$5,00 são: {quantidade_de_notas}")
valor = resto

#Processamento das notas de 2.
quantidade_de_notas = valor // 2
resto = valor % 2
print(f"A quantidade de notas de R$2,00 são: {quantidade_de_notas}")
valor = resto

#Processamento das notas de 1.
# O que sobrar no final são as notas de R$1,00.
print(f"A quantidade de notas de R$1,00 são: {resto}") # Imprima na tela A
# quantidade de notas de R$1,00 são: conforme o valor da variável 'resto'.
