# Reto semanal 4 - Fundamentos de Python
# Proyecto final: Calculadora de IMC
# Programa con validacion de datos y manejo de errores.

import math

# Funcion para validar los campos de texto
def solicitar_texto(mensaje):
    while True:
        texto = input(mensaje).strip()

        if not texto:
            print("Error: el campo no puede estar vacio.")
        else:
            return texto.title()


# Funcion para validar los campos numericos
def solicitar_numero(mensaje, tipo):
    while True:
        dato = input(mensaje).strip()

        if not dato:
            print("Error: el campo no puede estar vacio.")
            continue

        try:
            numero = tipo(dato)

            if numero <= 0 or not math.isfinite(numero):
                print("Error: ingrese un numero positivo y finito.")
            else:
                return numero

        except (ValueError, OverflowError):
            print("Error: ingrese un valor numerico valido.")


# Mensaje de bienvenida
print("========================================")
print("       CALCULADORA DE IMC")
print("========================================")

# Captura y validacion de datos personales
nombre = solicitar_texto("Ingrese su nombre: ")
apellido_paterno = solicitar_texto("Ingrese su apellido paterno: ")
apellido_materno = solicitar_texto("Ingrese su apellido materno: ")

# Captura y validacion de datos numericos
edad = solicitar_numero("Ingrese su edad en años: ", int)
peso = solicitar_numero("Ingrese su peso en kg: ", float)
estatura = solicitar_numero("Ingrese su estatura en metros: ", float)

# Calculo del indice de masa corporal
imc = peso / estatura / estatura

# Presentacion de resultados mediante una f-string
print(f"""
========================================
          RESULTADOS DEL IMC
========================================
Nombre:           {nombre}
Apellido paterno: {apellido_paterno}
Apellido materno: {apellido_materno}
Edad:             {edad} años
Peso:             {peso:.2f} kg
Estatura:         {estatura:.2f} m
IMC final:        {imc:.2f} kg/m²
========================================
Gracias por utilizar la calculadora.
========================================
""")