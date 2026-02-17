# Haz una calculadora
while True:

    num1 = int(input("Por favor, ingresa un número: "))
    num2 = int(input("Por favor, ingresa el siguente número: "))
    operador = input("Ahora ingresa la operación que deseas calcular (+,-,*,/,%, o **): ")

    if operador == '+':
        resultado = num1 + num2
    elif operador == '-':
        resultado = num1 - num2
    elif operador == '*':
        resultado = num1 * num2
    elif operador == '/':
        if num2 != 0:
           resultado = num1 / num2
        else:
            print("Error! no se puede dividir por cero.")
    elif operador == '%':
       resultado = num1 % num2
    elif operador == '**':
       resultado = num1 ** num2
    else:
        print("Operador no válido")
    
    print(f"Resultado: {resultado}")    

    continuar = input("¿Desea realizar otra operación? (si/no): ").lower()
    if continuar == 'no' or continuar == 'n':
        print("Gracias por usar calculadora 2025. Vuelva pronto.")
        break
    

# 4. Contador de pares e impares (Manejo de bucles + condiciones).
# Trabajas bucle for y condiciones.
"""numeros = [2, 4, 6, 8, 10, 12, 14, 16, 18,
           20, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19,]

contadorPar = 0
contadorImpar = 0

for num in numeros:
    if num % 2 == 0:
        contadorPar += 1
    else:
        contadorImpar += 1

print(f"Cantidad de numeros pares es: {contadorPar}")
print(f"Cantidad de numeros impares es: {contadorImpar}")
"""
