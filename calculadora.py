numeros = []
n = 0

operacao = input("Qual operação deseja realizar? (+, -, *, /): ")

while True:
    dado = input(f"Digite um número para a operação (ou digite 'sair' para encerrar): ")
    if dado.lower() == "sair":
        break
    else:
        numeros.append(float(dado))
        continue

for n in numeros:
    if operacao == "+":
        resultado = sum(numeros)
    elif operacao == "-":
        resultado = numeros[0]
        for num in numeros[1:]:
            resultado -= num
    elif operacao == "*":
        resultado = 1
        for num in numeros:
            resultado *= num
    elif operacao == "/":
        resultado = numeros[0]
        for num in numeros[1:]:
            if num != 0:
                resultado /= num
            else:
                resultado = "Erro: Divisão por zero"
                break
    else:
        resultado = "Operação inválida"

print(f"O resultado da operação '{operacao}' é: {resultado}")
