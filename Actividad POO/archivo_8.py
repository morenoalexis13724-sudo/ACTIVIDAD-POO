class Libro_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor

    def abrir(self):
        print(f"El libro {self.titulo} de {self.autor} está abierto.")

    def cerrar(self):
        print(f"El libro {self.titulo} de {self.autor} se ha cerrado.")

libro1 = Libro_ELKIN_ALEXIS_MORENO_ROJAS("Cien años de soledad", "Gabriel García Márquez")
libro2 = Libro_ELKIN_ALEXIS_MORENO_ROJAS("El Principito", "Antoine de Saint-Exupéry")

libro1.abrir()
libro2.cerrar()

