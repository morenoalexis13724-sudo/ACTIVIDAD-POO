class BibliotecaUniversitaria_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_estudiantes):
        self.nombre = nombre
        self.num_estudiantes = num_estudiantes

    def prestar_libro(self):
        print(f"La biblioteca universitaria {self.nombre} ha prestado un libro. Estudiantes atendidos: {self.num_estudiantes}")

    def devolver_libro(self):
        print(f"Se ha devuelto un libro a la biblioteca universitaria {self.nombre}. Estudiantes atendidos: {self.num_estudiantes}")

biblioteca1 = BibliotecaUniversitaria_ELKIN_ALEXIS_MORENO_ROJAS("Campus Central", 200)
biblioteca2 = BibliotecaUniversitaria_ELKIN_ALEXIS_MORENO_ROJAS("Biblioteca Norte", 150)

biblioteca1.prestar_libro()
biblioteca2.devolver_libro()

