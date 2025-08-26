cpf_original = input("Digite o seu CPF sem pontuação: ")
# criar uma variável para armazenar os 9 primeiros dígitos do CPF
cpf9 = ""
esp = 1
for i in cpf_original:
    if esp > 9:
        break
    esp = esp + 1
    cpf9 = cpf9 + i


print (cpf9)

# variavel que contem os pesos de 10 a 2
peso10 = 10

# Variavel que ira guardar os resultyados da multiplicação
resultado = 0

for x in cpf9:
    resultado = resultado + ( int (x) * peso10)
    peso10 = peso10 - 1

    # Variavel que ira guardar o resto da divisão
resto = 0
resto = resultado % 11  
cpf10 = cpf9
if resto < 2:
    cpf10 = cpf10 + "0"
else:
    cpf10 = cpf10 + str(11 - resto)

# Variavel com o peso 11, que ira até 2
peso11 = 11

# Zerar a variavel resultado para o novo cálculo
resultado = 0
for x in cpf10:
    resultado = resultado + ( int (x) * peso11)
    peso11 = peso11 - 1

resto = resultado % 11
cpf_calculado = cpf10

if resto < 2:
    cpf_calculado = cpf_calculado + "0"     

else:
    cpf_calculado = cpf_calculado + str(11 - resto)         

    if cpf_original == cpf_calculado:
        print("CPF Válido: " + cpf_calculado)

    else:
        print("CPF Inválido: " + cpf_calculado)
        