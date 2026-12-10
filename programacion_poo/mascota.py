# Clase Mascota - Programación Orientada a Objetos
# Abstracción: de una mascota real solo se toman los datos y acciones
# que el sistema necesita.


class Mascota:
    # Constructor: asigna los atributos de cada objeto
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método que muestra los atributos del objeto
    def mostrar_informacion(self):
        print("\n----- INFORMACIÓN DE LA MASCOTA -----")
        print("Nombre :", self.nombre)
        print("Especie:", self.especie)
        print("Edad   :", self.edad, "año(s)")

    # Método que muestra un sonido según la especie
    def hacer_sonido(self):
        especie = self.especie.lower()

        if especie == "perro":
            sonido = "¡Guau, guau!"
        elif especie == "gato":
            sonido = "¡Miau!"
        else:
            sonido = "(sonido no registrado)"

        print(self.nombre, "dice:", sonido)
