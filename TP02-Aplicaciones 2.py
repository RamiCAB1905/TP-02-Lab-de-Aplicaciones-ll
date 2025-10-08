import math  # Para usar pi en el cálculo del área del círculo

# --- 1. Imprimir mensaje en consola ---
def opcion_1():
    print("Hola Python")


# --- 2. Declarar variables con distintos tipos ---
def opcion_2():
    nombre = "Mía"           # str: texto o cadena
    edad = 18                # int: número entero
    altura = 1.65            # float: número decimal
    estudiante = True        # bool: verdadero o falso
    sin_valor = None         # None: sin valor definido

    print("\nVariables declaradas:")
    print(f"Nombre: {nombre}")
    print(f"Edad: {edad}")
    print(f"Altura: {altura}")
    print(f"Estudiante: {estudiante}")
    print(f"Sin valor: {sin_valor}")


# --- 3. Mostrar tipo de cada variable ---
def opcion_3():
    nombre = "Mía"
    edad = 18
    altura = 1.65
    estudiante = True
    sin_valor = None

    print("\nTipos de variables:")
    print(f"nombre -> {type(nombre)}")
    print(f"edad -> {type(edad)}")
    print(f"altura -> {type(altura)}")
    print(f"estudiante -> {type(estudiante)}")
    print(f"sin_valor -> {type(sin_valor)}")


# --- 4. Determinar si un número es par o impar ---
def opcion_4():
    try:
        numero = int(input("Ingresa un número: "))
        if numero % 2 == 0:
            print(f"{numero} es par.")
        else:
            print(f"{numero} es impar.")
    except ValueError:
        print("⚠️ Por favor, ingresa un número válido.")


# --- 5. Clasificar una edad con elif ---
def opcion_5():
    try:
        edad = int(input("Ingresa tu edad: "))
        if edad < 0:
            print("Edad no válida.")
        elif edad <= 11:
            print("Eres un niño.")
        elif edad <= 17:
            print("Eres un adolescente.")
        else:
            print("Eres un adulto.")
    except ValueError:
        print("⚠️ Por favor, ingresa una edad válida.")


# --- 6. Calcular el área de un círculo ---
def opcion_6():
    try:
        radio = float(input("Ingresa el radio del círculo: "))
        area = math.pi * (radio ** 2)
        print(f"El área del círculo es: {area:.2f}")
    except ValueError:
        print("⚠️ Por favor, ingresa un número válido.")


# --- 7. Función que suma los elementos de una lista ---
def opcion_7():
    def sumar_lista(lista):
        return sum(lista)

    numeros = [2, 4, 6, 8, 10]
    print(f"Lista de números: {numeros}")
    print(f"Suma de los elementos: {sumar_lista(numeros)}")


# --- 8. Trabajar con listas ---
def opcion_8():
    lenguajes = ["Python", "Java", "C++", "JavaScript"]
    print("Lista de lenguajes de programación:")
    for lenguaje in lenguajes:
        print(f"- {lenguaje}")


# --- 9. Diccionario de usuario ---
def opcion_9():
    usuario = {
        "nombre": "Mía",
        "edad": 18,
        "email": "mia@example.com"
    }

    print("\nDatos del usuario:")
    for clave, valor in usuario.items():
        print(f"{clave.capitalize()}: {valor}")


# --- 10 y 11. Clase Persona y método saludar ---
def opcion_10_11():
    class Persona:
        def _init_(self, nombre, edad):
            self.nombre = nombre
            self.edad = edad

        def saludar(self):
            print(f"Hola, mi nombre es {self.nombre} y tengo {self.edad} años.")

    persona1 = Persona("Mía", 18)
    persona1.saludar()


# --- MENÚ PRINCIPAL ---
while True:
    print("\n===============================")
    print("         MENÚ PRINCIPAL        ")
    print("===============================")
    print("1. Imprimir 'Hola Python'")
    print("2. Declarar variables")
    print("3. Mostrar tipos de variables")
    print("4. Determinar si un número es par o impar")
    print("5. Clasificar edad (niño, adolescente, adulto)")
    print("6. Calcular área de un círculo")
    print("7. Sumar elementos de una lista")
    print("8. Recorrer lista de lenguajes")
    print("9. Mostrar datos de un usuario (diccionario)")
    print("10. Crear clase Persona y saludar")
    print("11. Salir")
    print("===============================")

    opcion = input("Elige una opción (1-11): ").strip()

    if opcion == "":
        print("⚠️ No ingresaste ninguna opción. Por favor, elige un número del 1 al 11.")
        continue

    if opcion == "1":
        opcion_1()
    elif opcion == "2":
        opcion_2()
    elif opcion == "3":
        opcion_3()
    elif opcion == "4":
        opcion_4()
    elif opcion == "5":
        opcion_5()
    elif opcion == "6":
        opcion_6()
    elif opcion == "7":
        opcion_7()
    elif opcion == "8":
        opcion_8()
    elif opcion == "9":
        opcion_9()
    elif opcion == "10":
        opcion_10_11()
    elif opcion == "11":
        print("👋 ¡Hasta luego!")
        break
    else:
        print("⚠️ Opción no válida. Intenta de nuevo.")
