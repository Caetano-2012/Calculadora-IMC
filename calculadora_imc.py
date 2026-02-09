peso = float(input("Informe seu peso: "))
altura = float(input("Informe sua altura: "))
imc = peso / (altura ** 2)

if imc < 18.5:
    print("Você está abaixo do peso")
elif 18.5 <= imc <= 24.9:
    print("Você está no peso ideal")
else:
    print("Você está acima do peso")

print(imc)