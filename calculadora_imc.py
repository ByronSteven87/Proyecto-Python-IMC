# Reto semanal 2 - Fundamentos de Python
# Proyecto: Calculadora de IMC
# Programa que solicita datos y calcula el IMC.

# Mensaje de bienvenida
print("¡Bienvenido a la calculadora de IMC!")

# Entrada de datos del usuario
nombre = input("Ingrese su nombre: ")
apellido_paterno = input("Ingrese su apellido paterno: ")
apellido_materno = input("Ingrese su apellido materno: ")

# Conversion de tipos de datos
edad = int(input("Ingrese su edad en años: "))
peso = float(input("Ingrese su peso en kg: "))
estatura = float(input("Ingrese su estatura en metros: "))

# Calculo del indice de masa corporal
imc = peso / (estatura ** 2)

# Presentacion de resultados
print("\n--- RESULTADOS ---")
print("Nombre:", nombre, apellido_paterno, apellido_materno)
print("Edad:", edad, "años")
print("Peso:", peso, "kg")
print("Estatura:", estatura, "m")
print("IMC:", round(imc, 2), "kg/m²")

# Mensaje de despedida
print("Gracias por utilizar la calculadora de IMC.")