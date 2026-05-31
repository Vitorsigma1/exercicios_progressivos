# 04. Conversor de Temperatura - Leia uma temperatura e a sua unidade
# (C, F ou K). Converta para outras duas unidades e exiba os três valores com
# seus respectivos nomes.

# Variáveis de Entrada - Aparecem no texto.
temperatura = float(input("Digite um valor para a temperatura: ")) # A variável 'temperatura' recebe um número
# decimal digitado pelo usuário.
unidade = str(input("Digite um valor para a Unidade da temperatura: ")) # A variável 'unidade' recebe uma string,
# uma letra representando a unidade da temperatura digitado pelo usuário.

if unidade == "C" or unidade == "c": # Se a variável 'unidade' for igual a "C" maiúsculo ou a variável 'unidade'
    # for igual a "c" minúsculo.
    temperaturaf = ((temperatura * 9) / 5) + 32 # A variável 'temperaturaf' recebe a variável 'temperatura' vezes
    # 9 dividido por 5 mais 32, conforme a Fórmula de conversão de temperatura de Celsius para Fahrenheit.
    temperaturak = temperatura + 273.15 # A variável 'temperaturak' recebe a variável 'temperatura' mais 273.15,
    # conforme a Fórmula de conversão de temperatura de Celsius para Kelvin.
    print(f" A temperatura de {temperatura} Celsius, equivale a temperatura de {temperaturaf:.2f} Fahrenheit.")
    # Imprima na tela a temperatura de (valor da variável 'temperatura') Celsius, equivale a temperatura de
    # (valor da variável 'temperaturaf') Fahrenheit.
    print(f" A temperatura de {temperatura} Celsius, equivale a temperatura de {temperaturak:.2f} Kelvin.")
    # Imprima na tela a temperatura de (valor da variável 'temperatura') Celsius, equivale a temperatura de
    # (valor da variável 'temperaturak') Fahrenheit.

# Repetimos o mesmo processo nas próximas condicionais.    

if unidade == 'F' or unidade == 'f':
    temperaturac = (temperatura - 32) * 5 / 9 # Conforme a Fórmula de conversão de temperatura de Fahrenheit
    # para Celsius.
    temperaturak = ((temperatura - 32) * 5 / 9) + 273.15 # Conforme a Fórmula de conversão de temperatura de
    # Fahrenheit para Kelvin.
    print(f" A temperatura de {temperatura} Fahrenheit, equivale a temperatura de {temperaturac:.2f} Celsius.")
    print(f" A temperatura de {temperatura} Fahrenheit, equivale a temperatura de {temperaturak:.2f} Kelvin.")                            

if unidade == 'K' or unidade == 'k':
    temperaturac = temperatura - 273.15 # Conforme a Fórmula de conversão de temperatura de Kelvin para Celsius.
    temperaturaf = ((temperatura - 273.15) * (9/5)) + 32 # Conforme a Fórmula de conversão de temperatura de
    # Kelvin para Fahrenheit.
    print(f" A temperatura de {temperatura} Kelvin, equivale a temperatura de {temperaturac:.2f} Celsius.")
    print(f" A temperatura de {temperatura} Kelvin, equivale a temperatura de {temperaturaf:.2f} Fahrenheit.")

