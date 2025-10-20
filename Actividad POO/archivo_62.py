class BibliotecaInfantil_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_libros):
        self.nombre = nombre
        self.num_libros = num_libros

    def prestar_libro(self):
        print(f"La biblioteca infantil {self.nombre} ha prestado un libro. Libros disponibles: {self.num_libros - 1}")

    def devolver_libro(self):
        print(f"Se ha devuelto un libro a la biblioteca infantil {self.nombre}. Libros disponibles: {self.num_libros + 1}")

biblioteca1 = BibliotecaInfantil_ELKIN_ALEXIS_MORENO_ROJAS("Pequeños Lectores", 300)
biblioteca2 = BibliotecaInfantil_ELKIN_ALEXIS_MORENO_ROJAS("Mundo de Libros", 450)

biblioteca1.prestar_libro()
biblioteca2.devolver_libro()

