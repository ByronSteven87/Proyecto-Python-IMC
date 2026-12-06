# Reto semanal 3 - Fundamentos de Python
# Proyecto: Calculadora de IMC
# Programa que captura, formatea y presenta los datos
# del usuario junto con su índice de masa corporal.

# Mensaje de bienvenida
print("========================================")
print("       CALCULADORA DE IMC")
print("========================================")

# Captura y formato de nombres y apellidos
nombre = input("Ingrese su nombre: ").strip().title()
apellido_paterno = input("Ingrese su apellido paterno: ").strip().title()
apellido_materno = input("Ingrese su apellido materno: ").strip().title()

# Captura y conversión de datos numéricos
edad = int(input("Ingrese su edad en años: "))
peso = float(input("Ingrese su peso en kg: "))
estatura = float(input("Ingrese su estatura en metros: "))

# Cálculo del índice de masa corporal
imc = peso / (estatura ** 2)

# Presentación de resultados mediante una f-string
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