num_i = input("Digite o número inicial: ")
num_f = input("Digite o número final: ")

num_i = int(num_i)
num_f = int(num_f)
# Variavel para contar os números pares
qtd = 0
while (num_i <= num_f):
    if num_i % 2 == 0:
        print(num_i)
        qtd = qtd + 1
    num_i = num_i + 1
print("---------------------------------------")
print("Quantidade de números pares: " +str(qtd))



