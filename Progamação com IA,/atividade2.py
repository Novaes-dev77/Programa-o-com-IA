def analisar_aluno(notas):
    # Verifica lista vazia
    if len(notas) == 0:
        return 0, "Lista vazia"

    soma = 0

    for nota in notas:
        soma += nota

    media = soma / len(notas)

    # Verifica situação
    if media >= 7:
        situacao = "Aprovado"
    else:
        situacao = "Reprovado"

    return media, situacao


# Teste no console
notas = []

print("Digite as notas (digite 'sair' para encerrar):")

while True:
    entrada = input("Nota: ")

    if entrada == "sair":
        break

    notas.append(float(entrada))

media, situacao = analisar_aluno(notas)

print("Média:", media)
print("Situação:", situacao)