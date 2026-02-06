# Entornos de Desarrollo

# Valeria: Suma de dos numeros
print("Introduce un numero:")
num1 = int(input())
print("Introduce otro numero:")
num2 = int(input())
suma = num1 + num2
print("La suma es:", suma)
#========================================= LIVIA =========================================#
print("Introduce un número: ")
numeUsu= input()
num = int(numeUsu)


if (num % 2 == 0):
    print("El número introducido es par: " + numeUsu)
elif (num % 2 !=0):
    print("El número introducido no es par: " + numeUsu)

#========================================Carol=========================================#
#Calcula el valor exponencial de un número dado una base y un exponente.
base = float(input("Ingrese la base: "))
exponente = float(input("Ingrese el exponente: "))

resultado = base ** exponente

print("Resultado:", resultado)