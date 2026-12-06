# Proyecto final: Calculadora de IMC

**Autor:** Byron Steven Toaquiza Chicaiza
**Curso:** Fundamentos de Python
**Semana 4:** Validación, Robustez y Documentación

## 1. Descripción del proyecto

Este proyecto consiste en una calculadora del índice de masa corporal (IMC) desarrollada en Python. El programa solicita los datos personales del usuario, valida la información ingresada, realiza el cálculo correspondiente y presenta los resultados de manera clara y organizada.

## 2. Objetivo

Aplicar los conocimientos adquiridos durante las cuatro semanas del curso de Fundamentos de Python mediante el desarrollo de un programa interactivo, funcional y documentado.

## 3. Explicación técnica

El programa solicita seis datos al usuario:

- Nombre.
- Apellido paterno.
- Apellido materno.
- Edad en años.
- Peso en kilogramos.
- Estatura en metros.

El índice de masa corporal se calcula mediante la fórmula:

IMC = peso / estatura²

Para garantizar el funcionamiento del programa se utilizan los siguientes elementos:

- input(): captura de datos mediante la consola.
- int() y float(): conversión de datos numéricos.
- strip(): eliminación de espacios innecesarios.
- title(): formato de nombres con mayúsculas iniciales.
- if y else: evaluación de condiciones.
- while: repetición de solicitudes incorrectas.
- try y except: manejo de excepciones.
- math.isfinite(): comprobación de valores finitos.
- f-strings: presentación organizada de resultados.
- snake_case: nomenclatura de variables y funciones.

## 4. Validación y manejo de errores

El programa incorpora mecanismos de validación que permiten:

- Detectar campos vacíos.
- Evitar errores al ingresar letras en campos numéricos.
- Rechazar valores numéricos iguales o inferiores a cero.
- Rechazar valores infinitos o no numéricos.
- Solicitar nuevamente los datos incorrectos sin cerrar el programa.

## 5. Requisitos de ejecución

- Python 3.
- Visual Studio Code o cualquier terminal.
- No requiere instalar bibliotecas externas.

## 6. Instrucciones de uso

1. Descargar o clonar el repositorio.
2. Abrir la carpeta del proyecto.
3. Abrir la terminal.
4. Ejecutar el comando: python calculadora_imc.py
5. Ingresar los datos solicitados.
6. Consultar los resultados obtenidos.

## 7. Ejemplo de funcionamiento

| Dato | Resultado |
|---|---|
| Nombre | Juan |
| Apellido paterno | Perez |
| Apellido materno | Lopez |
| Edad | 20 años |
| Peso | 60 kg |
| Estatura | 1.70 m |
| IMC | 20.76 kg/m² |

## 8. Evolución del proyecto

- Semana 1: Variables, tipos de datos y comentarios.
- Semana 2: Captura de datos, cálculo del IMC y Git.
- Semana 3: Formateo de datos y uso de f-strings.
- Semana 4: Validaciones, manejo de excepciones y documentación.

## 9. Reflexión personal

Al comenzar este curso, mis conocimientos sobre programación en Python eran limitados. Durante estas cuatro semanas aprendí progresivamente a utilizar variables, operadores, funciones, estructuras de control y mecanismos de validación.

Uno de los mayores desafíos fue comprender el funcionamiento de Git y GitHub, especialmente la creación de repositorios, la realización de commits y la publicación de los avances del proyecto.

También comprendí que un programa no solamente debe realizar cálculos correctos, sino que debe estar preparado para manejar los errores que pueda cometer el usuario.

Este proyecto me permitió fortalecer mi pensamiento lógico, desarrollar habilidades para resolver problemas y comprender la importancia de escribir código limpio, organizado y documentado.

Los conocimientos adquiridos constituyen una base fundamental para continuar aprendiendo programación y desarrollar proyectos de mayor complejidad, tanto en mi formación académica como profesional.

## 10. Conclusión

El desarrollo de la calculadora de IMC permitió integrar los conocimientos adquiridos durante las cuatro semanas del curso. Se obtuvo un programa funcional, interactivo y documentado, capaz de validar datos, manejar errores y presentar resultados de manera organizada.