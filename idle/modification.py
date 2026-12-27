
print("Termos e condições")

resposta = input("Aceita participar? (sim/não): ")

if resposta.lower() == "sim":
    print("Você aceitou participar!")
    sim = True
    nao = False

else:
    print("Você não aceitou participar!")
    sim = False
    nao = True


sim = print("=== CALCULADORA DE IMC ===")

peso = float(input("Digite seu peso (kg): "))
altura = float(input("Digite sua altura (m): "))

imc = peso / (altura ** 2)

print(f"\nSeu IMC é: {imc:.2f}")

if imc < 18.5:
    print("Classificação: Abaixo do peso")
elif imc < 25:
    print("Classificação: Peso normal")
elif imc < 30:
    print("Classificação: Sobrepeso")
elif imc < 35:
    print("Classificação: Obesidade grau I")
elif imc < 40:
    print("Classificação: Obesidade grau II")
else:
    print("Classificação: Obesidade grau III")
