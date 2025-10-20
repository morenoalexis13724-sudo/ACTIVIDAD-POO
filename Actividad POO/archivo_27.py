class Cine_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, salas):
        self.nombre = nombre
        self.salas = salas

    def proyectar_pelicula(self):
        print(f"El cine {self.nombre} está proyectando una película en {self.salas} salas.")

    def cerrar(self):
        print(f"El cine {self.nombre} ha cerrado después de la última función.")

cine1 = Cine_ELKIN_ALEXIS_MORENO_ROJAS("CinePlus", 5)
cine2 = Cine_ELKIN_ALEXIS_MORENO_ROJAS("MegaCine", 8)

cine1.proyectar_pelicula()
cine2.cerrar()

