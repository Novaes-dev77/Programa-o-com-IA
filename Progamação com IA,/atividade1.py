# Função para dobrar números pares
def dobrar_pares(lista):
    resultado = []

    # Percorre cada número da lista
    for numero in lista:
        # Verifica se é par
        if numero % 2 == 0:
            resultado.append(numero * 2)  # dobra o número
        else:
            resultado.append(numero)  # mantém o número

    return resultado


# Programa principal (console)
numeros = []

print("Digite números inteiros (digite 'sair' para encerrar):")

while True:
    entrada = input("Número: ")

    if entrada == "sair":
        break

    numeros.append(int(entrada))

# Chama a função
resultado_final = dobrar_pares(numeros)

# Exibe resultado
print("Resultado:", resultado_final)