# Solicita ao usuário que digite um número
numero = int(input("Digite um número para ver a tabuada: "))

# Inicializa o contador
i = 1

# Enquanto i for menor ou igual a 10, exibe a multiplicação
print(f"\nTabuada do {numero}:")
while i <= 10:
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")
    i += 1  # Incrementa o contador
