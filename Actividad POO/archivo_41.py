class BibliotecaDigital_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_eBooks):
        self.nombre = nombre
        self.num_eBooks = num_eBooks

    def prestar_eBook(self):
        print(f"La biblioteca digital {self.nombre} ha prestado un eBook. Libros disponibles: {self.num_eBooks - 1}")

    def devolver_eBook(self):
        print(f"Se ha devuelto un eBook a la biblioteca digital {self.nombre}. Libros disponibles: {self.num_eBooks + 1}")

biblioteca1 = BibliotecaDigital_ELKIN_ALEXIS_MORENO_ROJAS("E-Libros", 2000)
biblioteca2 = BibliotecaDigital_ELKIN_ALEXIS_MORENO_ROJAS("Digital Académica", 3500)

biblioteca1.prestar_eBook()
biblioteca2.devolver_eBook()

