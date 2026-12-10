# Sistema de gestión de mascotas - Programación Tradicional
# Se utilizan únicamente variables y funciones (sin clases ni objetos).


# Función que solicita los datos de la mascota por teclado
def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()

    # Se repite la pregunta hasta que la edad sea un número entero válido
    edad = input("Ingrese la edad en años: ").strip()
    while not edad.isdecimal():
        print("Edad no válida. Escriba un número entero, por ejemplo: 3")
        edad = input("Ingrese la edad en años: ").strip()

    return nombre, especie, int(edad)


# Función que muestra la información de forma organizada
def mostrar_mascota(nombre, especie, edad):
    print("\n----- INFORMACIÓN DE LA MASCOTA -----")
    print("Nombre :", nombre)
    print("Especie:", especie)
    print("Edad   :", edad, "año(s)")


# Programa principal
print("===== REGISTRO DE MASCOTAS =====")
nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()
mostrar_mascota(nombre_mascota, especie_mascota, edad_mascota)
