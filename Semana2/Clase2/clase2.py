"""
Este es mi primer programa en Python
El programa debe solicitar al usuario tres numeros enteros para la operacion
Autor: KevinJG
Fecha: 11/09/2025
"""
# =============== Variables ===============
numero1 = 0   # Esto es una variable que almacena el valor del primer numero
numero2 = 0   # Esto es una variable que almacena el valor del segundo numero
numero3 = 0   # Esto es una variable que almacena el valor del tercer numero
resultadoSuma = 0   # Esto es una variable que almacena el valor de la suma de los tres numeros
resultadoMultiplicacion = 0   # Esto es una variable que almacena el valor de la multiplicacion de los tres numeros

"""
Entrada de Datos: 
Se utiliza la funcion input()

Para salidas de datos:
Se utiliza la funcion print()
"""

# =============== Entrada de Datos ===============
numero1 = int(input("Ingrese el primer numero: "))
numero2 = int(input("Ingrese el segundo numero: "))
numero3 = int(input("Ingrese el tercer numero: "))

# =============== Procesamiento de Datos ===============
resultadoSuma = numero1 + numero2 + numero3

resultadoMultiplicacion = numero1 * numero2 * numero3

# Concatenacion de Texto
print("El resultado de la suma es: " + str(resultadoSuma))
# Concatenacion de Texto y Variable
print("El resultado de la multiplicación es: ", resultadoMultiplicacion)






    