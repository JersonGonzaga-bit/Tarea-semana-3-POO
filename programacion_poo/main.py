# Programa principal - Programación Orientada a Objetos
from mascota import Mascota


# Solicita los datos por teclado y devuelve un objeto Mascota
def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()

    # Se repite la pregunta hasta que la edad sea un número entero válido
    edad = input("Ingrese la edad en años: ").strip()
    while not edad.isdecimal():
        print("Edad no válida. Escriba un número entero, por ejemplo: 3")
        edad = input("Ingrese la edad en años: ").strip()

    return Mascota(nombre, especie, int(edad))


print("===== REGISTRO DE MASCOTAS =====")

# Creación de dos objetos de la clase Mascota
print("\nPrimera mascota")
mascota1 = registrar_mascota()

print("\nSegunda mascota")
mascota2 = registrar_mascota()

# Ejecución de los métodos de cada objeto
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()
