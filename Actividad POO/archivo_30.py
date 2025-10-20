class Biblioteca_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_libros):
        self.nombre = nombre
        self.num_libros = num_libros

    def prestar_libro(self):
        print(f"La biblioteca {self.nombre} ha prestado un libro. Libros disponibles: {self.num_libros - 1}")

    def devolver_libro(self):
        print(f"Se ha devuelto un libro a la biblioteca {self.nombre}. Libros disponibles: {self.num_libros + 1}")

biblio1 = Biblioteca_ELKIN_ALEXIS_MORENO_ROJAS("Central", 5000)
biblio2 = Biblioteca_ELKIN_ALEXIS_MORENO_ROJAS("Juvenil", 2500)

biblio1.prestar_libro()
biblio2.devolver_libro()

